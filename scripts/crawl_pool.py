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

# Domestic & Global seed queries across all 22 faceless categories (50:50 KR:EN = 66:66 = 132 seeds)
SEED_QUERIES = [
    # 1. 해외 반응·국뽕 (KR 3 / EN 3)
    ("해외 반응·국뽕", "해외반응 한국"),
    ("해외 반응·국뽕", "일본반응 한국"),
    ("해외 반응·국뽕", "외국인 반응 한국"),
    ("해외 반응·국뽕", "foreigner reaction Korea"),
    ("해외 반응·국뽕", "why Korea is"),
    ("해외 반응·국뽕", "Korean culture reaction"),
    # 2. 사연 (KR 3 / EN 3)
    ("사연", "사이다 사연 오디오북"),
    ("사연", "인생사연 감동사연"),
    ("사연", "시댁 이혼 사연"),
    ("사연", "reddit revenge story"),
    ("사연", "entitled boss story"),
    ("사연", "heartwarming family story"),
    # 3. 경제 (KR 3 / EN 3)
    ("경제", "경제 위기 전망"),
    ("경제", "일본 1인 사업 부자"),
    ("경제", "부동산 금리 폭락"),
    ("경제", "why economy collapsing"),
    ("경제", "hidden billionaire business"),
    ("경제", "financial crisis explained"),
    # 4. 테크·AI·IT (KR 3 / EN 3)
    ("테크·AI·IT", "AI 충격 최신"),
    ("테크·AI·IT", "AI 자동화 혁명"),
    ("테크·AI·IT", "중국 신기술 IT"),
    ("테크·AI·IT", "AI simulation experiment"),
    ("테크·AI·IT", "new AI technology breakthrough"),
    ("테크·AI·IT", "future tech documentary"),
    # 4-b. 백투더AI 결 What-If·3D시뮬 시드 보강 (2026-12-04)
    ("테크·AI·IT", "AI가 석기시대 떨어지면"),
    ("테크·AI·IT", "AI 문명 시뮬레이션"),
    ("테크·AI·IT", "3Dシミュレーション 村 100年後"),
    ("테크·AI·IT", "シミュレーション もしも 3D アニメ 文明"),
    ("테크·AI·IT", "if AI dropped in stone age 3d"),
    # 5. 과학·우주 (KR 3 / EN 3)
    ("과학·우주", "우주 미스터리 과학"),
    ("과학·우주", "보이저 블랙홀 우주"),
    ("과학·우주", "지구 멸망 과학 다큐"),
    ("과학·우주", "space mystery documentary"),
    ("과학·우주", "what alien life look like"),
    ("과학·우주", "deep ocean science mystery"),
    # 5-b. 과학·우주 시드 보강 (2026-12-04 — 신규 카테고리 후보였으나 기존 분야와 겹쳐 시드만 추가)
    ("과학·우주", "신기한 과학 실험"),
    ("과학·우주", "인체 비밀 애니메이션"),
    ("과학·우주", "science simulation animation"),
    ("과학·우주", "만약 인류가 3D 애니메이션"),
    ("과학·우주", "humanity simulation 3d animation"),
    ("과학·우주", "population simulation 3d animation island animals"),
    # 6. 역사 (KR 3 / EN 3)
    ("역사", "한국사 숨겨진 이야기"),
    ("역사", "조선시대 미스터리 역사"),
    ("역사", "세계사 충격 사건"),
    ("역사", "forgotten history documentary"),
    ("역사", "ancient mystery uncovered"),
    ("역사", "untold WW2 story"),
    # 7. 미스테리 (KR 3 / EN 3)
    ("미스테리", "미제사건 미스테리"),
    ("미스테리", "기묘한 이야기 실화"),
    ("미스테리", "미스터리 수면용 몰아보기"),
    ("미스테리", "unsolved disappearance mystery"),
    ("미스테리", "creepy true mystery documentary"),
    ("미스테리", "declassified CIA mystery"),
    # 8. 범죄·법 (KR 3 / EN 3)
    ("범죄·법", "실제 사건 범죄 다큐"),
    ("범죄·법", "사이코패스 범죄 실화"),
    ("범죄·법", "법원 판결 충격 실화"),
    ("범죄·법", "true crime bodycam"),
    ("범죄·법", "interrogation crime documentary"),
    ("범죄·법", "cold case solved"),
    # 9. 건강·의학 (KR 3 / EN 3)
    ("건강·의학", "건강 의학 의사 경고"),
    ("건강·의학", "혈관 신장 건강 신호"),
    ("건강·의학", "60세 이후 건강 습관"),
    ("건강·의학", "doctor warns health signs"),
    ("건강·의학", "what happens to your body"),
    ("건강·의학", "hidden symptoms kidney heart"),
    # 10. 다이어트·운동 (KR 3 / EN 3)
    ("다이어트·운동", "다이어트 살빠지는 습관"),
    ("다이어트·운동", "근육 손실 없이 감량"),
    ("다이어트·운동", "뱃살 빼는 운동 원리"),
    ("다이어트·운동", "lose weight without losing muscle"),
    ("다이어트·운동", "fat loss science animation"),
    ("다이어트·운동", "workout mistake explained"),
    # 11. 자기계발·동기부여 (KR 3 / EN 3)
    ("자기계발·동기부여", "인간관계 심리 대화습관"),
    ("자기계발·동기부여", "부자 되는 습관 마인드"),
    ("자기계발·동기부여", "자존감 심리학 조언"),
    ("자기계발·동기부여", "psychology of quiet people"),
    ("자기계발·동기부여", "dark psychology habits"),
    ("자기계발·동기부여", "stoic philosophy life lessons"),
    # 12. K-컬처·연예·스포츠 (KR 3 / EN 3)
    ("K-컬처·연예·스포츠", "연예인 근황 사건"),
    ("K-컬처·연예·스포츠", "한국시리즈 프로야구 분석"),
    ("K-컬처·연예·스포츠", "아이돌 무대 비하인드"),
    ("K-컬처·연예·스포츠", "K-pop reaction foreigner"),
    ("K-컬처·연예·스포츠", "Korean drama ending explained"),
    ("K-컬처·연예·스포츠", "football tactical breakdown"),
    # 13. 여행 (KR 3 / EN 3)
    ("여행", "국내 온천 노천탕 여행"),
    ("여행", "가성비 해외여행 추천"),
    ("여행", "겨울 여행지 베스트"),
    ("여행", "first time in Korea travel"),
    ("여행", "hidden places in Japan"),
    ("여행", "solo travel unexplored country"),
    # 14. 기업·브랜드 (KR 3 / EN 3)
    ("기업·브랜드", "기업 망한 이유 브랜드"),
    ("기업·브랜드", "삼성 애플 전략 비교"),
    ("기업·브랜드", "재벌 기업 비하인드"),
    ("기업·브랜드", "how company went bankrupt"),
    ("기업·브랜드", "business rise and fall"),
    ("기업·브랜드", "billion dollar brand story"),
    # 15. 교육·공부법 (KR 3 / EN 3)
    ("교육·공부법", "내신 공부법 노트필기"),
    ("교육·공부법", "영어 공부법 독학"),
    ("교육·공부법", "수능 상위권 비법"),
    ("교육·공부법", "how to study effectively science"),
    ("교육·공부법", "memory technique learn faster"),
    ("교육·공부법", "math trick visual explained"),
    # 16. 직장·커리어 (KR 3 / EN 3)
    ("직장·커리어", "직장인 퇴사 사이다"),
    ("직장·커리어", "면접 합격 연봉 협상"),
    ("직장·커리어", "부업 1인 수익화"),
    ("직장·커리어", "POV your boss firing"),
    ("직장·커리어", "corporate layoff story"),
    ("직장·커리어", "salary negotiation script"),
    # 17. 중드(중국드라마쇼츠) (KR 3 / EN 3)
    ("중드(중국드라마쇼츠)", "중국드라마 쇼츠 요약"),
    ("중드(중국드라마쇼츠)", "회장님 정체 반전 드라마"),
    ("중드(중국드라마쇼츠)", "시골 청년 명의 드라마"),
    ("중드(중국드라마쇼츠)", "Chinese drama recap billionaire"),
    ("중드(중국드라마쇼츠)", "CEO secret identity drama"),
    ("중드(중국드라마쇼츠)", "short drama revenge recap"),
    # 18. 운세 (KR 3 / EN 3)
    ("운세", "사주 관상 대박 운세"),
    ("운세", "띠별 운세 2026년"),
    ("운세", "타로 소름돋는 운세"),
    ("운세", "zodiac sign tarot reading"),
    ("운세", "astrology December prediction"),
    ("운세", "angel number destiny meaning"),
    # 19. 생활·살림 (KR 3 / EN 3)
    ("생활·살림", "생활 꿀팁 살림 노하우"),
    ("생활·살림", "겨울 난방비 절약 꿀팁"),
    ("생활·살림", "청소 정리 초간단 방법"),
    ("생활·살림", "clever home hacks cleaning"),
    ("생활·살림", "save electricity winter tips"),
    ("생활·살림", "minimalist organization hacks"),
    # 20. 동물 (KR 3 / EN 3)
    ("동물", "야생 동물 놀라운 순간"),
    ("동물", "강아지 고양이 감동 실화"),
    ("동물", "멸종위기 동물 다큐"),
    ("동물", "wild animal rescue story"),
    ("동물", "rare nature wildlife documentary"),
    ("동물", "smartest animal behavior"),
    ("동물", "야생동물 다큐 이야기"),
    # 21. AI 영상·애니·영화해설 (KR 3 / EN 3)
    ("영화·드라마 해설", "영화 결말포함 요약"),
    ("영화·드라마 해설", "애니메이션 1시간 몰아보기"),
    ("영화·드라마 해설", "AI 드라마 단편 영화"),
    ("영화·드라마 해설", "movie recap sci-fi explained"),
    ("영화·드라마 해설", "anime lore story explained"),
    ("영화·드라마 해설", "AI short film cinematic"),
    # 22. 괴담·공포·실화 (KR 3 / EN 3) — 귀신·무서운 이야기·전설·야담·도시전설·기이한 실화
    ("괴담·공포·실화", "무서운 이야기 실화"),
    ("괴담·공포·실화", "귀신 실화 괴담"),
    ("괴담·공포·실화", "전설 야담 도시전설"),
    ("괴담·공포·실화", "scary true stories"),
    ("괴담·공포·실화", "creepy ghost stories"),
    ("괴담·공포·실화", "urban legends true stories"),
    # 23. AI 리얼일상 (KR 3 / EN 3) — AI가 만든 가상 인물이 실제 사람처럼 쇼핑·요리·산책·인터뷰·일상 브이로그·상황극을 하는 영상
    ("AI 리얼일상", "AI 브이로그 일상"),
    ("AI 리얼일상", "AI 사람 쇼핑 영상"),
    ("AI 리얼일상", "AI 생성 리얼 영상"),
    ("AI 리얼일상", "veo 3 ai vlog"),
    ("AI 리얼일상", "ai generated human shopping"),
    ("AI 리얼일상", "sora ai realistic daily life"),
    # 24. AI 수익화·부업 (KR 3 / EN 3) — AI 에이전트·클로드코드·AI 자동화·AI 도구로 실제 돈 버는 방법과 수익화 사례
    ("AI 수익화·부업", "AI 부업 돈버는법"),
    ("AI 수익화·부업", "AI 자동화 수익화"),
    ("AI 수익화·부업", "클로드 AI 활용 돈벌기"),
    ("AI 수익화·부업", "make money with ai agents"),
    ("AI 수익화·부업", "ai automation side hustle"),
    ("AI 수익화·부업", "ai tools make money"),
    # 25. 음식·레시피 (KR 3 / EN 3) — 요리 과정·편의점 꿀조합·길거리 음식 제작·음식 과학 (얼굴 없는 조리 과정·자막·나레이션 중심)
    ("음식·레시피", "간단 요리 레시피"),
    ("음식·레시피", "편의점 꿀조합 추천"),
    ("음식·레시피", "길거리 음식 제작"),
    ("음식·레시피", "easy cooking recipe shorts"),
    ("음식·레시피", "street food compilation"),
    ("음식·레시피", "food science facts"),
    # 26. 자동차·모빌리티 (KR 3 / EN 3) — 신차 비교·전기차 이슈·폐차 복원·자동차 역사
    ("자동차·모빌리티", "자동차 신차 비교"),
    ("자동차·모빌리티", "전기차 배터리 이슈"),
    ("자동차·모빌리티", "폐차 복원 과정"),
    ("자동차·모빌리티", "car restoration timelapse"),
    ("자동차·모빌리티", "electric vehicle comparison"),
    ("자동차·모빌리티", "weird cars history"),
    # 27. 인테리어·집꾸미기 (KR 3 / EN 3) — 자취방·원룸·리폼·수납·다이소 집꾸미기 (살림·청소·절약은 기존 `생활·살림` 담당)
    ("인테리어·집꾸미기", "자취방 인테리어 꿀팁"),
    ("인테리어·집꾸미기", "다이소 추천템 정리"),
    ("인테리어·집꾸미기", "원룸 리폼 전후"),
    ("인테리어·집꾸미기", "small apartment makeover"),
    ("인테리어·집꾸미기", "tiny apartment tour makeover"),
    ("인테리어·집꾸미기", "home organization tips"),
    # 28. 반려동물 (KR 3 / EN 3) — 강아지·고양이 행동 심리·훈련·집사 노하우 (야생·자연 다큐는 기존 `동물` 담당)
    ("반려동물", "강아지 행동 심리"),
    ("반려동물", "고양이 집사 꿀팁"),
    ("반려동물", "반려견 훈련 방법"),
    ("반려동물", "dog behavior explained"),
    ("반려동물", "cat psychology facts"),
    ("반려동물", "puppy training tips"),
    # 29. 게임·e스포츠 (KR 3 / EN 3) — 게임 스토리·설정 해설·e스포츠 경기 분석·신작 정보 (얼굴 없는 해설·자료 화면 중심)
    ("게임·e스포츠", "게임 스토리 해설"),
    ("게임·e스포츠", "e스포츠 경기 분석"),
    ("게임·e스포츠", "게임 신작 정보"),
    ("게임·e스포츠", "game lore explained"),
    ("게임·e스포츠", "esports analysis breakdown"),
    ("게임·e스포츠", "gaming iceberg explained"),
    # 30. 원예·식물 (KR 3 / EN 3) — 2026-12-04 신규. 식물 키우기·텃밭·가드닝 (손·화분·타임랩스만)
    ("원예·식물", "식물 키우기 초보"),
    ("원예·식물", "베란다 텃밭"),
    ("원예·식물", "다육이 관리법"),
    ("원예·식물", "plant care for beginners"),
    ("원예·식물", "houseplant tour"),
    ("원예·식물", "balcony vegetable garden"),
    # 31. 낚시 (KR 3 / EN 3) — 2026-12-04 신규. 낚시 조과·채비·장비 (캠/수중 카메라·손만)
    ("낚시", "바다 낚시 조과"),
    ("낚시", "민물 낚시 채비"),
    ("낚시", "낚시 초보 장비"),
    ("낚시", "fishing for beginners"),
    ("낚시", "kayak fishing catch"),
    ("낚시", "shore fishing tips"),
    # 32. 레고·미니어처 (KR 3 / EN 3) — 2026-12-04 신규. 레고 조립·디오라마·모형 제작 (손·타임랩스)
    ("레고·미니어처", "레고 조립 과정"),
    ("레고·미니어처", "미니어처 하우스 제작"),
    ("레고·미니어처", "레고 디오라마"),
    ("레고·미니어처", "lego build timelapse"),
    ("레고·미니어처", "miniature diorama build"),
    ("레고·미니어처", "lego city update"),
    # 33. 책 요약·북튜버 (KR 3 / EN 3) — 2026-12-04 신규. 책 요약·독서 노트 (애니·자막·나레이션)
    ("책 요약·북튜버", "책 요약 정리"),
    ("책 요약·북튜버", "독서 노트 추천"),
    ("책 요약·북튜버", "북튜버 리뷰"),
    ("책 요약·북튜버", "book summary animation"),
    ("책 요약·북튜버", "self help book summary"),
    ("책 요약·북튜버", "classic novel explained"),
    # 34. 지리·지도 (KR 3 / EN 3) — 2026-12-04 신규. 지도·국경·지형 이야기 (지도 애니·나레이션)
    ("지리·지도", "지도로 보는 역사"),
    ("지리·지도", "국경이 이상한 나라"),
    ("지리·지도", "지리 상식 세계"),
    ("지리·지도", "geography facts explained"),
    ("지리·지도", "maps that changed history"),
    ("지리·지도", "why borders look like this"),
]

# sp=EgQIAxAB -> This week (이번 주), sp=EgQIBBAB -> This month (이번 달)
# sp=EgQIAxgB -> 이번 주 + 4분 미만(쇼츠 선반). 2026-12-04: 예전 EgIYAQ는 기간 조건이 없어
#   몇 년 전 쇼츠가 후보의 9%를 차지하고 올린 때가 비어 있었다(시험: EgQIAxgB는 19편 전부 1주 안).
SP_THIS_WEEK = "EgQIAxAB"
SP_SHORTS = "EgQIAxgB"
MAX_AGE_DAYS = 30  # 후보 풀에 남길 최대 경과일(HANDOVER 5.1 #1)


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

# 쇼츠 전용 시드(2026-12-04 추가) — 분야별 국내/해외 #shorts. 매 크롤 회차 함께 돌려
# 쇼츠 후보를 계속 쌓는다(API 0유닛). 90초 이하 영상만 수집·수록 대상.
SHORTS_SEEDS = [
    ("해외 반응·국뽕", "외국인 한국 반응 #shorts"), ("해외 반응·국뽕", "foreigner reacts Korea #shorts"),
    ("사연", "사연 쇼츠"), ("사연", "reddit story #shorts"),
    ("경제", "경제 상식 #shorts"), ("경제", "economy explained #shorts"),
    ("테크·AI·IT", "AI 신기술 #shorts"), ("테크·AI·IT", "AI tech #shorts"),
    ("과학·우주", "우주 상식 #shorts"), ("과학·우주", "space facts #shorts"),
    ("역사", "역사 상식 #shorts"), ("역사", "history facts #shorts"),
    ("미스테리", "미스테리 #shorts"), ("미스테리", "unsolved mystery #shorts"),
    ("범죄·법", "실화 범죄 #shorts"), ("범죄·법", "true crime #shorts"),
    ("건강·의학", "건강 상식 #shorts"), ("건강·의학", "health facts #shorts"),
    ("다이어트·운동", "다이어트 운동 #shorts"), ("다이어트·운동", "fat loss #shorts"),
    ("자기계발·동기부여", "자기계발 #shorts"), ("자기계발·동기부여", "psychology facts #shorts"),
    ("K-컬처·연예·스포츠", "K팝 무대 #shorts"), ("K-컬처·연예·스포츠", "kpop #shorts"),
    ("여행", "여행지 추천 #shorts"), ("여행", "travel #shorts"),
    ("기업·브랜드", "브랜드 몰락 #shorts"), ("기업·브랜드", "brand history #shorts"),
    ("교육·공부법", "공부법 #shorts"), ("교육·공부법", "study tips #shorts"),
    ("직장·커리어", "직장인 #shorts"), ("직장·커리어", "career tips #shorts"),
    ("중드(중국드라마쇼츠)", "중국드라마 #shorts"), ("중드(중국드라마쇼츠)", "cdrama recap #shorts"),
    ("운세", "운세 #shorts"), ("운세", "tarot reading #shorts"),
    ("생활·살림", "살림 꿀팁 #shorts"), ("생활·살림", "home hacks #shorts"),
    ("동물", "동물 #shorts"), ("동물", "wildlife #shorts"),
    ("영화·드라마 해설", "영화 해설 #shorts"), ("영화·드라마 해설", "movie recap #shorts"),
    ("괴담·공포·실화", "무서운 이야기 #shorts"), ("괴담·공포·실화", "scary story #shorts"),
    ("AI 리얼일상", "AI 브이로그 #shorts"), ("AI 리얼일상", "ai generated #shorts"),
    ("AI 수익화·부업", "AI 부업 #shorts"), ("AI 수익화·부업", "make money ai #shorts"),
    ("음식·레시피", "간단 요리 #shorts"), ("음식·레시피", "easy recipe #shorts"),
    ("자동차·모빌리티", "자동차 #shorts"), ("자동차·모빌리티", "car restoration #shorts"),
    ("인테리어·집꾸미기", "원룸 리폼 #shorts"), ("인테리어·집꾸미기", "home decor #shorts"),
    ("반려동물", "강아지 훈련 #shorts"), ("반려동물", "cat facts #shorts"),
    ("게임·e스포츠", "게임 상식 #shorts"), ("게임·e스포츠", "gaming facts #shorts"),
    ("원예·식물", "식물 키우기 #shorts"), ("원예·식물", "plant care #shorts"),
    ("낚시", "낚시 #shorts"), ("낚시", "fishing #shorts"),
    ("레고·미니어처", "레고 #shorts"), ("레고·미니어처", "miniature #shorts"),
    ("책 요약·북튜버", "책 요약 #shorts"), ("책 요약·북튜버", "book summary #shorts"),
    ("지리·지도", "지리 상식 #shorts"), ("지리·지도", "geography #shorts"),
    ("심리·인간관계", "심리 #shorts"), ("심리·인간관계", "psychology #shorts"),
    ("정치", "정치 이슈 #shorts"), ("정치", "politics #shorts"),
    ("육아·가족", "육아 꿀팁 #shorts"), ("육아·가족", "parenting tips #shorts"),
    ("연애·결혼", "연애 심리 #shorts"), ("연애·결혼", "dating tips #shorts"),
    ("창업·사업", "창업 #shorts"), ("창업·사업", "startup #shorts"),
    ("철학·인문", "철학 #shorts"), ("철학·인문", "philosophy #shorts"),
    ("종교·영성", "불교 #shorts"), ("종교·영성", "bible #shorts"),
    ("명상·힐링", "명상 #shorts"), ("명상·힐링", "meditation #shorts"),
    ("유튜브·크리에이터", "유튜브 수익 #shorts"), ("유튜브·크리에이터", "youtube growth #shorts"),
]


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


def crawl_search(cat, query, sp=SP_THIS_WEEK):
    encoded = urllib.parse.quote(query)
    url = f"https://www.youtube.com/results?search_query={encoded}&sp={sp}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
        },
    )
    items = []
    try:
        with urllib.request.urlopen(req, timeout=10) as res:
            html = res.read().decode("utf-8", "ignore")
        m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
        if not m:
            return items
        data = json.loads(m.group(1))
        sections = (
            data.get("contents", {})
            .get("twoColumnSearchResultsRenderer", {})
            .get("primaryContents", {})
            .get("sectionListRenderer", {})
            .get("contents", [])
        )
        for sec in sections:
            for item in sec.get("itemSectionRenderer", {}).get("contents", []):
                # 쇼츠 필터(sp=EgIYAQ) 결과는 shortsLockupViewModel 선반으로 온다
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
                            if any(k in cand for k in ("전", "ago", "hour", "day", "week", "month")):
                                pub = cand.replace(" - Shorts 동영상 재생", "").strip()
                                break
                        items.append({
                            "vid": svid, "cat": cat, "query": query, "title": stitle,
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
                ch_id = (
                    ch_runs[0]
                    .get("navigationEndpoint", {})
                    .get("browseEndpoint", {})
                    .get("browseId", "")
                    if ch_runs
                    else ""
                )
                view_text = vr.get("viewCountText", {}).get("simpleText", "") or "".join(
                    r.get("text", "") for r in vr.get("viewCountText", {}).get("runs", [])
                )
                pub_text = vr.get("publishedTimeText", {}).get("simpleText", "")
                len_text = vr.get("lengthText", {}).get("simpleText", "")
                items.append(
                    {
                        "vid": vid,
                        "cat": cat,
                        "query": query,
                        "title": title,
                        "channel_name": ch_name,
                        "channel_id": ch_id,
                        "view_text": view_text,
                        "views_est": parse_view_count(view_text),
                        "published_text": pub_text,
                        "length_text": len_text,
                    }
                )
    except Exception:
        pass
    return items


def run():
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    all_items = {}

    # Preserve existing items from last 48h if any, then merge new ones
    if os.path.exists(POOL_FILE):
        try:
            with open(POOL_FILE, encoding="utf-8") as f:
                old = json.load(f)
            for it in old.get("items", []):
                if it.get("vid"):
                    all_items[it["vid"]] = it
        except Exception:
            pass

    new_count = 0
    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = [pool.submit(crawl_search, cat, q) for cat, q in SEED_QUERIES]
        if os.environ.get("CRAWL_SHORTS", "1") != "0":
            futures += [pool.submit(crawl_search, cat, q, SP_SHORTS) for cat, q in SHORTS_SEEDS]
        for fut in as_completed(futures):
            for it in fut.result():
                vid = it["vid"]
                if vid not in all_items:
                    new_count += 1
                it["crawled_at"] = now_iso
                all_items[vid] = it

    # 30일 넘은 후보·라이브 다시보기는 풀에서 뺀다(2026-12-04). 올린 때를 모르는 것은 남겨 API가 판정
    dropped = 0
    for vid in list(all_items):
        pub = all_items[vid].get("published_text", "")
        age = pub_age_days(pub)
        if is_live_replay(pub) or (age is not None and age > MAX_AGE_DAYS):
            del all_items[vid]
            dropped += 1
    print(f"Dropped {dropped} stale/live-replay candidates")

    # Keep top 5,000 most recent/highest-view candidates
    sorted_items = sorted(
        all_items.values(),
        key=lambda x: (x.get("crawled_at", ""), x.get("views_est", 0)),
        reverse=True,
    )[:5000]

    os.makedirs(os.path.dirname(POOL_FILE), exist_ok=True)
    with open(POOL_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": now_iso,
                "total": len(sorted_items),
                "new_this_run": new_count,
                "items": sorted_items,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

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
