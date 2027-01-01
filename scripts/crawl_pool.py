#!/usr/bin/env python3
"""
Unified YouTube candidate pool crawler (Zero YouTube API quota, zero external deps).
1. Fetches YouTube autocomplete suggestions for seed keywords.
2. Crawls YouTube search result pages (filtered to recent week/month) via ytInitialData.
3. Saves deduplicated fresh video & channel candidates to data/crawled_pool.json
   for instant API batch enrichment (videos.list + channels.list = 1 unit per 50 IDs).
"""
import os
import json
import time
import datetime
import re
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

try:  # 실행 완료 시각(sync_status 하트비트) — 실패해도 크롤링은 계속한다
    from db_heartbeat import beat
except Exception:  # pragma: no cover
    def beat(*args, **kwargs):
        return False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL_FILE = os.path.join(REPO_ROOT, "data", "crawled_pool.json")

# ---- 시드 (2026-12-04 개편: 분야 43개 × 롱폼 국내 3 + 해외 3, 쇼츠 국내 3 + 해외 3) ----
# 분야 이름은 화면(data/{날짜}.json meta.cats) 표기와 같다. AI 두 분야만 화면에 이모지가 붙어 있다.
CAT_AI_MONEY = "💰 AI 수익화·부업"
CAT_AI_REAL = "🤖 AI 리얼일상"

# 분야 -> (국내 3, 해외 3). 롱폼(이번 주 관련도순 + 이번 주 조회수순) 시드
LONG_SEEDS = {
    "해외 반응·국뽕": (["해외반응 한국", "일본반응 한국", "외국인 반응 한국"],
                  ["foreigner reaction Korea", "why Korea is", "Korean culture reaction"]),
    "사연": (["사이다 사연 오디오북", "인생사연 감동사연", "시댁 이혼 사연"],
           ["reddit revenge story", "entitled boss story", "heartwarming family story"]),
    "경제": (["경제 위기 전망", "일본 1인 사업 부자", "부동산 금리 폭락"],
           ["why economy collapsing", "hidden billionaire business", "financial crisis explained"]),
    # 테크·AI·IT: 3+3으로 줄임(성적 좋은 것만 — 시험 회차에서 1십만 이상이 나온 시드)
    "테크·AI·IT": (["AI 충격 최신", "중국 신기술 IT", "AI 문명 시뮬레이션"],
               ["future tech documentary", "if AI dropped in stone age 3d", "AI simulation experiment"]),
    "과학·우주": (["지구 멸망 과학 다큐", "만약 인류가 3D 애니메이션", "우주 미스터리 과학"],
              ["what alien life look like", "space mystery documentary", "humanity simulation 3d animation"]),
    "역사": (["한국사 숨겨진 이야기", "조선시대 미스터리 역사", "세계사 충격 사건"],
           ["forgotten history documentary", "ancient mystery uncovered", "untold WW2 story"]),
    "미스테리": (["미제사건 미스테리", "기묘한 이야기 실화", "미스터리 수면용 몰아보기"],
             ["unsolved disappearance mystery", "creepy true mystery documentary", "declassified CIA mystery"]),
    "범죄·법": (["실제 사건 범죄 다큐", "사이코패스 범죄 실화", "법원 판결 충격 실화"],
             ["true crime bodycam", "interrogation crime documentary", "cold case solved"]),
    "건강·의학": (["건강 의학 의사 경고", "혈관 신장 건강 신호", "60세 이후 건강 습관"],
              ["doctor warns health signs", "what happens to your body", "hidden symptoms kidney heart"]),
    "다이어트·운동": (["다이어트 살빠지는 습관", "근육 손실 없이 감량", "뱃살 빼는 운동 원리"],
                ["lose weight without losing muscle", "fat loss science animation", "workout mistake explained"]),
    "자기계발·동기부여": (["인간관계 심리 대화습관", "부자 되는 습관 마인드", "자존감 심리학 조언"],
                  ["psychology of quiet people", "dark psychology habits", "stoic philosophy life lessons"]),
    "K-컬처·연예·스포츠": (["연예인 근황 사건", "한국시리즈 프로야구 분석", "아이돌 무대 비하인드"],
                    ["K-pop reaction foreigner", "Korean drama ending explained", "football tactical breakdown"]),
    "여행": (["국내 온천 노천탕 여행", "가성비 해외여행 추천", "겨울 여행지 베스트"],
           ["first time in Korea travel", "hidden places in Japan", "solo travel unexplored country"]),
    "기업·브랜드": (["기업 망한 이유 브랜드", "삼성 애플 전략 비교", "재벌 기업 비하인드"],
                ["how company went bankrupt", "business rise and fall", "billion dollar brand story"]),
    "교육·공부법": (["내신 공부법 노트필기", "영어 공부법 독학", "수능 상위권 비법"],
                ["how to study effectively science", "memory technique learn faster", "math trick visual explained"]),
    "직장·커리어": (["직장인 퇴사 사이다", "면접 합격 연봉 협상", "부업 1인 수익화"],
                ["POV your boss firing", "corporate layoff story", "salary negotiation script"]),
    "중드(중국드라마쇼츠)": (["중국드라마 쇼츠 요약", "회장님 정체 반전 드라마", "시골 청년 명의 드라마"],
                     ["Chinese drama recap billionaire", "CEO secret identity drama", "short drama revenge recap"]),
    "운세": (["사주 관상 대박 운세", "띠별 운세 2026년", "타로 소름돋는 운세"],
           ["zodiac sign tarot reading", "astrology December prediction", "angel number destiny meaning"]),
    "생활·살림": (["생활 꿀팁 살림 노하우", "겨울 난방비 절약 꿀팁", "청소 정리 초간단 방법"],
              ["clever home hacks cleaning", "save electricity winter tips", "minimalist organization hacks"]),
    "동물": (["야생 동물 놀라운 순간", "강아지 고양이 감동 실화", "멸종위기 동물 다큐"],
           ["wild animal rescue story", "rare nature wildlife documentary", "smartest animal behavior"]),
    "영화·드라마 해설": (["영화 결말포함 요약", "애니메이션 1시간 몰아보기", "AI 드라마 단편 영화"],
                  ["movie recap sci-fi explained", "anime lore story explained", "AI short film cinematic"]),
    "괴담·공포·실화": (["무서운 이야기 실화", "귀신 실화 괴담", "전설 야담 도시전설"],
                 ["scary true stories", "creepy ghost stories", "urban legends true stories"]),
    # AI 리얼일상 — AI가 만든 가상 인물이 실제 사람처럼 쇼핑·요리·산책·인터뷰·일상 브이로그·상황극을 하는 영상
    CAT_AI_REAL: (["AI 브이로그 일상", "AI 사람 쇼핑 영상", "AI 생성 리얼 영상"],
                  ["veo 3 ai vlog", "ai generated human shopping", "sora ai realistic daily life"]),
    # AI 수익화·부업 — AI 에이전트·클로드코드·AI 자동화·AI 도구로 실제 돈 버는 방법과 수익화 사례
    CAT_AI_MONEY: (["AI 부업 돈버는법", "AI 자동화 수익화", "클로드 AI 활용 돈벌기"],
                   ["make money with ai agents", "ai automation side hustle", "ai tools make money"]),
    "음식·레시피": (["간단 요리 레시피", "편의점 꿀조합 추천", "길거리 음식 제작"],
                ["easy cooking recipe shorts", "street food compilation", "food science facts"]),
    "자동차·모빌리티": (["자동차 신차 비교", "전기차 배터리 이슈", "폐차 복원 과정"],
                  ["car restoration timelapse", "electric vehicle comparison", "weird cars history"]),
    "인테리어·집꾸미기": (["자취방 인테리어 꿀팁", "다이소 추천템 정리", "원룸 리폼 전후"],
                   ["small apartment makeover", "tiny apartment tour makeover", "home organization tips"]),
    "반려동물": (["강아지 행동 심리", "고양이 집사 꿀팁", "반려견 훈련 방법"],
              ["dog behavior explained", "cat psychology facts", "puppy training tips"]),
    "게임·e스포츠": (["게임 스토리 해설", "e스포츠 경기 분석", "게임 신작 정보"],
                 ["game lore explained", "esports analysis breakdown", "gaming iceberg explained"]),
    "원예·식물": (["식물 키우기 초보", "베란다 텃밭", "다육이 관리법"],
               ["plant care for beginners", "houseplant tour", "balcony vegetable garden"]),
    "낚시": (["바다 낚시 조과", "민물 낚시 채비", "낚시 초보 장비"],
           ["fishing for beginners", "kayak fishing catch", "shore fishing tips"]),
    "레고·미니어처": (["레고 조립 과정", "미니어처 하우스 제작", "레고 디오라마"],
                 ["lego build timelapse", "miniature diorama build", "lego city update"]),
    "책 요약·북튜버": (["책 요약 정리", "독서 노트 추천", "북튜버 리뷰"],
                 ["book summary animation", "self help book summary", "classic novel explained"]),
    "지리·지도": (["지도로 보는 역사", "국경이 이상한 나라", "지리 상식 세계"],
               ["geography facts explained", "maps that changed history", "why borders look like this"]),
    # 아래 9개 분야는 롱폼 시드가 없었다(2026-12-04 추가)
    "명상·힐링": (["명상 수면 음악", "마음 치유 힐링 이야기", "불안 다스리는 호흡법"],
              ["guided sleep meditation", "anxiety relief breathing", "healing relaxing nature sounds"]),
    "심리·인간관계": (["사람 심리 읽는 법", "인간관계 손절 신호", "말 잘하는 사람 심리"],
                 ["body language psychology", "toxic relationship signs", "why people ghost you"]),
    "연애·결혼": (["연애 심리 남자 여자", "이별 후 재회 심리", "결혼 현실 부부 갈등"],
              ["dating psychology men women", "signs he loves you", "marriage red flags"]),
    "유튜브·크리에이터": (["유튜브 알고리즘 수익", "구독자 늘리는 법", "쇼츠 조회수 올리는 법"],
                   ["youtube algorithm explained", "grow youtube channel from zero", "faceless youtube automation"]),
    "육아·가족": (["육아 훈육 방법", "아이 교육 부모 습관", "고부갈등 가족 이야기"],
              ["parenting tips toddler", "raising smart kids habits", "family conflict story"]),
    "정치": (["정치 이슈 분석", "국제정세 전망", "선거 여론 분석"],
           ["geopolitics explained", "world politics analysis", "election explained"]),
    "종교·영성": (["불교 법문 말씀", "성경 말씀 묵상", "영적 깨달음 이야기"],
              ["bible stories explained", "buddhist teachings", "spiritual awakening signs"]),
    "창업·사업": (["소자본 창업 아이템", "사업 성공 실패 사례", "1인 사업 수익"],
              ["small business ideas", "startup failure lessons", "how to start online business"]),
    "철학·인문": (["철학 인생 조언", "니체 쇼펜하우어 명언", "인문학 강의 요약"],
              ["philosophy explained", "Nietzsche wisdom", "meaning of life philosophy"]),
    # 2026-12-05 아침 신규 5개
    "📖 웹툰·만화 요약": (["웹툰 요약", "만화 결말 요약", "웹툰 몰아보기"],
                    ["manhwa recap", "webtoon recap", "manga ending explained"]),
    "🎵 음악·작곡·비트메이킹": (["작곡 독학", "비트메이킹", "AI 작곡"],
                       ["how to make a beat", "music production tutorial", "song breakdown"]),
    "✈️ 항공·사고 분석": (["항공사고 분석", "비행기 추락 사고", "블랙박스 항공"],
                    ["air crash investigation explained", "aviation accident analysis", "pilot error crash"]),
    "🏛️ 건축·도시 이야기": (["건축가 이야기", "도시 설계 비밀", "세계 건축물 이야기"],
                     ["architecture explained", "why cities look like this", "building design secrets"]),
    "🧶 뜨개·바느질 DIY": (["뜨개 초보", "코바늘 가방 만들기", "바느질 수선"],
                     ["crochet for beginners", "sewing tutorial beginner", "knitting tutorial"]),
    # 2026-12-06 아침 신규 5개
    "🔨 목공·DIY 제작": (["목공 DIY 만들기", "원목 가구 제작", "목공 기계 사용법"],
                     ["woodworking build project", "diy furniture build", "woodworking joinery"]),
    "🧩 퍼즐·수학 문제": (["수학 퍼즐 문제 풀이", "성냥개비 퍼즐", "두뇌 퀴즈 문제"],
                     ["math puzzle solution", "matchstick puzzle", "logic riddle brain teaser"]),
    "👨‍💻 코딩·프로그래밍": (["코딩 독학 파이썬", "프로그래밍 입문 강의", "코딩 프로젝트 만들기"],
                        ["coding project tutorial", "learn python beginner", "build app from scratch"]),
    "🏺 고고학·발굴": (["고고학 발굴 유물", "고대 유물 미스터리", "무덤 발굴 이야기"],
                   ["archaeology discovery", "ancient artifact found", "lost civilization found"]),
    "🃏 카드·피규어 수집": (["포켓몬 카드 개봉", "카드 뽑기 수집", "피규어 언박싱"],
                      ["pokemon card opening", "trading card collection", "figure unboxing haul"]),
    # 2026-12-07 아침 신규 5개
    "🎨 그림·드로잉": (["그림 그리기 강좌", "드로잉 과정", "수채화 그리기"],
                     ["drawing tutorial", "speedpaint process", "digital art timelapse"]),
    "🏗️ 중장비·건설": (["중장비 작업", "굴착기 작업", "건설 현장"],
                     ["heavy equipment operation", "excavator working", "construction site"]),
    "🦕 공룡·고생물": (["공룡 이야기", "고생물 화석", "공룡 멸종"],
                     ["paleontology discovery", "dinosaur documentary", "prehistoric animals"]),
    "☕ 커피·홈카페": (["홈카페 레시피", "커피 추출", "핸드드립"],
                     ["home barista", "espresso dial in", "coffee brewing"]),
    "🚂 철도·기차": (["기차 운전실 풍경", "철도 이야기", "지하철 노선"],
                    ["train cab view", "railway history", "train driver view"]),
    "🏕️ 캠핑·차박": (["차박 캠핑", "캠핑 장비 리뷰", "오토캠핑 세팅"],
                   ["car camping setup", "camping gear review", "overlanding build"]),
    "💎 주얼리·명품 감정": (["명품 감정", "금 시세 감정", "주얼리 제작 과정"],
                       ["jewelry appraisal", "gold testing", "luxury authentication"]),
    "🧼 세차·디테일링": (["세차 디테일링", "셀프세차", "자동차 광택 복원"],
                    ["car detailing", "satisfying car wash", "paint correction"]),
    "📸 사진·카메라": (["카메라 사진 강좌", "스마트폰 카메라 설정", "사진 구도"],
                   ["photography tips", "camera settings guide", "mobile photography"]),
    "⚙️ 제조·생산 과정": (["제조 과정", "공장 생산 과정", "제품 만드는 과정"],
                      ["how it is made factory", "factory production process", "mass production"]),
    "🚜 농업·스마트팜": (["농사 수확 현장", "농기계 작업", "스마트팜 재배"],
                     ["modern farming harvest", "farm machine working", "smart farm automation"]),
    "📱 스마트폰 꿀팁": (["스마트폰 숨은 기능", "갤럭시 설정 꿀팁", "아이폰 활용법"],
                     ["smartphone hidden features", "android tips tricks", "iphone settings tips"]),
    "🐝 양봉·벌꿀": (["양봉 벌통 관리", "벌꿀 채취", "양봉 초보"],
                  ["beekeeping honey harvest", "wild honey harvest", "beekeeping beginner"]),
    "🚚 트럭·운송": (["트럭 기사 하루", "화물차 운전", "트레일러 운송"],
                  ["truck driver pov", "trucking life", "semi truck driving"]),
    "🖨️ 3D 프린팅": (["3D 프린터 출력", "3D 프린팅 피규어", "3D 모델링 출력"],
                   ["3d printing timelapse", "3d printed figure", "3d printer build"]),
    "🧾 세금·연말정산": (["연말정산 환급", "종합소득세 절세", "상속세 증여세 절세"],
                   ["tax refund explained", "how income tax works", "tax saving strategies"]),
    "🧴 뷰티·화장품 성분": (["화장품 성분 분석", "피부과 화장품 추천", "앰플 성분"],
                    ["skincare ingredients explained", "cosmetic chemistry", "dermatologist skincare"]),
    "⚰️ 상속·유언·장례": (["상속 유언 재산분할", "장례 절차 비용", "유산 상속 소송"],
                   ["estate planning explained", "inheritance law explained", "funeral costs explained"]),
    "🛠️ 공구·전동공구": (["전동공구 비교", "공구 리뷰", "임팩 드릴 비교"],
                    ["power tool comparison", "tool review torture test", "best impact driver"]),
    "🌋 재난·자연재해 분석": (["지진 대피 방법", "태풍 경로 분석", "화산 폭발"],
                      ["earthquake simulation", "how tsunami forms", "volcano eruption explained"]),
    # 2026-12-11 아침 신규 5개
    "🚁 드론·FPV 항공촬영": (["드론 항공촬영", "FPV 드론 비행", "드론 풍경 영상"],
                     ["FPV drone freestyle", "drone cinematic footage", "drone shot"]),
    "🧰 고장 수리·복원": (["고장난 물건 복원", "오래된 기계 수리", "복원 과정"],
                   ["restoration broken", "repair restoration", "restoring old"]),
    "🎩 마술·카드 트릭": (["마술 배우기", "카드 마술", "마술 트릭"],
                   ["magic trick revealed", "card magic tutorial", "close up magic"]),
    "🎭 스톱모션·클레이 애니": (["스톱모션 제작", "클레이 애니메이션", "인형 만들기"],
                      ["stop motion animation", "claymation", "puppet making"]),
    "♟️ 체스·보드게임": (["체스 강좌", "체스 경기", "체스 분석"],
                  ["chess", "chess tactics", "chess match"]),
    "🚲 자전거·라이딩": (["자전거 라이딩", "로드바이크 주행", "자전거 국토종주"],
                  ["cycling pov", "road bike ride", "bikepacking"]),
    "🚢 선박·해운": (["컨테이너선", "선박 운항 현장", "배 만드는 과정"],
                 ["container ship tour", "cargo ship life", "ship building process"]),
    "🛡️ 보험·연금 설계": (["보험 리모델링", "연금저축 노후", "실손보험 비교"],
                   ["insurance explained", "pension retirement explained", "annuity explained"]),
    "⛳ 골프·스윙 분석": (["골프 스윙 분석", "골프 레슨", "골프 장비 비교"],
                  ["golf swing analysis", "golf lesson", "golf equipment comparison"]),
    "🧵 가죽공예": (["가죽공예", "가죽 지갑 만들기", "가죽 가공 과정"],
               ["leathercraft", "leather wallet making", "leather working process"]),
    # 2026-12-13 아침 신규 5개
    "🪵 벌목·장작": (["벌목 작업", "장작 만들기", "나무 베는 기술"],
                  ["tree felling logging", "firewood processing", "chainsaw milling"]),
    "🚿 배관·설비": (["배관 수리", "설비 배관 작업", "누수 수도관 수리"],
                  ["plumbing repair", "pipe fitting work", "drain cleaning"]),
    "🕳️ 동굴·지하 탐험": (["동굴 탐험", "폐광 탐험", "지하 탐사"],
                     ["cave exploration", "abandoned mine exploring", "caving expedition"]),
    "🧪 화학·실험": (["화학 실험", "과학 실험 재현", "액체질소 실험"],
                  ["chemistry experiment", "lab experiment", "liquid nitrogen experiment"]),
    "🥫 비상식량·생존준비": (["비상식량 만들기", "생존 가방 준비", "비상용품 점검"],
                     ["emergency food storage", "prepper supplies", "survival kit build"]),
    "⌚ 시계 수리·무브먼트": (["시계 수리", "명품시계 오버홀", "시계 분해 조립"],
                        ["watch repair", "watch restoration", "watchmaker movement"]),
    "🧗 클라이밍·볼더링": (["클라이밍", "볼더링", "실내암장 기술"],
                     ["climbing technique", "bouldering tips", "climbing training"]),
    "🐜 곤충·개미 사육": (["개미 키우기", "곤충 사육", "사슴벌레 키우기"],
                    ["ant farm", "insect breeding", "beetle keeping"]),
    "🎻 악기 제작·수리": (["기타 제작", "바이올린 수리", "피아노 조율"],
                    ["guitar building", "violin repair", "piano tuning"]),
    "🐍 파충류·양서류 사육": (["파충류 키우기", "뱀 키우기", "도마뱀 사육"],
                       ["reptile keeping", "snake enclosure", "gecko care"]),
    # 2026-12-15 아침 신규 5개
    "🚦 블랙박스·교통사고 분석": (["블랙박스 사고 영상", "교통사고 과실 분석", "접촉사고 판례"],
                          ["dashcam crash compilation", "who is at fault accident", "dashcam analysis"]),
    "⚡ 전기·배선 공사": (["전기 배선 작업", "전기공사 현장", "분전반 교체"],
                    ["electrician work", "house wiring explained", "electrical diy"]),
    "🧱 타일·미장 시공": (["타일 시공", "미장 작업", "욕실 타일"],
                    ["tile installation", "plastering wall", "satisfying tiling"]),
    "🌿 조경·잔디 관리": (["조경 공사", "잔디 관리", "정원 만들기"],
                    ["landscaping yard", "lawn care", "garden makeover"]),
    "🪙 화폐·동전·지폐 수집": (["동전 수집", "옛날 동전 가격", "지폐 수집"],
                        ["coin collection", "rare coins worth", "currency collection"]),
    # ---- 2026-12-16 추가: 분야 98 → 103 ----
    "🪖 밀리터리·무기 해설": (["전차 비교 분석", "무기 원리 3D", "한국 군사력 비교"],
                       ["military weapons explained", "tank armor analysis", "how missile works 3d"]),
    "🖼️ 명화·미술사 해설": (["명화 해설", "미술사 이야기", "명화 속 숨은 이야기"],
                     ["famous painting explained", "art history documentary", "hidden meaning painting"]),
    "🎾 테니스·배드민턴": (["배드민턴 스매시 교정", "테니스 스윙 교정", "배드민턴 레슨"],
                    ["badminton technique analysis", "tennis forehand technique", "badminton smash tips"]),
    "🖥️ PC 조립·벤치마크": (["컴퓨터 조립 방법", "그래픽카드 벤치마크", "PC 견적 추천"],
                     ["pc build guide", "gpu benchmark comparison", "budget pc build"]),
    "🐉 세계 신화·전설": (["그리스 로마 신화 해설", "신화 전설 이야기", "북유럽 신화"],
                    ["greek mythology explained", "norse mythology story", "egyptian mythology explained"]),
    # ---- 2026-12-17 추가: 분야 103 → 108 ----
    "🔪 금속공예·단조": (["단조 칼 만들기", "대장장이 공방", "금속 공예 제작"],
                    ["knife making forging", "blacksmithing forge", "damascus knife making"]),
    "🏺 도자기·도예": (["도자기 물레", "도예 과정", "도자기 공방"],
                  ["pottery wheel", "ceramic making", "pottery making process"]),
    "🎱 당구·3쿠션": (["당구 3쿠션 시스템", "당구 강좌 기술", "당구 경기 명장면"],
                  ["billiards pool tutorial", "3 cushion billiards system", "pool trick shots"]),
    "🏂 스키·스노보드": (["스노보드 카빙", "스키 강습", "스키 스노보드 기술"],
                    ["snowboard carving", "ski technique", "skiing tutorial"]),
    "📼 레트로 광고·옛날 CF": (["옛날 광고", "80년대 CF", "레트로 광고"],
                          ["retro commercials", "vintage tv ads", "old commercials"]),
    # ---- 2026-12-18 추가: 분야 108 → 113 ----
    "🏍️ 모터사이클·바이크": (["바이크 정비", "오토바이 라이딩", "모터사이클 시승"],
                        ["motorcycle rebuild", "motorcycle review", "motogp explained"]),
    "🕯️ 캔들·레진 공예": (["캔들 만들기", "레진 공예", "석고 방향제 만들기"],
                     ["candle making", "resin art tutorial", "epoxy resin craft"]),
    "💅 네일아트": (["네일아트", "젤네일 하는법", "네일 디자인"],
                ["nail art tutorial", "gel nails at home", "nail design ideas"]),
    "⌨️ 키보드 커스텀": (["키보드 커스텀", "기계식 키보드 조립", "키캡 리뷰"],
                    ["custom keyboard build", "mechanical keyboard sound test", "keycap review"]),
    "🤿 스쿠버 다이빙·수중": (["스쿠버다이빙", "프리다이빙", "다이빙 사고 분석"],
                        ["scuba diving", "freediving underwater", "cave diving story"]),
    # ---- 2026-12-19 추가: 분야 113 → 118 ----
    "🥊 복싱·격투 기술": (["복싱 기술 분석", "복싱 스텝 교정", "주짓수 기술"],
                    ["boxing technique breakdown", "boxing footwork", "bjj technique"]),
    "📔 다꾸·저널링": (["다이어리 꾸미기", "다꾸", "불렛저널"],
                ["journaling ideas", "junk journal", "bullet journal setup"]),
    "🫧 유리공예·블로잉": (["유리 공예", "유리 부는", "글라스 아트"],
                    ["glass blowing", "glass art", "glassmaking process"]),
    "🧸 프라모델·건프라": (["프라모델 제작", "건프라 조립", "프라모델 리뷰"],
                    ["gunpla build", "model kit build", "gundam model review"]),
    "🏊 수영·영법": (["수영 강습", "자유형 강좌", "평영 발차기"],
               ["swimming technique", "freestyle swimming tips", "how to swim faster"]),
    # ---- 2026-12-20 추가: 분야 118 → 123 ----
    "🎧 ASMR·수면 소리": (["ASMR 수면 소리", "ASMR 키보드 소리", "ASMR 꿀잠"],
                     ["asmr sleep sounds", "asmr no talking", "asmr satisfying triggers"]),
    "🦷 치과·구강 관리": (["치과 잇몸 관리", "치아 건강 양치법", "치약 추천"],
                    ["dental health explained", "gum disease treatment", "teeth whitening dentist"]),
    "🧊 큐브·스피드큐빙": (["루빅스 큐브 공식", "큐브 맞추는 법", "스피드큐빙"],
                      ["rubiks cube solve", "speedcubing", "cube unboxing review"]),
    "🦜 앵무새·새 키우기": (["앵무새 키우기", "앵무새 훈련", "반려새 일상"],
                      ["parrot care", "parrot training", "pet bird tips"]),
    "🃏 포커·홀덤 전략": (["포커 전략", "텍사스 홀덤 강의", "포커 핸드 분석"],
                    ["poker strategy", "texas holdem explained", "poker hand analysis"]),
    "🖋️ 캘리그라피·만년필": (["만년필 캘리그라피", "만년필 잉크 리뷰", "딥펜 손글씨"],
                       ["fountain pen calligraphy", "handwriting ink review", "dip pen calligraphy"]),
    "🧶 터프팅·러그 제작": (["터프팅 러그 만들기", "터프팅건 공방", "커스텀 러그 제작"],
                      ["tufting rug making", "custom rug tufting", "tufting gun"]),
    "🪨 원석·광물 채굴·연마": (["원석 채굴 쪼개기", "크리스탈 원석 연마", "자수정 지오드"],
                        ["geode cracking crystal", "gemstone cutting polishing", "rockhounding crystals"]),
    "📚 제본·북바인딩": (["수제 제본 북바인딩", "책 복원 제본", "가죽 책 만들기"],
                    ["bookbinding handmade", "book restoration", "leather bookbinding"]),
    "💮 실링왁스·스탬프 공예": (["실링왁스 스탬프", "왁스실링 아트", "수제 도장 각인"],
                         ["wax seal stamp", "wax sealing art", "custom stamp carving"]),
    "🐠 수족관·아쿠아스케이프": (["아쿠아스케이프 세팅", "수초어항 레이아웃", "미니 어항 만들기"],
                          ["aquascape planted tank build", "nano aquarium setup", "nature aquarium layout"]),
    "🔬 현미경·초근접 관찰": (["현미경 확대 관찰", "초근접 매크로 촬영", "세균 현미경 영상"],
                         ["under the microscope", "microscope zoom", "macro photography world"]),
    "🪆 테라리움·이끼 아트": (["테라리움 만들기", "밀폐 이끼 테라리움", "비바리움 세팅"],
                         ["closed terrarium build", "moss terrarium diy", "ecosystem jar timelapse"]),
    "📜 종이접기·오리가미": (["종이접기 드래곤", "고난도 종이접기", "오리가미 타임랩스"],
                        ["complex origami timelapse", "origami dragon tutorial", "paper folding art"]),
    "🖨️ 판화·리노컷 공예": (["리노컷 판화 제작", "목판화 조각 과정", "실크스크린 수제 제작"],
                        ["linocut printmaking", "woodblock carving process", "screen printing diy"]),
    "🏎️ F1·모터스포츠 분석": (["F1 분석", "포뮬러1 해설", "F1 전략"],
                        ["F1 analysis", "Formula 1 explained", "F1 race breakdown"]),
    "👟 스니커즈·신발 복원": (["스니커즈 리뷰", "신발 복원", "운동화 세척"],
                         ["sneaker restoration", "shoe cleaning asmr", "sneaker collection"]),
    "🧴 향수·프래그런스": (["향수 리뷰", "향수 추천", "향수 계열"],
                       ["perfume review", "fragrance collection", "cologne review"]),
    "⚽ 축구 전술·분석": (["축구 전술 분석", "축구 전술", "축구 전술 해설"],
                       ["football tactics analysis", "soccer tactics explained", "tactical analysis football"]),
    "🪢 매듭공예·마크라메": (["마크라메", "매듭공예", "만능 매듭"],
                         ["macrame tutorial", "macrame knot", "knot tying craft"]),
    "🪓 부쉬크래프트·쉘터": (["부쉬크래프트", "생존 쉘터 만들기", "야생 오두막 짓기"],
                        ["bushcraft shelter", "wilderness survival shelter", "log cabin bushcraft"]),
    "🍄 버섯·균사 재배": (["버섯 키우기", "표고버섯 재배", "버섯 재배"],
                       ["mushroom cultivation", "growing mushrooms", "mushroom farming"]),
    "🪴 분재·펜징": (["분재", "분재 키우기", "소나무 분재"],
                  ["bonsai tree", "bonsai care", "bonsai pruning"]),
    "🏇 경마·승마": (["경마 분석", "경마 예상", "승마"],
                 ["horse racing analysis", "equestrian", "horse riding"]),
    "🥾 등산·백패킹": (["등산 코스", "백패킹", "등산 장비"],
                  ["hiking trail", "backpacking", "ultralight backpacking"]),
    "🎤 보컬·발성": (["보컬 레슨", "발성 연습", "노래 잘하는 법"],
                 ["vocal technique", "singing lessons", "how to sing better"]),
    "🐣 양계·병아리 부화": (["병아리 부화", "양계장 병아리", "닭 키우기"],
                    ["egg incubator", "chick hatching", "backyard chickens"]),
    "🚐 캠핑카·밴 개조": (["캠핑카 제작", "카라반 개조", "캠핑카 리모델링"],
                    ["van conversion build", "camper van build", "campervan conversion"]),
    "💆 마사지·지압": (["마사지 방법", "지압법", "셀프 마사지"],
                  ["massage techniques", "self massage", "cupping therapy"]),
    "🪑 가구 리폼·업사이클": (["가구 리폼", "가구 업사이클", "장롱 리폼"],
                       ["furniture flip", "furniture makeover", "furniture upcycle"]),
    "🎮 인디게임 개발": (["인디게임 개발", "유니티 게임 만들기", "게임 개발 일지"],
                    ["indie game devlog", "unity game tutorial", "godot tutorial"]),
    "🗣️ 어원·언어학": (["단어 어원", "우리말 어원", "한자 어원"],
                   ["etymology explained", "word origins", "english word origins"]),
    "📈 주식·투자 차트 분석": (["주식 차트 분석", "주식 차트 강의", "주식 초보 공부"],
                       ["stock chart analysis", "how to read stock charts", "technical analysis tutorial"]),
    "🐄 낙농·목장": (["낙농가 일상", "젖소 농장", "젖소 이야기"],
                 ["dairy farm", "cow milking", "dairy farming"]),
    "🇯🇵 일본어 공부": (["일본어 회화", "일본어 독학", "일본어 단어"],
                   ["learn Japanese", "japanese phrases", "japanese listening practice"]),
    "🌉 교량·댐·토목 구조": (["교량 건설", "댐 건설", "터널 공사"],
                     ["bridge construction", "dam engineering", "tunnel boring machine"]),
    "⚙️ 기계·엔진 작동 원리": (["엔진 작동 원리", "기계 원리 3D", "변속기 원리"],
                      ["how engines work", "mechanical engineering animation", "how a transmission works"]),
    "🧠 뇌과학·인지과학": (["뇌과학", "뇌 구조", "인지 편향"],
                    ["neuroscience explained", "how the brain works", "cognitive bias"]),
    "🔩 반도체·칩 공정": (["반도체 원리", "반도체 공정", "반도체 8대 공정"],
                    ["how semiconductors work", "chip manufacturing explained", "how chips are made"]),
    "🇨🇳 중국어 공부": (["중국어 회화", "중국어 독학", "중국어 배우기"],
                   ["learn Chinese", "chinese phrases", "mandarin lessons"]),
    "🧬 유전자·진화 과학": (["진화론", "유전자 DNA", "인류 진화"],
                    ["evolution explained", "genetics explained", "how life began"]),
    "🚀 로켓·항공우주 공학": (["로켓 발사", "우주선 원리", "로켓 엔진"],
                     ["rocket engineering", "how rockets work", "rocket engine explained"]),
    "🚗 초보 운전·주차": (["초보 운전", "주차 꿀팁", "운전 잘하는 법"],
                   ["driving tips for beginners", "parking tips", "parallel parking"]),
    "⚔️ 전쟁사·전투 분석": (["전쟁사", "전투 분석", "세계 전쟁사"],
                    ["battle tactics explained", "military history animated", "war history explained"]),
    "💊 영양제·보충제 성분": (["영양제 추천", "비타민 영양제", "영양제 성분"],
                      ["supplement ingredients", "creatine explained", "vitamin supplements"]),
    "💡 발명·특허 이야기": (["발명품", "발명 이야기", "위대한 발명"],
                    ["invention history", "how inventions work", "inventions that changed the world"]),
    "☢️ 원자력·핵 발전 원리": (["원자력", "원자력 발전 원리", "원자력 발전소 원리"],
                     ["how nuclear power works", "nuclear reactor explained", "how a nuclear power plant works"]),
    "🧯 소방·화재 안전": (["소방 안전 교육", "화재 대피", "소화기 사용법"],
                   ["fire safety tips", "fire evacuation", "fire safety"]),
    "🧼 수제 비누·배쓰밤": (["비누 만들기", "배쓰밤 만들기", "천연 비누 만들기"],
                     ["soap making", "soap making DIY", "bath bomb making"]),
    "🇰🇷 한국어 공부": (["한국어 배우기", "한국어 공부", "한국어 기초"],
                   ["learn korean", "korean phrases", "korean alphabet"]),
    "🏐 배구·전술 분석": (["배구 스파이크", "배구 전술", "배구 리베로"],
                   ["volleyball spike", "volleyball tactics", "volleyball libero"]),
    "🐋 해양·심해 생물": (["심해 생물", "심해 괴물", "대왕오징어"],
                    ["deep sea creatures", "deep sea mysteries", "giant squid"]),
    "🧺 세탁·얼룩 제거": (["얼룩 제거", "세탁 꿀팁", "패딩 세탁"],
                   ["stain removal", "laundry hacks", "how to remove stains"]),
    "🏓 탁구·기술 분석": (["탁구 기술", "탁구 강좌", "탁구 서브"],
                   ["table tennis tips", "table tennis serve", "table tennis tutorial"]),
    "🥁 드럼·타악기 강좌": (["드럼 강좌", "드럼 연주", "드럼 커버"],
                     ["drum tutorial", "drum cover", "drum lesson"]),
    "🎹 피아노 강좌·연주": (["피아노 강좌", "피아노 독학", "피아노 연주"],
                     ["piano tutorial", "piano cover", "how to play piano"]),
    "🏀 농구 기술·전술 분석": (["농구 레슨", "농구 드리블", "농구 슈팅"],
                      ["basketball drills", "basketball shooting tips", "basketball handles"]),
    "🚑 응급처치·심폐소생술": (["응급처치", "심폐소생술", "하임리히법"],
                      ["first aid", "CPR tutorial", "choking first aid"]),
    "⛸️ 피겨 스케이팅·기술": (["피겨 스케이팅", "피겨 점프", "피겨 기술"],
                      ["figure skating", "figure skating jumps", "figure skating analysis"]),
    "⚾ 야구 기술·전술 분석": (["야구 레슨", "야구 투구", "야구 타격"],
                      ["baseball tips", "hitting mechanics", "pitching mechanics"]),
    "🤸 맨몸운동·캘리스테닉스": (["맨몸운동", "철봉 운동", "푸시업 자세"],
                        ["calisthenics", "pull up training", "bodyweight workout"]),
    "🔪 주방·칼질": (["칼질 잘하는 법", "칼 갈기", "주방 칼 추천"],
                 ["knife skills", "knife sharpening", "chef knife"]),
    "🤖 로봇·로보틱스": (["로봇 기술", "휴머노이드 로봇", "로봇 공학"],
                    ["robotics engineering", "humanoid robot", "robot build"]),
    "💤 수면 과학": (["수면 과학", "잠의 원리", "수면 부족 증상"],
                 ["sleep science", "why we sleep", "sleep deprivation effects"]),
    "🛰️ 인공위성·위성사진": (["인공위성", "정찰위성", "위성 사진 분석"],
                      ["satellite imagery", "spy satellite", "satellite analysis"]),
    "🎬 영상 편집·프리미어": (["영상 편집 강좌", "프리미어 프로 강좌", "캡컷 편집"],
                     ["video editing tutorial", "premiere pro tutorial", "capcut tutorial"]),
    "🎸 기타 강좌·연주": (["기타 강좌", "통기타 레슨", "기타 연주"],
                     ["guitar lesson", "guitar tutorial", "fingerstyle guitar"]),
    "🏠 부동산·청약": (["아파트 청약", "부동산 전망", "부동산 경매"],
                  ["real estate explained", "home buying tips", "real estate investing"]),
    "💇 헤어·셀프 스타일": (["셀프 커트", "셀프 염색", "헤어 스타일링"],
                     ["hair tutorial", "haircut tutorial", "hair styling tips"]),
    "🍞 베이킹·제과": (["베이킹 레시피", "홈베이킹", "제과제빵"],
                 ["baking recipe", "bread baking", "cake recipe"]),
}

# 쇼츠 시드: 분야 -> (국내 3, 해외 3). "#shorts"가 붙은 검색어 + 이번 주·4분 미만 필터(SP_SHORTS)
SHORTS_SEEDS_BY_CAT = {
    "해외 반응·국뽕": (["외국인 한국 반응 #shorts", "일본 반응 한국 #shorts", "한국 놀라운 외국인 #shorts"],
                  ["foreigner reacts Korea #shorts", "why Korea is #shorts", "Korean culture shock #shorts"]),
    "사연": (["사연 쇼츠", "사이다 사연 #shorts", "시댁 사연 #shorts"],
           ["reddit story #shorts", "revenge story #shorts", "aita story #shorts"]),
    "경제": (["경제 상식 #shorts", "부동산 금리 #shorts", "재테크 #shorts"],
           ["economy explained #shorts", "money facts #shorts", "billionaire habits #shorts"]),
    "테크·AI·IT": (["AI 신기술 #shorts", "AI 충격 #shorts", "IT 신제품 #shorts"],
               ["AI tech #shorts", "ai news #shorts", "future technology #shorts"]),
    "과학·우주": (["우주 상식 #shorts", "과학 실험 #shorts", "신기한 과학 #shorts"],
              ["space facts #shorts", "science facts #shorts", "universe mystery #shorts"]),
    "역사": (["역사 상식 #shorts", "한국사 #shorts", "세계사 사건 #shorts"],
           ["history facts #shorts", "ancient history #shorts", "ww2 facts #shorts"]),
    "미스테리": (["미스테리 #shorts", "미제사건 #shorts", "기묘한 이야기 #shorts"],
             ["unsolved mystery #shorts", "creepy mystery #shorts", "disappearance case #shorts"]),
    "범죄·법": (["실화 범죄 #shorts", "범죄 사건 #shorts", "판결 #shorts"],
             ["true crime #shorts", "cold case #shorts", "crime story #shorts"]),
    "건강·의학": (["건강 상식 #shorts", "의사 경고 #shorts", "혈관 건강 #shorts"],
              ["health facts #shorts", "doctor warns #shorts", "body signs #shorts"]),
    "다이어트·운동": (["다이어트 운동 #shorts", "뱃살 빼기 #shorts", "홈트 #shorts"],
                ["fat loss #shorts", "workout tips #shorts", "lose belly fat #shorts"]),
    "자기계발·동기부여": (["자기계발 #shorts", "동기부여 명언 #shorts", "부자 습관 #shorts"],
                  ["psychology facts #shorts", "motivation #shorts", "stoic quotes #shorts"]),
    "K-컬처·연예·스포츠": (["K팝 무대 #shorts", "연예인 #shorts", "야구 하이라이트 #shorts"],
                    ["kpop #shorts", "korean drama #shorts", "football skills #shorts"]),
    "여행": (["여행지 추천 #shorts", "국내 여행 #shorts", "해외여행 꿀팁 #shorts"],
           ["travel #shorts", "hidden places #shorts", "travel tips #shorts"]),
    "기업·브랜드": (["브랜드 몰락 #shorts", "기업 이야기 #shorts", "재벌 #shorts"],
                ["brand history #shorts", "company story #shorts", "business facts #shorts"]),
    "교육·공부법": (["공부법 #shorts", "수능 공부 #shorts", "영어 공부 #shorts"],
                ["study tips #shorts", "learn faster #shorts", "math tricks #shorts"]),
    "직장·커리어": (["직장인 #shorts", "퇴사 #shorts", "면접 #shorts"],
                ["career tips #shorts", "boss pov #shorts", "job interview #shorts"]),
    "중드(중국드라마쇼츠)": (["중국드라마 #shorts", "중드 요약 #shorts", "회장님 반전 #shorts"],
                     ["cdrama recap #shorts", "chinese short drama #shorts", "ceo identity drama #shorts"]),
    "운세": (["운세 #shorts", "타로 #shorts", "띠별 운세 #shorts"],
           ["tarot reading #shorts", "zodiac #shorts", "astrology #shorts"]),
    "생활·살림": (["살림 꿀팁 #shorts", "청소 꿀팁 #shorts", "절약 #shorts"],
              ["home hacks #shorts", "cleaning hacks #shorts", "life hacks #shorts"]),
    "동물": (["동물 #shorts", "야생동물 #shorts", "동물 구조 #shorts"],
           ["wildlife #shorts", "animal rescue #shorts", "amazing animals #shorts"]),
    "영화·드라마 해설": (["영화 해설 #shorts", "영화 요약 #shorts", "드라마 결말 #shorts"],
                  ["movie recap #shorts", "movie explained #shorts", "anime recap #shorts"]),
    "괴담·공포·실화": (["무서운 이야기 #shorts", "귀신 괴담 #shorts", "공포 실화 #shorts"],
                 ["scary story #shorts", "ghost story #shorts", "creepy true story #shorts"]),
    CAT_AI_REAL: (["AI 브이로그 #shorts", "AI 생성 영상 #shorts", "AI 일상 #shorts"],
                  ["ai generated #shorts", "veo 3 #shorts", "ai vlog #shorts"]),
    CAT_AI_MONEY: (["AI 부업 #shorts", "AI 돈벌기 #shorts", "챗GPT 수익 #shorts"],
                   ["make money ai #shorts", "ai side hustle #shorts", "passive income ai #shorts"]),
    "음식·레시피": (["간단 요리 #shorts", "편의점 꿀조합 #shorts", "길거리 음식 #shorts"],
                ["easy recipe #shorts", "street food #shorts", "cooking hacks #shorts"]),
    "자동차·모빌리티": (["자동차 #shorts", "전기차 #shorts", "폐차 복원 #shorts"],
                  ["car restoration #shorts", "electric car #shorts", "supercar #shorts"]),
    "인테리어·집꾸미기": (["원룸 리폼 #shorts", "자취방 꾸미기 #shorts", "다이소 인테리어 #shorts"],
                   ["home decor #shorts", "room makeover #shorts", "apartment tour #shorts"]),
    "반려동물": (["강아지 훈련 #shorts", "고양이 행동 #shorts", "반려견 꿀팁 #shorts"],
              ["cat facts #shorts", "dog training #shorts", "puppy #shorts"]),
    "게임·e스포츠": (["게임 상식 #shorts", "게임 스토리 #shorts", "e스포츠 #shorts"],
                 ["gaming facts #shorts", "game lore #shorts", "esports highlights #shorts"]),
    "원예·식물": (["식물 키우기 #shorts", "텃밭 #shorts", "다육이 #shorts"],
               ["plant care #shorts", "gardening hacks #shorts", "houseplants #shorts"]),
    "낚시": (["낚시 #shorts", "바다낚시 #shorts", "낚시 채비 #shorts"],
           ["fishing #shorts", "big catch fishing #shorts", "fishing tips #shorts"]),
    "레고·미니어처": (["레고 #shorts", "레고 조립 #shorts", "미니어처 #shorts"],
                 ["miniature #shorts", "lego build #shorts", "diorama #shorts"]),
    "책 요약·북튜버": (["책 요약 #shorts", "책 추천 #shorts", "독서 #shorts"],
                 ["book summary #shorts", "book recommendations #shorts", "booktok #shorts"]),
    "지리·지도": (["지리 상식 #shorts", "지도 #shorts", "나라 비교 #shorts"],
               ["geography #shorts", "map facts #shorts", "country facts #shorts"]),
    "심리·인간관계": (["심리 #shorts", "인간관계 #shorts", "손절 #shorts"],
                 ["psychology #shorts", "relationship advice #shorts", "body language #shorts"]),
    "정치": (["정치 이슈 #shorts", "국회 #shorts", "대통령 #shorts"],
           ["politics #shorts", "geopolitics #shorts", "election #shorts"]),
    "육아·가족": (["육아 꿀팁 #shorts", "아이 훈육 #shorts", "고부갈등 #shorts"],
              ["parenting tips #shorts", "toddler hacks #shorts", "family story #shorts"]),
    "연애·결혼": (["연애 심리 #shorts", "이별 #shorts", "결혼 현실 #shorts"],
              ["dating tips #shorts", "relationship red flags #shorts", "marriage advice #shorts"]),
    "창업·사업": (["창업 #shorts", "사업 아이템 #shorts", "자영업 #shorts"],
              ["startup #shorts", "business ideas #shorts", "entrepreneur #shorts"]),
    "철학·인문": (["철학 #shorts", "니체 명언 #shorts", "인문학 #shorts"],
              ["philosophy #shorts", "nietzsche quotes #shorts", "life lessons #shorts"]),
    "종교·영성": (["불교 #shorts", "성경 #shorts", "법문 #shorts"],
              ["bible #shorts", "buddhism #shorts", "spirituality #shorts"]),
    "명상·힐링": (["명상 #shorts", "힐링 #shorts", "마음 챙김 #shorts"],
              ["meditation #shorts", "healing #shorts", "mindfulness #shorts"]),
    "유튜브·크리에이터": (["유튜브 수익 #shorts", "유튜브 알고리즘 #shorts", "구독자 늘리기 #shorts"],
                   ["youtube growth #shorts", "youtube tips #shorts", "content creator #shorts"]),
    "📖 웹툰·만화 요약": (["웹툰 요약 #shorts", "만화 요약 #shorts", "로판 웹툰 #shorts"],
                    ["manhwa recap #shorts", "webtoon recap #shorts", "manga recap #shorts"]),
    "🎵 음악·작곡·비트메이킹": (["비트메이킹 #shorts", "작곡 #shorts", "AI 노래 #shorts"],
                       ["how to make a beat #shorts", "music producer #shorts", "beat making #shorts"]),
    "✈️ 항공·사고 분석": (["항공사고 #shorts", "비행기 사고 #shorts", "조종사 실수 #shorts"],
                    ["plane crash #shorts", "aviation #shorts", "air crash #shorts"]),
    "🏛️ 건축·도시 이야기": (["건축 #shorts", "도시 설계 #shorts", "세계 건축물 #shorts"],
                     ["architecture #shorts", "city design #shorts", "building facts #shorts"]),
    "🧶 뜨개·바느질 DIY": (["뜨개 #shorts", "바느질 #shorts", "코바늘 #shorts"],
                     ["crochet #shorts", "sewing #shorts", "knitting #shorts"]),
    "🔨 목공·DIY 제작": (["목공 #shorts", "가구 만들기 #shorts", "DIY 목공 #shorts"],
                     ["woodworking #shorts", "diy wood #shorts", "satisfying woodworking #shorts"]),
    "🧩 퍼즐·수학 문제": (["수학 퍼즐 #shorts", "퀴즈 문제 #shorts", "두뇌 게임 #shorts"],
                     ["math puzzle #shorts", "riddle #shorts", "brain teaser #shorts"]),
    "👨‍💻 코딩·프로그래밍": (["코딩 #shorts", "파이썬 #shorts", "코딩 팁 #shorts"],
                        ["coding #shorts", "programming #shorts", "python tips #shorts"]),
    "🏺 고고학·발굴": (["고고학 #shorts", "유물 #shorts", "발굴 #shorts"],
                   ["archaeology #shorts", "ancient artifact #shorts", "lost civilization #shorts"]),
    "🃏 카드·피규어 수집": (["포켓몬 카드 #shorts", "카드 개봉 #shorts", "피규어 #shorts"],
                      ["pokemon cards #shorts", "card opening #shorts", "figure collection #shorts"]),
    # 2026-12-07 아침 신규 5개
    "🎨 그림·드로잉": (["그림 그리기 #shorts", "드로잉 #shorts", "수채화 #shorts"],
                     ["drawing #shorts", "speedpaint #shorts", "art tutorial #shorts"]),
    "🏗️ 중장비·건설": (["굴착기 #shorts", "중장비 #shorts", "건설 #shorts"],
                     ["excavator #shorts", "heavy equipment #shorts", "construction #shorts"]),
    "🦕 공룡·고생물": (["공룡 #shorts", "화석 #shorts", "고생물 #shorts"],
                     ["dinosaur #shorts", "paleontology #shorts", "fossil #shorts"]),
    "☕ 커피·홈카페": (["홈카페 #shorts", "커피 #shorts", "라떼 #shorts"],
                     ["coffee #shorts", "home barista #shorts", "espresso #shorts"]),
    "🚂 철도·기차": (["기차 #shorts", "철도 #shorts", "지하철 #shorts"],
                    ["train #shorts", "railway #shorts", "subway #shorts"]),
    "🏕️ 캠핑·차박": (["차박 #shorts", "캠핑 #shorts", "캠핑 요리 #shorts"],
                   ["car camping #shorts", "camping #shorts", "camp setup #shorts"]),
    "💎 주얼리·명품 감정": (["명품 감정 #shorts", "금 감정 #shorts", "주얼리 #shorts"],
                       ["jewelry appraisal #shorts", "gold test #shorts", "luxury fake #shorts"]),
    "🧼 세차·디테일링": (["세차 #shorts", "셀프세차 #shorts", "광택 #shorts"],
                    ["car detailing #shorts", "car wash #shorts", "satisfying wash #shorts"]),
    "📸 사진·카메라": (["카메라 #shorts", "사진 잘 찍는 법 #shorts", "인생샷 #shorts"],
                   ["photography #shorts", "camera tips #shorts", "photo hacks #shorts"]),
    "⚙️ 제조·생산 과정": (["제조 과정 #shorts", "공장 #shorts", "만드는 과정 #shorts"],
                      ["how it's made #shorts", "factory #shorts", "production line #shorts"]),
    "🚜 농업·스마트팜": (["농사 #shorts", "농기계 #shorts", "수확 #shorts"],
                     ["farming #shorts", "harvest #shorts", "agriculture #shorts"]),
    "📱 스마트폰 꿀팁": (["스마트폰 꿀팁 #shorts", "휴대폰 설정 #shorts", "핸드폰 기능 #shorts"],
                     ["phone tips #shorts", "smartphone hacks #shorts", "android tricks #shorts"]),
    "🐝 양봉·벌꿀": (["양봉 #shorts", "벌꿀 #shorts", "벌통 #shorts"],
                  ["beekeeping #shorts", "honey harvest #shorts", "beehive #shorts"]),
    "🚚 트럭·운송": (["트럭 #shorts", "화물차 #shorts", "운송 #shorts"],
                  ["truck #shorts", "trucking #shorts", "truck driver #shorts"]),
    "🖨️ 3D 프린팅": (["3D 프린터 #shorts", "3D 프린팅 #shorts", "출력물 #shorts"],
                   ["3d printing #shorts", "3d printed #shorts", "3d printer #shorts"]),
    "🧾 세금·연말정산": (["연말정산 #shorts", "세금 환급 #shorts", "절세 꿀팁 #shorts"],
                   ["tax tips #shorts", "tax refund #shorts", "tax explained #shorts"]),
    "🧴 뷰티·화장품 성분": (["화장품 성분 #shorts", "피부과 꿀팁 #shorts", "스킨케어 #shorts"],
                    ["skincare science #shorts", "skincare ingredients #shorts", "beauty science #shorts"]),
    "⚰️ 상속·유언·장례": (["상속 #shorts", "유언 #shorts", "장례 #shorts"],
                   ["estate planning #shorts", "inheritance #shorts", "funeral #shorts"]),
    "🛠️ 공구·전동공구": (["전동공구 #shorts", "공구 리뷰 #shorts", "드릴 #shorts"],
                    ["power tools #shorts", "tool review #shorts", "impact driver #shorts"]),
    "🌋 재난·자연재해 분석": (["지진 #shorts", "태풍 #shorts", "화산 #shorts"],
                      ["earthquake #shorts", "tsunami #shorts", "volcano #shorts"]),
    # 2026-12-11 아침 신규 5개
    "🚁 드론·FPV 항공촬영": (["드론 #shorts", "FPV 드론 #shorts", "항공촬영 #shorts"],
                     ["drone #shorts", "fpv drone #shorts", "drone footage #shorts"]),
    "🧰 고장 수리·복원": (["복원 #shorts", "수리 #shorts", "고장난 물건 #shorts"],
                   ["restoration #shorts", "repair #shorts", "satisfying restoration #shorts"]),
    "🎩 마술·카드 트릭": (["마술 #shorts", "카드 마술 #shorts", "마술 트릭 #shorts"],
                   ["magic trick #shorts", "card magic #shorts", "magic revealed #shorts"]),
    "🎭 스톱모션·클레이 애니": (["클레이 애니 #shorts", "스톱모션 #shorts", "점토 애니 #shorts"],
                      ["claymation #shorts", "stop motion #shorts", "clay animation #shorts"]),
    "♟️ 체스·보드게임": (["체스 #shorts", "체스 명장면 #shorts", "보드게임 #shorts"],
                  ["chess #shorts", "chess clip #shorts", "board game #shorts"]),
    "🚲 자전거·라이딩": (["자전거 #shorts", "라이딩 #shorts", "자전거길 #shorts"],
                  ["cycling #shorts", "bike ride #shorts", "bikepacking #shorts"]),
    "🚢 선박·해운": (["선박 #shorts", "컨테이너선 #shorts", "항해 #shorts"],
                 ["ship #shorts", "container ship #shorts", "cargo ship #shorts"]),
    "🛡️ 보험·연금 설계": (["보험 #shorts", "연금 #shorts", "노후준비 #shorts"],
                   ["insurance #shorts", "pension #shorts", "retirement plan #shorts"]),
    "⛳ 골프·스윙 분석": (["골프 스윙 #shorts", "골프 레슨 #shorts", "골프 #shorts"],
                  ["golf swing #shorts", "golf tips #shorts", "golf lesson #shorts"]),
    "🧵 가죽공예": (["가죽공예 #shorts", "가죽 제작 #shorts", "가죽공방 #shorts"],
               ["leathercraft #shorts", "leather working #shorts", "leather craft #shorts"]),
    # 2026-12-13 아침 신규 5개
    "🪵 벌목·장작": (["벌목 #shorts", "장작 #shorts", "나무 자르기 #shorts"],
                  ["tree felling #shorts", "firewood #shorts", "chainsaw #shorts"]),
    "🚿 배관·설비": (["배관 #shorts", "수도꼭지 수리 #shorts", "설비 #shorts"],
                  ["plumbing #shorts", "pipe repair #shorts", "plumber #shorts"]),
    "🕳️ 동굴·지하 탐험": (["동굴 #shorts", "폐광 #shorts", "지하 탐험 #shorts"],
                     ["cave #shorts", "abandoned mine #shorts", "caving #shorts"]),
    "🧪 화학·실험": (["화학 실험 #shorts", "과학 실험 #shorts", "실험실 #shorts"],
                  ["chemistry #shorts", "science experiment #shorts", "lab #shorts"]),
    "🥫 비상식량·생존준비": (["비상식량 #shorts", "생존 가방 #shorts", "비상용품 #shorts"],
                     ["emergency food #shorts", "prepper #shorts", "survival kit #shorts"]),
    "⌚ 시계 수리·무브먼트": (["시계 수리 #shorts", "시계 오버홀 #shorts", "무브먼트 #shorts"],
                        ["watch repair #shorts", "watch restoration #shorts", "watchmaking #shorts"]),
    "🧗 클라이밍·볼더링": (["클라이밍 #shorts", "볼더링 #shorts", "암벽 기술 #shorts"],
                     ["bouldering #shorts", "climbing #shorts", "climb technique #shorts"]),
    "🐜 곤충·개미 사육": (["개미 #shorts", "곤충 사육 #shorts", "사슴벌레 #shorts"],
                    ["ants #shorts", "insect #shorts", "beetle #shorts"]),
    "🎻 악기 제작·수리": (["기타 제작 #shorts", "바이올린 #shorts", "피아노 조율 #shorts"],
                    ["guitar build #shorts", "violin repair #shorts", "piano tuning #shorts"]),
    "🐍 파충류·양서류 사육": (["파충류 #shorts", "뱀 키우기 #shorts", "도마뱀 #shorts"],
                       ["reptile #shorts", "snake #shorts", "gecko #shorts"]),
    "🚦 블랙박스·교통사고 분석": (["블랙박스 #shorts", "교통사고 #shorts", "과실 #shorts"],
                          ["dashcam #shorts", "crash #shorts", "road rage #shorts"]),
    "⚡ 전기·배선 공사": (["배선 작업 #shorts", "전기공사 #shorts", "전선 연결 #shorts"],
                    ["electrician #shorts", "wiring #shorts", "electrical work #shorts"]),
    "🧱 타일·미장 시공": (["타일 시공 #shorts", "미장 #shorts", "시멘트 작업 #shorts"],
                    ["tile work #shorts", "plastering #shorts", "satisfying tiling #shorts"]),
    "🌿 조경·잔디 관리": (["조경 #shorts", "잔디 #shorts", "정원 #shorts"],
                    ["landscaping #shorts", "lawn care #shorts", "garden work #shorts"]),
    "🪙 화폐·동전·지폐 수집": (["희귀 동전 #shorts", "동전 수집 #shorts", "지폐 #shorts"],
                        ["rare coin #shorts", "coin collecting #shorts", "banknote #shorts"]),
    "🪖 밀리터리·무기 해설": (["전차 #shorts", "무기 #shorts", "군사력 비교 #shorts"],
                       ["tank #shorts", "missile #shorts", "military #shorts"]),
    "🖼️ 명화·미술사 해설": (["명화 #shorts", "미술사 #shorts", "그림 해설 #shorts"],
                     ["painting explained #shorts", "art history #shorts", "famous painting #shorts"]),
    "🎾 테니스·배드민턴": (["배드민턴 #shorts", "테니스 #shorts", "스매시 #shorts"],
                    ["badminton #shorts", "tennis technique #shorts", "smash #shorts"]),
    "🖥️ PC 조립·벤치마크": (["PC 조립 #shorts", "그래픽카드 #shorts", "벤치마크 #shorts"],
                     ["pc build #shorts", "gpu #shorts", "benchmark #shorts"]),
    "🐉 세계 신화·전설": (["그리스 신화 #shorts", "신화 이야기 #shorts", "전설 #shorts"],
                    ["greek mythology #shorts", "norse myth #shorts", "mythology #shorts"]),
    # 2026-12-17 아침 신규 5개
    "🔪 금속공예·단조": (["단조 #shorts", "칼 제작 #shorts", "대장장이 #shorts"],
                    ["knife making #shorts", "forging #shorts", "blacksmith #shorts"]),
    "🏺 도자기·도예": (["도자기 #shorts", "물레 #shorts", "도예 #shorts"],
                  ["pottery #shorts", "pottery wheel #shorts", "ceramic #shorts"]),
    "🎱 당구·3쿠션": (["당구 #shorts", "3쿠션 #shorts", "당구 기술 #shorts"],
                  ["billiards #shorts", "pool #shorts", "3 cushion #shorts"]),
    "🏂 스키·스노보드": (["스키 #shorts", "스노보드 #shorts", "카빙 #shorts"],
                    ["skiing #shorts", "snowboard #shorts", "carving #shorts"]),
    "📼 레트로 광고·옛날 CF": (["옛날 광고 #shorts", "레트로 광고 #shorts", "CF #shorts"],
                          ["retro commercial #shorts", "vintage ads #shorts", "old ads #shorts"]),
    "🏍️ 모터사이클·바이크": (["바이크 #shorts", "오토바이 라이딩 #shorts", "모터사이클 #shorts"],
                        ["motorcycle #shorts", "bike life #shorts", "motogp #shorts"]),
    "🕯️ 캔들·레진 공예": (["캔들 만들기 #shorts", "레진 공예 #shorts", "레진아트 #shorts"],
                     ["resin art #shorts", "candle making #shorts", "epoxy resin #shorts"]),
    "💅 네일아트": (["네일아트 #shorts", "젤네일 #shorts", "네일 디자인 #shorts"],
                ["nail art #shorts", "gel nails #shorts", "nail design #shorts"]),
    "⌨️ 키보드 커스텀": (["키보드 커스텀 #shorts", "키캡 #shorts", "기계식키보드 타건 #shorts"],
                    ["keyboard asmr #shorts", "custom keyboard #shorts", "keycaps #shorts"]),
    "🤿 스쿠버 다이빙·수중": (["스쿠버다이빙 #shorts", "프리다이빙 #shorts", "수중 촬영 #shorts"],
                        ["scuba diving #shorts", "freediving #shorts", "underwater #shorts"]),
    "🥊 복싱·격투 기술": (["복싱 기술 #shorts", "복싱 스텝 #shorts", "주짓수 기술 #shorts"],
                    ["boxing technique #shorts", "boxing training #shorts", "bjj technique #shorts"]),
    "📔 다꾸·저널링": (["다꾸 #shorts", "다이어리 꾸미기 #shorts", "저널링 #shorts"],
                ["journaling #shorts", "junk journal #shorts", "bullet journal #shorts"]),
    "🫧 유리공예·블로잉": (["유리 공예 #shorts", "글라스 아트 #shorts", "유리 부는 #shorts"],
                    ["glass blowing #shorts", "glass art #shorts", "glassmaking #shorts"]),
    "🧸 프라모델·건프라": (["건프라 #shorts", "프라모델 #shorts", "건담 조립 #shorts"],
                    ["gunpla #shorts", "gundam build #shorts", "model kit #shorts"]),
    "🏊 수영·영법": (["수영 강습 #shorts", "자유형 #shorts", "접영 #shorts"],
               ["swimming tips #shorts", "freestyle swimming #shorts", "swimming technique #shorts"]),
    "🎧 ASMR·수면 소리": (["ASMR #shorts", "수면 ASMR #shorts", "ASMR 소리 #shorts"],
                     ["asmr #shorts", "asmr sleep #shorts", "satisfying asmr #shorts"]),
    "🦷 치과·구강 관리": (["치과 #shorts", "잇몸 관리 #shorts", "치아 건강 #shorts"],
                    ["dental care #shorts", "teeth facts #shorts", "dentist animation #shorts"]),
    "🧊 큐브·스피드큐빙": (["큐브 맞추기 #shorts", "루빅스큐브 #shorts", "스피드큐빙 #shorts"],
                      ["rubiks cube #shorts", "speedcube #shorts", "cube solve #shorts"]),
    "🦜 앵무새·새 키우기": (["앵무새 #shorts", "반려새 #shorts", "앵무새 훈련 #shorts"],
                      ["parrot #shorts", "pet bird #shorts", "parrot care #shorts"]),
    "🃏 포커·홀덤 전략": (["포커 전략 #shorts", "홀덤 #shorts", "포커 핸드 #shorts"],
                    ["poker tips #shorts", "poker strategy #shorts", "texas holdem #shorts"]),
    "🖋️ 캘리그라피·만년필": (["만년필 캘리그라피 #shorts", "손글씨 #shorts", "딥펜 #shorts"],
                       ["calligraphy #shorts", "fountain pen #shorts", "handwriting #shorts"]),
    "🧶 터프팅·러그 제작": (["터프팅 #shorts", "러그 만들기 #shorts", "터프팅건 #shorts"],
                      ["tufting #shorts", "rug making #shorts", "custom rug #shorts"]),
    "🪨 원석·광물 채굴·연마": (["원석 채굴 #shorts", "지오드 #shorts", "크리스탈 연마 #shorts"],
                        ["geode #shorts", "crystal cracking #shorts", "gemstone #shorts"]),
    "📚 제본·북바인딩": (["북바인딩 #shorts", "수제 제본 #shorts", "책 복원 #shorts"],
                    ["bookbinding #shorts", "book restoration #shorts", "handmade book #shorts"]),
    "💮 실링왁스·스탬프 공예": (["실링왁스 #shorts", "스탬프 #shorts", "도장 각인 #shorts"],
                         ["wax seal #shorts", "wax stamp #shorts", "sealing wax #shorts"]),
    "🐠 수족관·아쿠아스케이프": (["아쿠아스케이프 #shorts", "수초어항 #shorts", "어항 세팅 #shorts"],
                          ["aquascape #shorts", "planted tank #shorts", "nano aquarium #shorts"]),
    "🔬 현미경·초근접 관찰": (["현미경 #shorts", "확대 관찰 #shorts", "매크로 #shorts"],
                         ["microscope #shorts", "under the microscope #shorts", "macro zoom #shorts"]),
    "🪆 테라리움·이끼 아트": (["테라리움 #shorts", "이끼 테라리움 #shorts", "비바리움 #shorts"],
                         ["terrarium #shorts", "moss terrarium #shorts", "ecosystem jar #shorts"]),
    "📜 종이접기·오리가미": (["종이접기 #shorts", "오리가미 #shorts", "종이공예 #shorts"],
                        ["origami #shorts", "paper folding #shorts", "origami timelapse #shorts"]),
    "🖨️ 판화·리노컷 공예": (["리노컷 #shorts", "판화 #shorts", "실크스크린 #shorts"],
                        ["linocut #shorts", "printmaking #shorts", "woodblock print #shorts"]),
    "🏎️ F1·모터스포츠 분석": (["F1 레이싱 #shorts", "포뮬러1 #shorts", "F1 해설 #shorts"],
                        ["F1 #shorts", "Formula 1 #shorts", "F1 explained #shorts"]),
    "👟 스니커즈·신발 복원": (["스니커즈 #shorts", "신발 복원 #shorts", "운동화 세척 #shorts"],
                         ["sneaker restoration #shorts", "shoe cleaning #shorts", "sneaker #shorts"]),
    "🧴 향수·프래그런스": (["향수 #shorts", "향수 추천 #shorts", "향수 리뷰 #shorts"],
                       ["perfume review #shorts", "fragrance #shorts", "cologne #shorts"]),
    "⚽ 축구 전술·분석": (["축구 전술 #shorts", "축구 분석 #shorts", "축구 전술 해설 #shorts"],
                       ["football tactics #shorts", "soccer tactics #shorts", "football analysis #shorts"]),
    "🪢 매듭공예·마크라메": (["마크라메 #shorts", "매듭 #shorts", "매듭법 #shorts"],
                         ["macrame #shorts", "knot tying #shorts", "macrame tutorial #shorts"]),
    "🪓 부쉬크래프트·쉘터": (["부쉬크래프트 #shorts", "생존 기술 #shorts", "야생 쉘터 #shorts"],
                        ["bushcraft #shorts", "survival skills #shorts", "shelter build #shorts"]),
    "🍄 버섯·균사 재배": (["버섯 키우기 #shorts", "버섯 재배 #shorts", "표고버섯 #shorts"],
                       ["mushroom farming #shorts", "growing mushrooms #shorts", "mushroom #shorts"]),
    "🪴 분재·펜징": (["분재 #shorts", "분재 손질 #shorts", "석부작 #shorts"],
                  ["bonsai #shorts", "bonsai tree #shorts", "bonsai pruning #shorts"]),
    "🏇 경마·승마": (["경마 #shorts", "승마 #shorts", "경마 분석 #shorts"],
                 ["horse racing #shorts", "equestrian #shorts", "horse riding #shorts"]),
    "🥾 등산·백패킹": (["등산 #shorts", "백패킹 #shorts", "등산 코스 #shorts"],
                  ["hiking #shorts", "backpacking #shorts", "hiking trail #shorts"]),
    "🎤 보컬·발성": (["보컬 레슨 #shorts", "발성 연습 #shorts", "노래 잘하는 법 #shorts"],
                 ["vocal technique #shorts", "singing lessons #shorts", "how to sing #shorts"]),
    "🐣 양계·병아리 부화": (["병아리 부화 #shorts", "병아리 #shorts", "닭 키우기 #shorts"],
                    ["chick hatching #shorts", "egg incubator #shorts", "backyard chickens #shorts"]),
    "🚐 캠핑카·밴 개조": (["캠핑카 개조 #shorts", "캠핑카 #shorts", "카라반 #shorts"],
                    ["van conversion #shorts", "camper van build #shorts", "campervan #shorts"]),
    "💆 마사지·지압": (["마사지 방법 #shorts", "지압 #shorts", "셀프 마사지 #shorts"],
                  ["massage techniques #shorts", "self massage #shorts", "massage #shorts"]),
    "🪑 가구 리폼·업사이클": (["가구 리폼 #shorts", "가구 업사이클 #shorts", "셀프 리폼 #shorts"],
                       ["furniture flip #shorts", "furniture makeover #shorts", "furniture upcycle #shorts"]),
    "🎮 인디게임 개발": (["인디게임 개발 #shorts", "게임 개발 일지 #shorts", "유니티 게임 #shorts"],
                    ["indie game devlog #shorts", "gamedev #shorts", "game dev #shorts"]),
    "🗣️ 어원·언어학": (["단어 어원 #shorts", "우리말 어원 #shorts", "어원 상식 #shorts"],
                   ["word origin #shorts", "etymology #shorts", "etymology facts #shorts"]),
    "📈 주식·투자 차트 분석": (["주식 차트 #shorts", "주식 초보 #shorts", "차트 패턴 #shorts"],
                       ["stock chart #shorts", "candlestick #shorts", "trading #shorts"]),
    "🐄 낙농·목장": (["젖소 #shorts", "낙농가 #shorts", "목장 #shorts"],
                 ["dairy farm #shorts", "cow milking #shorts", "cows #shorts"]),
    "🇯🇵 일본어 공부": (["일본어 회화 #shorts", "일본어 단어 #shorts", "일본어 독학 #shorts"],
                   ["learn japanese #shorts", "japanese phrases #shorts", "japanese lesson #shorts"]),
    "🌉 교량·댐·토목 구조": (["교량 건설 #shorts", "댐 건설 #shorts", "터널 굴착기 #shorts"],
                     ["bridge construction #shorts", "dam engineering #shorts", "tunnel boring machine #shorts"]),
    "⚙️ 기계·엔진 작동 원리": (["엔진 원리 #shorts", "기계 원리 #shorts", "엔진 구조 #shorts"],
                      ["how engine works #shorts", "engine animation #shorts", "gear mechanism #shorts"]),
    "🧠 뇌과학·인지과학": (["뇌과학 #shorts", "뇌 구조 #shorts", "뇌 이야기 #shorts"],
                    ["brain science #shorts", "neuroscience #shorts", "cognitive bias #shorts"]),
    "🔩 반도체·칩 공정": (["반도체 #shorts", "반도체 공정 #shorts", "칩 원리 #shorts"],
                    ["semiconductor #shorts", "how chips are made #shorts", "microchip #shorts"]),
    "🇨🇳 중국어 공부": (["중국어 회화 #shorts", "중국어 단어 #shorts", "중국어 기초 #shorts"],
                   ["learn chinese #shorts", "mandarin #shorts", "chinese phrases #shorts"]),
    "🧬 유전자·진화 과학": (["진화 상식 #shorts", "유전자 #shorts", "인류 진화 #shorts"],
                    ["evolution #shorts", "genetics #shorts", "DNA #shorts"]),
    "🚀 로켓·항공우주 공학": (["로켓 발사 #shorts", "우주선 #shorts", "로켓 엔진 #shorts"],
                     ["rocket #shorts", "rocket engine #shorts", "spacecraft #shorts"]),
    "🚗 초보 운전·주차": (["초보 운전 #shorts", "주차 팁 #shorts", "운전 꿀팁 #shorts"],
                   ["driving tips #shorts", "parking #shorts", "parallel parking #shorts"]),
    "⚔️ 전쟁사·전투 분석": (["전쟁사 #shorts", "전투 #shorts", "역사 전투 #shorts"],
                    ["battle history #shorts", "war history #shorts", "military history #shorts"]),
    "💊 영양제·보충제 성분": (["영양제 #shorts", "비타민 #shorts", "오메가3 #shorts"],
                      ["supplements #shorts", "creatine #shorts", "vitamins #shorts"]),
    "💡 발명·특허 이야기": (["발명품 #shorts", "발명 #shorts", "위대한 발명 #shorts"],
                    ["invention #shorts", "inventions #shorts", "history of inventions #shorts"]),
    "☢️ 원자력·핵 발전 원리": (["원자력 #shorts", "핵발전소 #shorts", "원자로 #shorts"],
                     ["nuclear power #shorts", "nuclear reactor #shorts", "nuclear plant #shorts"]),
    "🧯 소방·화재 안전": (["화재 대피 #shorts", "소방 안전 #shorts", "소화기 #shorts"],
                   ["fire safety #shorts", "fire evacuation #shorts", "how to survive fire #shorts"]),
    "🧼 수제 비누·배쓰밤": (["비누 만들기 #shorts", "배쓰밤 #shorts", "비누 #shorts"],
                     ["soap making #shorts", "bath bomb #shorts", "soap #shorts"]),
    "🇰🇷 한국어 공부": (["한국어 배우기 #shorts", "한국어 #shorts", "한국말 #shorts"],
                   ["learn korean #shorts", "korean phrases #shorts", "korean alphabet #shorts"]),
    "🏐 배구·전술 분석": (["배구 스파이크 #shorts", "배구 #shorts", "배구 리시브 #shorts"],
                   ["volleyball spike #shorts", "volleyball shorts", "volleyball serve #shorts"]),
    "🐋 해양·심해 생물": (["심해 생물 #shorts", "심해 #shorts", "대왕오징어 #shorts"],
                    ["deep sea creatures #shorts", "deep sea #shorts", "ocean creatures #shorts"]),
    "🧺 세탁·얼룩 제거": (["얼룩 제거 #shorts", "세탁 꿀팁 #shorts", "빨래 #shorts"],
                   ["stain removal #shorts", "laundry hacks #shorts", "stain #shorts"]),
    "🏓 탁구·기술 분석": (["탁구 기술 #shorts", "탁구 서브 #shorts", "탁구 #shorts"],
                   ["table tennis #shorts", "table tennis serve #shorts", "ping pong #shorts"]),
    "🥁 드럼·타악기 강좌": (["드럼 #shorts", "드럼 연주 #shorts", "드럼 커버 #shorts"],
                     ["drum cover #shorts", "drum tutorial #shorts", "drummer #shorts"]),
    "🎹 피아노 강좌·연주": (["피아노 #shorts", "피아노 연주 #shorts", "피아노 독학 #shorts"],
                     ["piano #shorts", "piano tutorial #shorts", "piano cover #shorts"]),
    "🏀 농구 기술·전술 분석": (["농구 드리블 #shorts", "농구 레슨 #shorts", "농구 #shorts"],
                      ["basketball drills #shorts", "basketball #shorts", "basketball shooting #shorts"]),
    "🚑 응급처치·심폐소생술": (["응급처치 #shorts", "심폐소생술 #shorts", "하임리히법 #shorts"],
                      ["first aid #shorts", "cpr #shorts", "choking #shorts"]),
    "⛸️ 피겨 스케이팅·기술": (["피겨 스케이팅 #shorts", "피겨 #shorts", "피겨 점프 #shorts"],
                      ["figure skating #shorts", "figure skating jumps #shorts", "figure skating edit #shorts"]),
    "⚾ 야구 기술·전술 분석": (["야구 레슨 #shorts", "야구 투구 #shorts", "야구 타격 #shorts"],
                      ["baseball tips #shorts", "baseball #shorts", "hitting mechanics #shorts"]),
    "🤸 맨몸운동·캘리스테닉스": (["맨몸운동 #shorts", "철봉 #shorts", "푸시업 #shorts"],
                        ["calisthenics #shorts", "pull up #shorts", "street workout #shorts"]),
    "🔪 주방·칼질": (["칼질 #shorts", "칼 갈기 #shorts", "주방 칼 #shorts"],
                 ["knife skills #shorts", "knife sharpening #shorts", "chef knife #shorts"]),
    "🤖 로봇·로보틱스": (["로봇 #shorts", "휴머노이드 로봇 #shorts", "로봇 기술 #shorts"],
                    ["humanoid robot #shorts", "robotics #shorts", "robot build #shorts"]),
    "💤 수면 과학": (["수면 과학 #shorts", "잠 잘 자는 법 #shorts", "수면 부족 #shorts"],
                 ["sleep science #shorts", "why we sleep #shorts", "sleep facts #shorts"]),
    "🛰️ 인공위성·위성사진": (["인공위성 #shorts", "정찰위성 #shorts", "위성 사진 #shorts"],
                      ["satellite imagery #shorts", "spy satellite #shorts", "satellite #shorts"]),
    "🎬 영상 편집·프리미어": (["영상 편집 #shorts", "캡컷 #shorts", "프리미어 프로 #shorts"],
                     ["video editing #shorts", "capcut tutorial #shorts", "premiere pro #shorts"]),
    "🎸 기타 강좌·연주": (["기타 연주 #shorts", "통기타 #shorts", "기타 강좌 #shorts"],
                     ["guitar tutorial #shorts", "guitar cover #shorts", "guitar lesson #shorts"]),
    "🏠 부동산·청약": (["청약 #shorts", "부동산 #shorts", "아파트 청약 #shorts"],
                  ["real estate #shorts", "home buying #shorts", "real estate tips #shorts"]),
    "💇 헤어·셀프 스타일": (["셀프 커트 #shorts", "헤어 스타일 #shorts", "셀프 염색 #shorts"],
                     ["hair tutorial #shorts", "haircut #shorts", "hairstyle #shorts"]),
    "🍞 베이킹·제과": (["베이킹 #shorts", "제과제빵 #shorts", "홈베이킹 #shorts"],
                 ["baking #shorts", "bread recipe #shorts", "cake recipe #shorts"]),
}

# 이전 이름과 호환(api_precollect.py가 SEED_QUERIES를 불러 쓴다) — (분야, 검색어) 목록
SEED_QUERIES = [(cat, q) for cat, (kr, en) in LONG_SEEDS.items() for q in kr + en]
SHORTS_SEEDS = [(cat, q) for cat, (kr, en) in SHORTS_SEEDS_BY_CAT.items() for q in kr + en]

# ---- sp 필터 값(2026-12-04 시험) ----
#  EgQIAxAB       이번 주 + 동영상 (관련도순)
#  CAMSBAgDEAE%3D 이번 주 + 동영상 + 조회수순 (시험: 20편 모두 7일 안, 윗줄이 조회수 큰 순)
#  EgQIAxgB       이번 주 + 4분 미만(쇼츠 선반). 쇼츠 + 조회수순(CAMSBAgDGAE%3D 등)은 결과가 0편이라 못 쓴다
SP_THIS_WEEK = "EgQIAxAB"
SP_WEEK_VIEWS = "CAMSBAgDEAE%3D"
SP_SHORTS = "EgQIAxgB"
MAX_AGE_DAYS = 30  # 후보 풀에 남길 최대 경과일(HANDOVER 5.1 #1)
POOL_CAP = 5000            # 풀 전체 상한(분야별로 고르게 나눔)
EXPAND_MAX = 20            # 적중 확장(낱말 검색) 최대 편수
RELATED_MAX = 20           # 관련 영상 따라가기 최대 편수(watch 페이지 1회씩)
TARGET_MIN_VIEWS = 100_000
DATA_DIR = os.path.join(REPO_ROOT, "data")
STATS_FILE = os.path.join(DATA_DIR, "crawl_query_stats.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

# 넓은 낱말(분야와 무관, 이번 주 + 조회수순). 시험(2026-12-04): 롱폼은 20편 모두 7일 안·대부분 10만 이상
BROAD_LONG = ["실화", "결국", "알고보니", "역대급", "난리났다", "이유", "사연", "몇 년",
              "what if", "i tried", "nobody", "you won't believe", "24 hours", "secret", "why", "this is how"]
# 쇼츠는 조회수순이 안 돼 관련도순이라 10만 이상이 드물다 — 그래도 새 영상은 잘 나오는 낱말만
BROAD_SHORTS = ["만약", "실화", "알고보니", "역대급", "충격",
                "what if", "i tried", "you won't believe", "24 hours", "nobody"]


def pub_age_days(text):
    """'3일 전', '2 weeks ago' 같은 글에서 경과일. 모르면 None"""
    m = re.search(r"(\d+)\s*(초|분|시간|일|주|개월|년|second|minute|hour|day|week|month|year)", text or "", re.I)
    if not m:
        return None
    unit = m.group(2).lower()
    mult = {"초": 0, "분": 0, "시간": 0, "일": 1, "주": 7, "개월": 30, "년": 365,
            "second": 0, "minute": 0, "hour": 0, "day": 1, "week": 7, "month": 30, "year": 365}[unit]
    return int(m.group(1)) * mult


def is_live_replay(text):
    t = (text or "").lower()
    return "스트리밍" in t or "streamed" in t


def parse_view_count(text):
    if not text:
        return 0
    t = text.replace(",", "").strip()
    m = re.search(r"([\d.]+)\s*(억|만|천|K|M|B)?", t, re.IGNORECASE)
    if not m:
        return 0
    num = float(m.group(1))
    unit = (m.group(2) or "").upper()
    mult = {"억": 100_000_000, "만": 10_000, "천": 1_000, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}.get(unit, 1)
    return int(num * mult)


# 예전 이름 → 화면 이름(이미 풀에 쌓인 항목도 불러올 때 바꾼다)
CAT_ALIASES = {"AI 수익화·부업": CAT_AI_MONEY, "AI 리얼일상": CAT_AI_REAL}


def track_of(title, query=""):
    """제목에 한글이 있으면 kr, 없으면 en (제목이 비면 검색어로)"""
    t = title or query or ""
    return "kr" if re.search(r"[가-힣]", t) else "en"


PUB_RE = re.compile(r"^\d+\s*(초|분|시간|일|주|개월|년)\s*전$|^\d+\s*(second|minute|hour|day|week|month|year)s?\s*ago$", re.I)


def _fetch_json(url, var="ytInitialData", tries=3):
    """실패(시간 초과·차단 응답)면 잠깐 쉬고 다시 — 동시에 많이 보내면 가끔 빈 응답이 온다"""
    for i in range(tries):
        try:
            data = _fetch_json_once(url, var)
            if data:
                return data
        except Exception:
            if i == tries - 1:
                raise
        time.sleep(1.5 * (i + 1))
    return None


def _fetch_json_once(url, var="ytInitialData"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7"})
    with urllib.request.urlopen(req, timeout=10) as res:
        html = res.read().decode("utf-8", "ignore")
    m = re.search(r"var " + var + r" = (\{.*?\});</script>", html)
    return json.loads(m.group(1)) if m else None


def _crawl_search_once(cat, query, sp, tag):
    """검색 결과 한 쪽 → 후보 목록. tag가 있으면 항목의 query 칸에 tag를 적는다(예 expand:<vid>)"""
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}&sp={sp}"
    items = []
    try:
        data = _fetch_json(url)
        if not data:
            return items
        sections = (
            data.get("contents", {})
            .get("twoColumnSearchResultsRenderer", {})
            .get("primaryContents", {})
            .get("sectionListRenderer", {})
            .get("contents", [])
        )
        for sec in sections:
            for item in sec.get("itemSectionRenderer", {}).get("contents", []):
                # 쇼츠 필터 결과는 shortsLockupViewModel 선반으로 온다
                shelf = item.get("gridShelfViewModel") or item.get("reelShelfRenderer")
                if shelf:
                    for sh in shelf.get("contents", []) or shelf.get("items", []):
                        sv = sh.get("shortsLockupViewModel")
                        if not sv:
                            continue
                        svid = (sv.get("onTap", {}).get("innertubeCommand", {})
                                .get("reelWatchEndpoint", {}).get("videoId")) or \
                               (sv.get("entityId", "") or "").replace("shorts-shelf-item-", "")
                        acc = sv.get("accessibilityText", "")
                        if not svid:
                            continue
                        vtext = ""
                        mview = re.search(r"조회수\s*([\d.,]+)\s*(억|만|천)?회", acc) or \
                                re.search(r"([\d.,]+)\s*([KMB])?\s*views?", acc, re.IGNORECASE)
                        if mview:
                            vtext = mview.group(0)
                        stitle = acc.split(", 조회수")[0].split(", ")[0].strip()
                        pub = ""
                        for cand in acc.split(", "):
                            cand = cand.replace(" - Shorts 동영상 재생", "").strip()
                            if PUB_RE.match(cand):
                                pub = cand
                                break
                        items.append({
                            "vid": svid, "cat": cat, "query": tag or query, "title": stitle,
                            "channel_name": "", "channel_id": "",
                            "view_text": vtext, "views_est": parse_view_count(vtext),
                            "published_text": pub, "length_text": "", "kind": "shorts",
                        })
                vr = item.get("videoRenderer")
                if not vr:
                    continue
                vid = vr.get("videoId")
                if not vid:
                    continue
                title = "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
                ch_runs = vr.get("ownerText", {}).get("runs", [])
                ch_name = ch_runs[0].get("text", "") if ch_runs else ""
                ch_id = (ch_runs[0].get("navigationEndpoint", {}).get("browseEndpoint", {}).get("browseId", "")
                         if ch_runs else "")
                view_text = vr.get("viewCountText", {}).get("simpleText", "") or "".join(
                    r.get("text", "") for r in vr.get("viewCountText", {}).get("runs", [])
                )
                items.append({
                    "vid": vid, "cat": cat, "query": tag or query, "title": title,
                    "channel_name": ch_name, "channel_id": ch_id,
                    "view_text": view_text, "views_est": parse_view_count(view_text),
                    "published_text": vr.get("publishedTimeText", {}).get("simpleText", ""),
                    "length_text": vr.get("lengthText", {}).get("simpleText", ""),
                })
    except Exception:
        pass
    return items


def crawl_search(cat, query, sp=SP_THIS_WEEK, tag=None):
    """한 번 비어 오면(가끔 결과 없는 쪽이 온다) 잠깐 쉬고 한 번 더 — 시험에서 빈 응답 약 9%가 이걸로 줄었다"""
    items = _crawl_search_once(cat, query, sp, tag)
    if not items:
        time.sleep(2)
        items = _crawl_search_once(cat, query, sp, tag)
    return items


def crawl_related(src):
    """watch 페이지 옆 목록(secondaryResults의 lockupViewModel)의 영상 → 후보. 깊이 1"""
    items = []
    try:
        data = _fetch_json(f"https://www.youtube.com/watch?v={src['vid']}")
        if not data:
            return items
        res = (data.get("contents", {}).get("twoColumnWatchNextResults", {})
               .get("secondaryResults", {}).get("secondaryResults", {}).get("results", []))
        for r in res:
            for x in r.get("itemSectionRenderer", {}).get("contents", []) if "itemSectionRenderer" in r else [r]:
                lv = x.get("lockupViewModel")
                if lv:
                    if lv.get("contentType") != "LOCKUP_CONTENT_TYPE_VIDEO":
                        continue
                    vid = lv.get("contentId")
                    md = lv.get("metadata", {}).get("lockupMetadataViewModel", {})
                    title = md.get("title", {}).get("content", "")
                    rows = md.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", [])
                    ch_name = view_text = pub = ""
                    if rows:
                        p0 = rows[0].get("metadataParts", [])
                        ch_name = p0[0].get("text", {}).get("content", "") if p0 else ""
                    if len(rows) > 1:
                        for part in rows[1].get("metadataParts", []):
                            t = part.get("text", {}).get("content", "")
                            if PUB_RE.match(t) or "스트리밍" in t or "ago" in t:
                                pub = t
                            elif t:
                                view_text = part.get("accessibilityLabel") or t
                    ch_id = ""
                    mch = re.search(r'"browseId":\s*"(UC[\w-]{22})"', json.dumps(md))
                    if mch:
                        ch_id = mch.group(1)
                    ln = ""
                    mln = re.search(r'"text":\s*"(\d+:\d{2}(?::\d{2})?)"', json.dumps(lv.get("contentImage", {})))
                    if mln:
                        ln = mln.group(1)
                else:
                    vr = x.get("compactVideoRenderer")
                    if not vr:
                        continue
                    vid = vr.get("videoId")
                    title = vr.get("title", {}).get("simpleText", "")
                    ch_name = "".join(t.get("text", "") for t in vr.get("longBylineText", {}).get("runs", []))
                    view_text = vr.get("viewCountText", {}).get("simpleText", "")
                    pub = vr.get("publishedTimeText", {}).get("simpleText", "")
                    ln = vr.get("lengthText", {}).get("simpleText", "")
                    ch_id = ""
                if not vid or vid == src["vid"]:
                    continue
                items.append({
                    "vid": vid, "cat": src.get("cat", ""), "query": f"related:{src['vid']}", "title": title,
                    "channel_name": ch_name, "channel_id": ch_id,
                    "view_text": view_text, "views_est": parse_view_count(re.sub(r"조회수|회|views?", "", view_text)),
                    "published_text": pub, "length_text": ln, "cat_source": "related",
                })
    except Exception:
        pass
    return items


# ---- 분야 맞추기(넓은 낱말·관련 영상용 간단 규칙) ----
def _tokens(s):
    return {w for w in re.findall(r"[가-힣]{2,}|[a-z0-9]{3,}", (s or "").lower())}


_TOKEN_DF = {}
_CAT_TOKENS = {}


def _build_cat_index():
    if _CAT_TOKENS:
        return
    for cat, (kr, en) in LONG_SEEDS.items():
        _CAT_TOKENS[cat] = _tokens(" ".join(kr + en + SHORTS_SEEDS_BY_CAT.get(cat, ([], []))[0]
                                           + SHORTS_SEEDS_BY_CAT.get(cat, ([], []))[1]).replace("#shorts", ""))
    for toks in _CAT_TOKENS.values():
        for t in toks:
            _TOKEN_DF[t] = _TOKEN_DF.get(t, 0) + 1


def guess_cat(title):
    """제목의 낱말이 분야 시드 낱말과 겹치는 정도(드문 낱말일수록 크게)로 분야를 고른다. 못 고르면 '기타'"""
    _build_cat_index()
    tt = _tokens(title)
    best, best_s = "기타", 0.0
    for cat, toks in _CAT_TOKENS.items():
        s = sum(1.0 / _TOKEN_DF[t] for t in tt & toks)
        if s > best_s:
            best, best_s = cat, s
    return best if best_s >= 0.5 else "기타"


def key_words(title, n=3):
    t = re.sub(r"#\S+|\[[^\]]*\]|\([^)]*\)|[|·•:!?,.\"'“”‘’~…/ㅣ\-–—]", " ", title or "")
    stop = {"the", "a", "an", "of", "to", "and", "in", "is", "how", "why", "this", "that", "for", "with", "you", "my"}
    toks = [w for w in t.split() if len(w) >= 2 and not w.isdigit() and w.lower() not in stop]
    return " ".join(toks[:n])


def is_target_shape(it):
    """채널 정보 없이 보이는 것만: 7일 안 · 조회수 10만 이상"""
    age = pub_age_days(it.get("published_text", ""))
    return age is not None and age <= 7 and (it.get("views_est") or 0) >= TARGET_MIN_VIEWS


def latest_card_vids():
    """data/{날짜}.json 가장 최근 판의 카드 vid(탭에 올라간 영상)"""
    files = sorted(f for f in os.listdir(DATA_DIR) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", f))
    if not files:
        return set()
    try:
        with open(os.path.join(DATA_DIR, files[-1]), encoding="utf-8") as f:
            return {c.get("vid") for c in json.load(f).get("cards", []) if c.get("vid")}
    except Exception:
        return set()


def cap_pool(items, total=POOL_CAP):
    """분야별로 고르게 자른다. 분야 안에서는 최근 수집 → 올린 지 얼마 안 된 것 → 조회수 순으로 남긴다"""
    by_cat = {}
    for it in items:
        by_cat.setdefault(it.get("cat", ""), []).append(it)
    for lst in by_cat.values():
        lst.sort(key=lambda x: x.get("views_est", 0), reverse=True)
        lst.sort(key=lambda x: (pub_age_days(x.get("published_text", "")) if pub_age_days(x.get("published_text", "")) is not None else 9999))
        lst.sort(key=lambda x: x.get("crawled_at", ""), reverse=True)
    cats = sorted(by_cat, key=lambda c: len(by_cat[c]))
    left, kept = total, []
    for i, c in enumerate(cats):
        quota = left // (len(cats) - i)
        take = by_cat[c][:quota]
        kept += take
        left -= len(take)
    return kept


def run():
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    all_items = {}

    if os.path.exists(POOL_FILE):
        try:
            with open(POOL_FILE, encoding="utf-8") as f:
                old = json.load(f)
            for it in old.get("items", []):
                if it.get("vid"):
                    it["cat"] = CAT_ALIASES.get(it.get("cat"), it.get("cat"))
                    all_items[it["vid"]] = it
        except Exception:
            pass
    before_vids = set(all_items)
    prev_expanded, prev_related = set(), set()
    try:
        with open(STATS_FILE, encoding="utf-8") as f:
            for q in json.load(f).get("queries", []):
                tg = q.get("tag", "")
                if tg.startswith("expand:"):
                    prev_expanded.add(tg[7:])
                elif tg.startswith("related:"):
                    prev_related.add(tg[8:])
    except Exception:
        pass

    qstats = []
    routes = {}   # 길 -> 집계

    def merge(it, route):
        """같은 영상이 또 나오면 처음 찾은 분야·검색어를 지킨다(제목·조회수·올린 때는 새 값)"""
        vid = it["vid"]
        it["crawled_at"] = now_iso
        old_it = all_items.get(vid)
        if old_it:
            it["cat"] = old_it.get("cat") or it["cat"]
            it["query"] = old_it.get("query") or it["query"]
            if old_it.get("cat_source"):
                it["cat_source"] = old_it["cat_source"]
            else:
                it.pop("cat_source", None)
            for k in ("channel_name", "channel_id", "length_text", "published_text", "kind"):
                if not it.get(k) and old_it.get(k):
                    it[k] = old_it[k]
        it["track"] = track_of(it.get("title"), it.get("query"))
        all_items[vid] = it
        r = routes[route]
        r["items"] += 1
        if vid not in before_vids and vid not in r["_seen_new"]:
            if not any(vid in routes[x]["_seen_new"] for x in routes):
                r["new"] += 1
            r["_seen_new"].add(vid)
        if is_target_shape(it):
            r["target"] += 1
            if vid not in before_vids and vid in r["_seen_new"]:
                r["target_new"] += 1

    def phase(route, jobs, label_sp=None):
        """jobs = [(func, args, meta)] 를 병렬로 돌려 결과를 차례대로 합친다(결정적 순서)"""
        routes[route] = {"requests": len(jobs), "items": 0, "new": 0, "target": 0, "target_new": 0, "seconds": 0.0, "_seen_new": set()}
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=10) as pool:
            futs = [pool.submit(fn, *args) for fn, args, _ in jobs]
            results = [f.result() for f in futs]
        for (fn, args, meta), its in zip(jobs, results):
            qstats.append({"route": route, "query": meta["query"], "cat": meta["cat"], "sp": meta["sp"],
                           "tag": meta.get("tag", ""), "count": len(its)})
            for it in its:
                merge(it, route)
        routes[route]["seconds"] = round(time.time() - t0, 1)

    def mj(cat, q, sp, tag=None):
        return (crawl_search, (cat, q, sp, tag), {"query": q, "cat": cat, "sp": sp, "tag": tag or ""})

    # 1) 분야 시드 — 이번 주 관련도순(롱폼) + 이번 주 쇼츠
    jobs = [mj(c, q, SP_THIS_WEEK) for c, q in SEED_QUERIES]
    if os.environ.get("CRAWL_SHORTS", "1") != "0":
        jobs += [mj(c, q, SP_SHORTS) for c, q in SHORTS_SEEDS]
    phase("seed", jobs)
    # 2) 분야 시드 — 이번 주 + 조회수순(롱폼). 쇼츠는 조회수순이 막혀 있다
    phase("views", [mj(c, q, SP_WEEK_VIEWS) for c, q in SEED_QUERIES])

    # 3) 넓은 낱말 + 이번 주 + 조회수순(분야 없음 → 제목으로 분야를 맞춘다)
    bj = []
    for w in BROAD_LONG:
        bj.append((crawl_search, ("기타", w, SP_WEEK_VIEWS, f"broad:{w}"), {"query": w, "cat": "기타", "sp": SP_WEEK_VIEWS, "tag": f"broad:{w}"}))
    if os.environ.get("CRAWL_SHORTS", "1") != "0":
        for w in BROAD_SHORTS:
            bj.append((crawl_search, ("기타", w + " #shorts", SP_SHORTS, f"broad:{w}"), {"query": w + " #shorts", "cat": "기타", "sp": SP_SHORTS, "tag": f"broad:{w}"}))
    # 넓은 낱말 항목은 제목으로 분야를 붙인다(이미 풀에 있으면 처음 분야 유지)
    routes["broad"] = {"requests": len(bj), "items": 0, "new": 0, "target": 0, "target_new": 0, "seconds": 0.0, "_seen_new": set()}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=10) as pool:
        res = [f.result() for f in [pool.submit(fn, *a) for fn, a, _ in bj]]
    for (fn, a, meta), its in zip(bj, res):
        qstats.append({"route": "broad", "query": meta["query"], "cat": "(제목으로 맞춤)", "sp": meta["sp"], "tag": meta["tag"], "count": len(its)})
        for it in its:
            it["cat"] = guess_cat(it["title"])
            it["cat_source"] = "broad"
            merge(it, "broad")
    routes["broad"]["seconds"] = round(time.time() - t0, 1)

    # 4) 적중 확장 — 목표 모양으로 보이는 후보의 제목 낱말 2~3개로 다시 검색
    card_vids = latest_card_vids()
    def hit_pool(skip):
        cands = [it for it in all_items.values()
                 if (is_target_shape(it) or it["vid"] in card_vids) and it["vid"] not in skip
                 and not str(it.get("query", "")).startswith("related:")]
        cands.sort(key=lambda x: (x["vid"] in card_vids, x.get("views_est", 0)), reverse=True)
        return cands
    ej = []
    seen_kw = set()
    for it in hit_pool(prev_expanded):
        kw = key_words(it.get("title", ""))
        if len(kw) < 3 or kw in seen_kw:
            continue
        seen_kw.add(kw)
        sp = SP_SHORTS if it.get("kind") == "shorts" else SP_WEEK_VIEWS
        ej.append(mj(it.get("cat", ""), kw, sp, f"expand:{it['vid']}"))
        if len(ej) >= EXPAND_MAX:
            break
    phase("expand", ej)

    # 5) 관련 영상 따라가기 — 깊이 1(옆 목록). 풀 안 후보 + 최신 탭 카드
    rj = []
    for it in hit_pool(prev_related):
        rj.append((crawl_related, (it,), {"query": f"watch:{it['vid']}", "cat": it.get("cat", ""), "sp": "watch", "tag": f"related:{it['vid']}"}))
        if len(rj) >= RELATED_MAX:
            break
    phase("related", rj)

    # 30일 넘은 후보·라이브 다시보기는 풀에서 뺀다. 올린 때를 모르는 것은 남겨 API가 판정
    dropped = 0
    for vid in list(all_items):
        pub = all_items[vid].get("published_text", "")
        age = pub_age_days(pub)
        if is_live_replay(pub) or (age is not None and age > MAX_AGE_DAYS):
            del all_items[vid]
            dropped += 1
    for it in all_items.values():
        it.setdefault("track", track_of(it.get("title"), it.get("query")))
    print(f"Dropped {dropped} stale/live-replay candidates")

    capped = cap_pool(list(all_items.values()))
    sorted_items = sorted(capped, key=lambda x: (x.get("crawled_at", ""), x.get("views_est", 0)), reverse=True)
    new_count = sum(1 for it in sorted_items if it["vid"] not in before_vids)

    os.makedirs(os.path.dirname(POOL_FILE), exist_ok=True)
    with open(POOL_FILE, "w", encoding="utf-8") as f:
        json.dump({"updated_at": now_iso, "total": len(sorted_items), "new_this_run": new_count, "items": sorted_items},
                  f, ensure_ascii=False, indent=2)

    # 길별 요약 + 검색어별 건수 저장
    route_out = {}
    print("route      req  items   new  target  tgt_new  sec")
    for name, r in routes.items():
        route_out[name] = {k: v for k, v in r.items() if not k.startswith("_")}
        print(f"{name:9} {r['requests']:4} {r['items']:6} {r['new']:5} {r['target']:7} {r['target_new']:8} {r['seconds']:5}")
    zero = [q for q in qstats if q["count"] == 0]
    print(f"queries {len(qstats)}, zero-result {len(zero)}")
    for z in zero[:15]:
        print("  0 results:", z["route"], z["cat"], z["query"])
    try:
        with open(STATS_FILE, "w", encoding="utf-8") as f:
            json.dump({"at": now_iso, "routes": route_out,
                       "queries": [{"query": q["query"], "cat": q["cat"], "sp": q["sp"], "count": q["count"], "at": now_iso,
                                    "route": q["route"], **({"tag": q["tag"]} if q.get("tag") else {})} for q in qstats]},
                      f, ensure_ascii=False, separators=(",", ":"))
    except Exception as e:
        print("stats save error:", e)

    sb_url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    sb_key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if sb_url and sb_key and sorted_items:
        rows = [
            {
                "vid": it["vid"],
                "cat": it.get("cat", ""),
                "query": it.get("query", ""),
                "title": it.get("title", ""),
                "channel_name": it.get("channel_name", ""),
                "channel_id": it.get("channel_id", ""),
                "views_est": int(it.get("views_est") or 0),
                "published_text": it.get("published_text", ""),
                "length_text": it.get("length_text", ""),
                "crawled_at": it.get("crawled_at", now_iso),
            }
            for it in sorted_items[:2000]
            if it.get("vid")
        ]
        for i in range(0, len(rows), 200):
            chunk = rows[i : i + 200]
            req = urllib.request.Request(
                f"{sb_url}/rest/v1/crawled_pool?on_conflict=vid",
                data=json.dumps(chunk, ensure_ascii=False).encode("utf-8"),
                method="POST",
                headers={
                    "apikey": sb_key,
                    "Authorization": f"Bearer {sb_key}",
                    "Content-Type": "application/json",
                    "Prefer": "resolution=merge-duplicates,return=minimal",
                },
            )
            try:
                urllib.request.urlopen(req, timeout=15).read()
            except Exception as e:
                print("Supabase pool push error:", e)

    print(f"Pool crawl complete: {len(sorted_items)} total (+{new_count} new) at {now_iso} (Quota used: 0)")
    beat("crawl_pool", detail={"total": len(sorted_items), "new": new_count,
                               "db_written": bool(sb_url and sb_key and sorted_items)})


if __name__ == "__main__":
    run()
