/* ═══════════════════════════════════════════════════════════════
   심화꼬북 전략 — 🎬 롱폼 포맷 확장 · 🌟 스타·셀럽 플레이북
   원본 3개 HTML(v2 설계도 · 스타 v1 · 스타 v2)의 섹션·표·매트릭스·
   체크리스트·생성기를 빠짐없이 옮기고 다크 그린 테마로 재구성.
   index.html 은 이 파일을 <script> 로 불러 쓰기만 한다.
   ═══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  /* ───────── 공통 도우미 ───────── */
  function e(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }
  function loadJSON(key, def) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return def;
      var v = JSON.parse(raw);
      return (v && typeof v === 'object') ? v : def;
    } catch (err) { return def; }
  }
  function saveJSON(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (err) {}
  }
  function copyText(text) {
    return new Promise(function (resolve) {
      if (navigator.clipboard && navigator.clipboard.writeText && /^https?:$/.test(location.protocol)) {
        navigator.clipboard.writeText(text).then(function () { resolve(true); },
          function () { resolve(fallback(text)); });
      } else { resolve(fallback(text)); }
      function fallback(t) {
        try {
          var ta = document.createElement('textarea');
          ta.value = t; ta.setAttribute('readonly', '');
          ta.style.position = 'fixed'; ta.style.top = '-1000px'; ta.style.opacity = '0';
          document.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, t.length);
          var ok = document.execCommand('copy');
          document.body.removeChild(ta);
          return !!ok;
        } catch (err) { return false; }
      }
    });
  }
  function flash(el, msg, bad) {
    if (!el) return;
    el.textContent = msg;
    el.classList.toggle('err', !!bad);
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.textContent = ''; el.classList.remove('err'); }, 3200);
  }

  /* ═══════════════════════════════════════════════════════════
     Ⅰ. 롱폼 포맷 확장 설계도 데이터
     ═══════════════════════════════════════════════════════════ */
  var LF = {
    meta: [
      ['CORE PRINCIPLE', '전면 개편 금지, 단일 변수만 교체'],
      ['TARGET RETENTION', '초반 30초 이탈 방어 + 중반 리텐션 훅'],
      ['EXECUTION UNIT', '레퍼런스 3편 해체 → 1개 포맷 프로토타입']
    ],
    steps: [
      {
        ph: 'PHASE 01', tag: 'CROSS-GENRE SOURCING', h: '이종(異種) 분야 아웃라이어 수집',
        d: '내 카테고리와 겹치지 않으면서, 채널 평균 조회수 대비 3배 이상 터진 영상(Outlier) 3편을 고릅니다.',
        li: [
          ['정보형 채널이라면:', '범죄 다큐, 과학 미스터리, 스포츠 하이라이트 분석 채널 참고'],
          ['브이로그/일상이라면:', '1인 제작 르포, 미니멀리즘 실험, 건축/공간 투어 채널 참고'],
          ['선별 기준:', '구독자 수보다 최근 6개월 내 조회수 급등 그래프 확인']
        ]
      },
      {
        ph: 'PHASE 02', tag: 'BEAT SHEET MAPPING', h: '무음(Mute) 상태로 컷 전환과 시각 리듬 해체',
        d: '소리를 끄고 영상을 재생하며 화면이 바뀌는 주기(Pacing)와 시각 자료의 비율을 초 단위로 기록합니다.',
        li: [
          ['00:00 ~ 00:30 (후킹):', '질문 던지기 / 결말 선공개 / 위기 상황 직격 중 무엇인지 체크'],
          ['컷 호흡 측정:', '화자 단독 샷(A-Roll)과 자료 화면(B-Roll)이 몇 초마다 교차하는지 기록'],
          ['리텐션 리셋 지점:', '영상이 지루해질 타이밍(보통 3분, 6분대)에 어떤 장치를 쓰는지 메모']
        ]
      },
      {
        ph: 'PHASE 03', tag: 'STRUCTURAL TRANSPLANT', h: '내 핵심 주제에 타 장르 뼈대 이식',
        d: '기존에 내가 다루던 소재는 그대로 두고, 서술 순서(시퀀스)만 레퍼런스의 방식으로 재배치합니다.',
        li: [
          ['기존 방식:', '“오늘은 A를 잘하는 3가지 방법을 알려드리겠습니다” (나열식)'],
          ['이식 후 방식:', '“A를 잘못해서 망한 실제 사례에서 발견한 단 하나의 규칙” (추적식)'],
          ['핵심 체크:', '대본의 첫 문장에서 ‘정보’가 아니라 ‘궁금증(Open Loop)’을 열었는가']
        ]
      },
      {
        ph: 'PHASE 04', tag: 'CONTROLLED A/B TEST', h: '기존 템플릿 기반 ‘단일 변수’ 실험',
        d: '템플릿 3개를 버리지 마세요. 가장 성적이 안정적인 1번 템플릿에서 딱 한 구간만 새 포맷으로 교체합니다.',
        li: [
          ['1회차 실험:', '본론과 편집은 그대로 두고 초반 45초 오프닝 구조만 변경'],
          ['2회차 실험:', '오프닝이 검증되면 중반부 전개 방식(비교/실험/스토리) 확장'],
          ['데이터 판독:', '유튜브 스튜디오 ‘시청 지속 시간’ 그래프의 초반 30초 잔존율 비교']
        ]
      }
    ],
    arch: [
      {
        tab: '01. 미스터리 추적형 (Deep-Dive)',
        h: '01. 미스터리 추적형 (Investigative Deep-Dive)',
        d: '정답을 먼저 알려주지 않고, 단서를 하나씩 공개하며 시청자가 끝까지 추리하게 만드는 몰입형 구조',
        tags: ['평균 시청시간 극대화', '자료화면 비중 60%+', '권장 길이: 12~18분'],
        tl: [
          ['00:00 — 00:45 // HOOK', '이상 현상 & 모순 제시', '상식적으로 이해되지 않는 결과나 기이한 현상을 먼저 던지고 “왜 이런 일이 벌어졌을까?”로 질문 고정'],
          ['00:45 — 04:00 // CLUE 1', '표면적 원인과 1차 가설', '대중이 흔히 믿는 첫 번째 이유를 설명한 뒤, 결정적 반증 데이터를 꺼내 가설을 뒤집음'],
          ['04:00 — 09:00 // CLUE 2', '결정적 전환점 & 숨겨진 맥락', '사건의 판도를 바꾼 핵심 변수, 인터뷰, 문헌, 혹은 비하인드 스토리를 타임라인 순으로 추적'],
          ['09:00 — END // PAYOFF', '진실 공개 & 현재의 의미', '모든 퍼즐을 맞춘 최종 결론을 제시하고, 이 사건이 현재 시청자에게 주는 시사점으로 마무리']
        ],
        best: '비즈니스, 역사, IT/테크, 심리, 트렌드 분석 등 ‘원인 규명’이 가능한 모든 정보성 채널',
        edit: '문서/기사 하이라이트 줌인, 지도/타임라인 그래픽, 챕터 전환 시 짧은 사운드 이펙트(Riser) 활용'
      },
      {
        tab: '02. 극한 실험/검증형 (Challenge)',
        h: '02. 극한 실험/검증형 (Hypothesis & Test)',
        d: '가설을 세우고 직접 시간·비용·몸을 투입해 결과를 증명하는 과정 중심의 고자극 포맷',
        tags: ['클릭률(CTR) 강점', '서사적 긴장감', '권장 길이: 10~15분'],
        tl: [
          ['00:00 — 00:40 // STAKES', '가설 선언 & 판돈 설정', '“진짜 ~하면 ~될까?” 명확한 규칙과 제한 조건(기간, 예산)을 선언하고 실패 시 페널티 명시'],
          ['00:40 — 03:30 // SETUP', '기준점(Baseline) 측정', '실험 전 초기 상태를 수치로 명확히 기록하여 나중에 변화 폭을 직관적으로 비교할 수 있게 세팅'],
          ['03:30 — 08:30 // FRICTION', '예상치 못한 변수와 위기', '순조롭던 실험 중 터지는 돌발 변수, 포기하고 싶은 순간, 중간 점검 수치를 가감 없이 노출'],
          ['08:30 — END // RESULT', '최종 수치 공개 & 결론', 'Before & After 데이터를 나란히 비교하고, 이 실험을 통해 얻은 현실적 효용과 한계 정리']
        ],
        best: '자기계발, 재테크, 운동/건강, 요리, 생산성 툴, 라이프스타일 전반',
        edit: '화면 상단 고정 진행률 바(Day 1 → Day 30), 중간 수치 팝업 그래픽, 빠른 배속 몽타주'
      },
      {
        tab: '03. 실패 해부/역설형 (Post-Mortem)',
        h: '03. 실패 해부/역설형 (Failure Post-Mortem)',
        d: '“성공하는 법” 대신 “절대 망하는 법”을 해부하여 시청자의 손실 회피 심리를 자극하는 포맷',
        tags: ['저장/공유율 높음', '제작 난이도 하', '권장 길이: 8~12분'],
        tl: [
          ['00:00 — 00:35 // WARNING', '치명적 손실 장면 선공개', '가장 뼈아픈 실패 결과나 잘못된 통념을 먼저 보여주고 “당신도 이 함정에 빠지고 있다”고 경고'],
          ['00:35 — 03:30 // TRAP 1', '가장 흔한 착각 (초보자 함정)', '겉보기에 그럴듯해서 모두가 따라 하지만 실제로는 독이 되는 첫 번째 행동 패턴 분석'],
          ['03:30 — 07:30 // TRAP 2', '결정적 붕괴 원인 (구조적 결함)', '실패가 확정되는 결정적 순간과 그 이면의 메커니즘을 구체적 사례/데이터로 해부'],
          ['07:30 — END // PIVOT', '역설적 해법 & 체크리스트', '실패 요소를 정반대로 뒤집은 실행 기준 2~3가지를 제시하며 즉시 적용 가능하게 정리']
        ],
        best: '기존 정보 전달형 템플릿에서 가장 적은 리소스로 즉시 전환 가능한 고효율 포맷',
        edit: '붉은색 경고 타이포그래피, 잘못된 예시 vs 올바른 예시 화면 분할(Split Screen) 비교'
      },
      {
        tab: '04. vs 대결/비교 검증형 (Showdown)',
        h: '04. vs 대결/비교 검증형 (Tier & Showdown)',
        d: '두 가지 이상의 선택지, 가격대, 방식의 우열을 명확한 기준으로 가려내어 결정 장애를 해결하는 포맷',
        tags: ['검색 유입 최적화', '댓글 논쟁 유도', '권장 길이: 10~16분'],
        tl: [
          ['00:00 — 00:40 // MATCHUP', '대결 구도 & 평가 기준 선언', '비교 대상(예: 3만 원 vs 30만 원, A방식 vs B방식)을 소개하고 승패를 가를 3가지 평가 기준 공개'],
          ['00:40 — 04:30 // ROUND 1', '기본기 및 접근성 테스트', '첫 번째 기준(비용, 난이도, 스펙 등)에서 양쪽의 실제 퍼포먼스를 동일 조건으로 테스트'],
          ['04:30 — 08:30 // ROUND 2', '극한 상황/실전 테스트', '결정적 차이가 드러나는 스트레스 테스트를 진행해 의외의 반전 포인트 도출'],
          ['08:30 — END // VERDICT', '상황별 최종 승자 판정', '단순 1등 발표가 아니라 “A유형 시청자는 이것, B유형 시청자는 저것”으로 명확히 교통정리']
        ],
        best: '제품 리뷰, IT, 패션, 여행, 공부법, 자산 배분 전략 등 선택지가 나뉘는 분야',
        edit: '라운드별 스코어보드 그래픽, 동일 프레임 동시 비교 영상, 최종 요약 매트릭스 표'
      },
      {
        tab: '05. 1인칭 밀착 르포형 (Immersion)',
        h: '05. 1인칭 밀착 르포형 (Immersive Field Note)',
        d: '화자의 내레이션과 현장감 있는 사운드를 중심으로, 시청자가 그 공간과 시간에 함께 있는 듯한 경험 제공',
        tags: ['팬덤 충성도 강화', '사운드 디자인 핵심', '권장 길이: 15~25분'],
        tl: [
          ['00:00 — 00:50 // ATMOSPHERE', '현장 앰비언스 & 내레이션 독백', '배경음악 없이 현장 소음(빗소리, 키보드, 발소리)과 짧은 독백으로 시작해 순식간에 분위기 장악'],
          ['00:50 — 05:00 // JOURNEY', '목적지와 결핍의 공유', '오늘 이곳에 온 이유, 혹은 지금 해결하려는 내면의 고민을 솔직하게 털어놓으며 정서적 동기화'],
          ['05:00 — 12:00 // OBSERVATION', '디테일 관찰과 만남', '사건이나 공간을 디테일하게 관찰하고, 현장에서 마주친 인물이나 예상치 못한 장면 기록'],
          ['12:00 — END // REFLECTION', '여운을 남기는 통찰', '억지 교훈을 강요하지 않고, 하루/여정을 마치며 바뀐 시선 하나를 담담하게 건네며 종료']
        ],
        best: '크리에이터의 캐릭터와 시선이 중요한 브이로그, 작업기, 여행, 다큐멘터리 에세이',
        edit: '자막 최소화(영화 자막 스타일), 호흡이 긴 와이드 샷과 극단적 클로즈업(인서트)의 대비'
      }
    ],
    matrix: [
      { lv: 'LV.1 즉시 적용', v: '오프닝 30초 훅 구조', before: '인사 + 오늘 다룰 주제 3가지 요약 안내', after: '인사 생략 + 가장 충격적인 결과물/실패 장면부터 15초 재생' },
      { lv: 'LV.1 즉시 적용', v: '서술 시점과 프레이밍', before: '“~하는 법 5가지” (정답 나열형)', after: '“~하면 100% 망하는 이유 5가지” (위기 경고형)' },
      { lv: 'LV.2 중급 변주', v: '비주얼 리듬 (A/B Roll)', before: '화자 말하는 얼굴 80% + 간단한 자막', after: '화자 40% + 관련 기사/데이터/현장 인서트 60% 교차 편집' },
      { lv: 'LV.2 중급 변주', v: '중반부 리텐션 장치', before: '단조로운 설명이 5분 이상 지속', after: '4분 지점에 중간 결론(1차 반전) 배치 후 2막 질문 새로 열기' },
      { lv: 'LV.3 포맷 확장', v: '기획 단위의 전환', before: '책상 앞에서 자료 조사 후 말로 설명', after: '직접 7일간 실행/비교 테스트한 기록물을 근거로 해설' }
    ]
  };

  /* ═══════════════════════════════════════════════════════════
     Ⅱ. 스타·셀럽 플레이북 데이터 (v1 + v2 병합)
     ═══════════════════════════════════════════════════════════ */
  var STAR = {
    story: [
      {
        step: 'STEP 01 · 결핍과 대비', tag: '초반 30초 후킹',
        h: '화려함 뒤의 ‘결정적 한 장면’으로 시작하기', h2: '영광과 결핍의 극단 대비',
        d: '데뷔 일자부터 읊지 마세요. 대상 수상 직후 무대 뒤에서 오열하던 순간이나, 은퇴를 고민하던 가장 어두운 시기의 인터뷰 한 줄을 0초에 배치해 호기심을 겁니다.',
        extra: '대본 공식: “모두가 환호하던 그날 밤, 정작 그녀는 이 말을 남기고 사라졌습니다.”',
        d2: '가장 화려한 무대(대상 수상, 월드투어) 장면 직후, 가장 처절했던 무명·슬럼프 순간을 15초 안에 교차 배치해 호기심을 극대화합니다.'
      },
      {
        step: 'STEP 02 · 서사 전환점', tag: '서사 압축 기술',
        h: '3막 구조의 ‘터닝 포인트’ 설계', h2: '결정적 터닝 포인트 3막',
        d: '인물의 일대기를 ① 무명/시련기 → ② 운명을 바꾼 결정적 선택(터닝 포인트) → ③ 태도와 철학의 완성으로 압축해 한 편의 단편 영화처럼 호흡을 조절합니다.',
        extra: '리듬 팁: 3~4분마다 새로운 챕터 타이틀 자막과 BGM 전환으로 뇌를 환기하세요.',
        d2: '인생 전체를 다루지 마세요. 스타의 운명을 바꾼 ‘단 3번의 선택과 위기’만 골라 사건 중심으로 깊게 파고듭니다.'
      },
      {
        step: 'STEP 03 · 1차 사료 발굴', tag: '카타르시스 장치',
        h: '과거 인터뷰 ‘복선 회수’ 연출', h2: '과거 복선과 디테일 회수',
        d: '10년 전 무명 시절 라디오에서 했던 사소한 다짐과, 현재 정상에 올라 실현된 장면을 교차 편집(Cross-Cut)하면 시청자에게 강한 전율과 소장 욕구를 줍니다.',
        extra: '소스 팁: 옛 잡지 인터뷰, 팬캠 멘트, 비하인드 메이킹 속 짧은 한마디가 핵심입니다.',
        d2: '무명 시절 인터뷰의 사소한 한마디나 연습실 일화가 5년 뒤 어떻게 현실이 되었는지 연결할 때 시청자는 전율을 느낍니다.'
      },
      {
        step: 'STEP 04 · 보편적 메시지', tag: '댓글·공유 유도',
        h: '스타의 이야기를 ‘나의 이야기’로 치환', h2: '보편적 인간미로 마무리',
        d: '단순히 “대단하다”로 끝나면 팬만 봅니다. 스타가 슬럼프를 돌파한 방식이 오늘을 살아가는 시청자에게 어떤 위로와 영감을 주는지 엔딩 내레이션으로 연결하세요.',
        extra: '댓글 유도: 엔딩에 스타의 명언과 함께 시청자의 경험을 묻는 질문을 남기세요.',
        d2: '스타를 동경의 대상에서 ‘나와 같은 고민을 하는 인간’으로 치환하며, 시청자 자신의 삶에 대입할 수 있는 질문을 남깁니다.'
      }
    ],
    formats: [
      {
        tab: '① 시네마틱 인물 다큐형',
        v2: {
          h: '01. 시네마틱 인물 다큐형 (15~22분)',
          d: '한 아티스트의 서사를 한 편의 넷플릭스 다큐처럼 밀도 있게 조명하는 정통 롱폼',
          rec: '추천: 팬덤 결집 · 높은 완주율',
          tl: [
            ['00:00 ~ 00:45', '콜드 오픈 (Cold Open)', '숨소리·무대 암전 직전의 긴장감 있는 육성 컷 + “아무도 이 사람이 여기까지 올 줄 몰랐습니다” 내레이션'],
            ['00:45 ~ 05:00', '1막: 결핍의 시기', '데뷔 전후의 냉혹한 평가, 당시 가요계·영화계 트렌드와 동떨어져 고전했던 구체적 에피소드'],
            ['05:00 ~ 13:00', '2막: 균열과 돌파구', '모든 것을 바꾸어 놓은 한 곡의 노래, 한 편의 작품 제작 비화와 스태프·동료들의 증언 인용'],
            ['13:00 ~ 18:00', '3막: 왕관의 무게와 현재', '정상 자리에 오른 뒤 마주한 새로운 고민과 이 스타가 대중문화에 남긴 대체 불가능한 가치 정리']
          ]
        },
        v1: {
          h: '① 시네마틱 인물 다큐형 (12~18분 호흡)', spec: '팬덤 유입 & 높은 저장·공유율 특화',
          tl: [
            ['00:00 — 01:00', '프롤로그: 상징적 순간', '가장 빛나는 순간과 가장 처절했던 순간을 대비시키는 감성 내레이션과 잔잔한 피아노 인트로.'],
            ['01:00 — 05:30', '1막: 아무도 몰랐던 뿌리', '데뷔 전 아르바이트, 오디션 탈락 일화, 가족사 등 인물의 가치관을 형성한 원초적 배경.'],
            ['05:30 — 11:00', '2막: 균열과 돌파의 서사', '대중의 오해나 슬럼프를 정면으로 돌파한 작품·무대·인터뷰 중심의 밀도 높은 전개.'],
            ['11:00 — END', '에필로그: 시대의 아이콘', '동료들의 증언과 과거 복선 회수로 뭉클한 여운을 남기며 마무리.']
          ],
          secret: '과한 예능 효과음 대신 영사기 필름 텍스처, 2.35:1 시네마 레터박스, 인터뷰 원문 인용 카드 자막을 활용하면 고급 매거진 다큐 느낌을 줄 수 있습니다.'
        }
      },
      {
        tab: '② 결정적 10분 비하인드형',
        v2: {
          h: '02. 결정적 10분 비하인드형 (10~14분)',
          d: '생애 전체가 아닌 ‘전설의 시상식 무대’, ‘캐스팅 비화’ 등 단 하나의 사건을 현미경처럼 분석',
          rec: '추천: 알고리즘 확산 · 높은 클릭률',
          tl: [
            ['00:00 ~ 00:40', '하이라이트 줌인 후킹', '전설로 남은 3초 장면을 슬로우 모션으로 보여주며 “이 표정 뒤에 숨겨진 진짜 이유” 질문 투척'],
            ['00:40 ~ 04:30', '사건 발생 24시간 전', '음향 사고, 부상 투혼, 대본 급수정 등 무대 뒤에서 벌어졌던 긴박한 상황을 시간순으로 재구성'],
            ['04:30 ~ 09:30', '프레임 단위 디테일 해석', '대중이 놓쳤던 손짓, 애드리브, 카메라 워킹의 의도를 짚어주며 “그래서 레전드가 되었다” 입증'],
            ['09:30 ~ 12:00', '후폭풍과 업계 반응', '해당 사건 이후 바뀐 업계의 기준과 후배 스타들에게 미친 영향력 요약']
          ]
        },
        v1: {
          h: '② 결정적 10분 비하인드형 (8~12분 호흡)', spec: '알고리즘 폭발 & 높은 클릭률(CTR) 특화',
          tl: [
            ['00:00 — 00:40', '사건의 단면 클로즈업', '“단 3분짜리 무대가 탄생하기까지 48시간 동안 벌어진 일”처럼 시간·공간을 좁혀 긴장감 조성.'],
            ['00:40 — 04:00', '위기 상황 브리핑', '음향 사고, 부상 투혼, 대본 전면 수정 등 당시 현장 스태프와 주변인 시선의 위기 묘사.'],
            ['04:00 — 08:30', '디테일 해부 (프레임 단위)', '대중이 놓쳤던 손짓, 시선 처리, 애드리브가 만들어진 숨은 이유를 줌인·슬로우로 해설.'],
            ['08:30 — END', '그날 이후 바뀐 것들', '이 하나의 사건이 연예계 트렌드나 스타의 커리어에 남긴 파급력 정리.']
          ],
          secret: '긴 일대기보다 ‘특정 시상식 무대’, ‘전설의 드라마 1씬’처럼 핀포인트 주제를 잡으면 제작 시간은 줄고 몰입도는 2배 이상 높아집니다.'
        }
      },
      {
        tab: '③ 라이벌·평행이론 비교형',
        v2: {
          h: '03. 라이벌·평행이론 비교형 (14~18분)',
          d: '동시대 두 스타의 상반된 선택과 커리어 궤적을 교차 편집해 극적인 긴장감을 만드는 포맷',
          rec: '추천: 토론 댓글 폭발 · 체류시간 극대화',
          tl: [
            ['00:00 ~ 00:50', '데칼코마니 오프닝', '같은 해 데뷔, 같은 오디션, 혹은 같은 배역을 두고 엇갈린 두 스타의 현재 모습을 분할 화면으로 제시'],
            ['00:50 ~ 06:00', 'A의 방식: 정공법과 확장', '첫 번째 스타가 위기를 돌파한 전략(예: 글로벌 시장 직행, 파격 변신)과 그로 인한 성취 분석'],
            ['06:00 ~ 11:30', 'B의 방식: 본질과 밀도', '두 번째 스타가 선택한 정반대의 길(예: 작품성 고집, 신비주의)이 빛을 발한 결정적 순간'],
            ['11:30 ~ 15:00', '정상에서의 재회', '서로 다른 길 끝에서 결국 시대의 아이콘이 된 두 인물의 공통 핵심 DNA 도출']
          ]
        },
        v1: {
          h: '③ 라이벌·평행이론 비교형 (10~15분 호흡)', spec: '댓글 토론 유도 & 양쪽 팬덤 동시 흡수',
          tl: [
            ['00:00 — 00:50', '두 스타의 교차점 제시', '같은 시기 데뷔, 같은 배역 제안, 혹은 정반대 매력으로 한 시대를 양분한 두 인물의 운명적 대비.'],
            ['00:50 — 05:00', '공통점: 닮은 출발선', '두 사람이 겪었던 비슷한 시련과 시대적 배경을 나란히 배치해 평행이론의 흥미 유발.'],
            ['05:00 — 10:30', '갈림길: 결정적 선택의 차이', '결정적 순간에 A와 B가 내린 서로 다른 선택과 그로 인해 펼쳐진 두 가지 성공 방정식 분석.'],
            ['10:30 — END', '시너지와 존중의 엔딩', '우열을 가르는 자극적 비교 대신, 서로가 있었기에 더 빛났던 두 스타의 현재를 조명.']
          ],
          secret: '한쪽을 깎아내리면 역풍을 맞습니다. 두 인물 모두를 매력적으로 비추는 ‘균형 잡힌 큐레이터’ 시선을 유지해야 구독 전환율이 높습니다.'
        }
      },
      {
        tab: '④ 추락·재평가 추적형',
        v2: {
          h: '04. 추락과 재평가 추적형 (15~20분)',
          d: '오해나 슬럼프로 잊혔던 스타가 어떻게 대중의 마음을 다시 되돌렸는지 추적하는 역전 드라마',
          rec: '추천: 감동 서사 · 3040 타깃 강세',
          tl: [
            ['00:00 ~ 00:45', '편견 깨기 질문', '“한때 모두가 외면했던 이 배우가 10년 뒤 다시 호명되는 이유는 무엇일까요?”로 고정관념 타격'],
            ['00:45 ~ 06:00', '침묵의 시간과 오해의 전말', '당시 언론 보도와 달리 실제로는 어떤 일이 있었는지 팩트 체크와 당시 인터뷰 근거 제시'],
            ['06:00 ~ 13:00', '공백기 동안 쌓아 올린 무기', '보이지 않는 곳에서 연극 무대, 독립 영화, 보컬 트레이닝 등으로 내공을 다진 과정 조명'],
            ['13:00 ~ 17:00', '역주행과 재평가의 순간', '대중의 시선이 완전히 뒤집힌 결정적 계기와 “진짜는 결국 살아남는다”는 울림 있는 엔딩']
          ]
        },
        v1: {
          h: '④ 미스터리·재평가 추적형 (12~16분 호흡)', spec: '완주율(시청 지속 시간) 최상위 포맷',
          tl: [
            ['00:00 — 00:45', '질문 던지기 (미스터리 훅)', '“왜 모두가 외면했던 그 작품이 10년 뒤 역주행 신화가 되었을까?”처럼 의문문으로 시작.'],
            ['00:45 — 05:00', '당시의 오해와 편견', '발매·방영 당시의 차가운 반응, 언론 헤드라인, 대중이 오해했던 지점을 객관적으로 제시.'],
            ['05:00 — 10:30', '단서 추적: 숨겨진 진심', '뒤늦게 밝혀진 제작 비화, 미담, 혹은 시대를 너무 앞서갔던 디테일을 하나씩 단서처럼 공개.'],
            ['10:30 — END', '시간이 증명한 가치', '현재의 재평가 반응과 함께 시청자에게 따뜻한 카타르시스 제공.']
          ],
          secret: '결론을 초반에 다 말하지 말고 ‘첫 번째 단서 → 두 번째 단서 → 결정적 반전’ 순으로 계단식 정보 공개를 하면 이탈률이 급감합니다.'
        }
      },
      {
        tab: '⑤ 스타일·아이코닉 아카이브형',
        v2: {
          h: '05. 스타일·아이코닉 아카이브형 (12~16분)',
          d: '패션, 메이크업, 무대 연출, 애티튜드 등 스타만의 ‘미학적 세계관’을 분석하는 비주얼 롱폼',
          rec: '추천: 여성 시청자 · 해외 반응 우수',
          tl: [
            ['00:00 ~ 00:40', '아이코닉 룩 몽타주', '시대를 대표하는 레드카펫·공항·무대 스타일링 5컷을 비트에 맞춰 빠르게 교차하며 시선 고정'],
            ['00:40 ~ 05:00', '시그니처 공식 해부', '실루엣, 컬러 팔레트, 헤어·메이크업 디테일 등 이 스타만이 소화할 수 있는 3가지 비주얼 규칙 분석'],
            ['05:00 ~ 10:30', '콘셉트 변천사 연대기', '데뷔 초 청순·하이틴 무드에서 성숙한 럭셔리 아이콘으로 이미지를 진화시킨 영리한 브랜딩 전략'],
            ['10:30 ~ 14:00', '트렌드 파급력', '완판 기록, 패션 하우스 앰버서더 발탁 배경 및 글로벌 스타일 아이콘으로 자리매김한 비결']
          ]
        },
        v1: {
          h: '⑤ 스타일·아이코닉 아카이브형 (8~11분 호흡)', spec: '여성 시청층·뷰티/패션/감성 채널 시너지',
          tl: [
            ['00:00 — 00:45', '시그니처 무드 선언', '“왜 그녀가 걸치면 평범한 아이템도 트렌드가 될까?” 스타 고유의 아우라와 미학 정의.'],
            ['00:45 — 04:30', '시대별 변천사 (Era Archive)', '데뷔 초 풋풋한 무드부터 성숙한 시그니처 스타일이 완성되기까지의 연대기별 화보·무대 분석.'],
            ['04:30 — 08:00', '디테일 공식 3가지', '컬러 팔레트, 애티튜드, 소품 활용 등 스타의 이미지를 완성하는 3가지 미학적 키워드 해부.'],
            ['08:00 — END', '일상에 적용하는 무드 팁', '스타의 태도와 감각을 시청자의 일상 스타일링이나 라이프스타일에 녹여내는 방법 제안.']
          ],
          secret: '매거진 화보 레이아웃처럼 화면을 분할(Split Screen)하고 컬러 팔레트 칩을 화면 옆에 띄우면 시각적 만족도가 극대화됩니다.'
        }
      }
    ],
    details: [
      {
        h: '🌷 썸네일 & 제목 황금 공식',
        v2h: '썸네일 공식: ‘극단적 표정 대비 + 8자 이내 감정 카피’',
        v1: [
          '표정의 대비(Before & After): 웃고 있는 현재 모습과 눈물짓거나 고뇌하는 과거 모습을 반반 배치하면 스토리의 밀도가 한눈에 전달됩니다.',
          '텍스트는 8자 이내, 감정의 핵심어만: 인물 이름은 제목에 양보하고, 썸네일에는 “결국 오열한 이유”, “10년 전 예언”처럼 호기심을 자극하는 짧은 카피만 넣으세요.',
          '제목 공식 [인물/상황] + [반전/결핍] + [궁금증]: 단순 요약형 제목 대신 “탑배우가 모든 작품 거절하고 시골로 내려간 진짜 이유”처럼 서사의 틈을 만드세요.',
          '시선 유도 컬러 포인트: 인물 사진 배경은 채도를 살짝 낮추고, 핵심 키워드나 테두리에 로즈·골드·아이보리 포인트를 주어 모바일 화면에서도 즉시 시선을 끕니다.'
        ],
        note: '인물 이름을 제목에 양보하고 썸네일엔 감정 카피만 — v1의 4가지 규칙과 v2의 심화 노하우를 함께 봅니다.',
        v2: '인물 얼굴만 크게 넣는 썸네일은 이제 평범합니다. 좌측에는 환하게 웃는 전성기 컷(채도 높음), 우측에는 고개 숙인 흑백 컷(채도 낮음)을 배치해 시각적 대비를 만드세요. 텍스트는 인물 이름을 반복하지 말고 “결국 울음을 터뜨린 이유”, “모두가 속았던 10년”처럼 8자 이내의 감정 트리거 문구만 넣어야 클릭률이 2배 이상 오릅니다.'
      },
      {
        h: '🎬 편집 리듬',
        v2h: '편집 리듬: ‘3.5초 컷 전환 + 켄 번즈(Ken Burns) 무빙’',
        v1: [
          '3~4초 룰 (정지 화면 금지): 스틸 사진 한 장이 4초 이상 멈춰 있으면 이탈합니다. 미세한 줌인(Ken Burns), 패닝, 하이라이트 밑줄, 신문 스크랩 효과를 섞어 시각적 리듬을 유지하세요.',
          '원본 육성(인터뷰 클립)의 전략적 배치: 내레이션만 계속 이어지면 단조롭습니다. 결정적인 감정선마다 스타의 실제 인터뷰 육성을 5~10초씩 끼워 넣어 현장감을 살리세요.',
          '자막 위계 통일: 내레이션 자막은 깔끔한 고딕/명조 정위치로 가독성을 높이고, 핵심 명언이나 기사 헤드라인만 별도의 디자인 카드로 강조하세요.'
        ],
        note: '정지 화면 4초 이상 금지 · 컷마다 미세 무빙. 자막은 위계를 통일합니다.',
        v2: '정지된 화보나 기사 캡처 화면이 4초 이상 멈춰 있으면 시청자는 즉시 지루함을 느낍니다. 모든 스틸 이미지에 100% → 108% 미세 줌인(Zoom-in) 또는 패닝 효과를 걸어 살아 움직이는 느낌을 주세요. 또한 핵심 키워드만 화면 중앙에 세리프 폰트로 크게 띄워 시각적 환기를 주면 이탈률이 크게 줄어듭니다.'
      },
      {
        h: '🎚 사운드 설계 · 오디오 연출법',
        v2h: '사운드 설계: ‘원본 육성 샌드위치 기법 & 3단 BGM 변주’',
        v1: [
          '감정선별 BGM 3단 변주: 도입부(미스터리/잔잔한 엠비언트) → 시련기(단조 피아노·스트링) → 돌파·엔딩(희망적이고 웅장한 선율)으로 음악을 갈아끼워 몰입을 이끕니다.'
        ],
        note: '내레이션만 이어지면 단조롭습니다. 3분마다 원본 육성을 끼워 넣고 BGM은 3단으로 갈아끼웁니다.',
        v2: '유튜버 목소리만 15분 내내 이어지면 단조롭습니다. 3분마다 5~10초 분량의 스타 실제 인터뷰 육성이나 무대 숨소리를 삽입해 몰입감을 리셋하세요. BGM은 도입부(미스터리 앰비언트) → 위기 구간(낮은 첼로·피아노) → 클라이맥스(웅장한 스트링) 3단계로 분리해 감정선을 직접 조종해야 합니다.'
      },
      {
        h: '🔎 리서치 팁',
        v2h: '리서치 팁: ‘나무위키 대신 팬덤 아카이브와 옛날 지면 인터뷰 공략’',
        v1: [],
        note: '남들이 다 아는 요약본 대신, 아무도 꺼내지 않은 1차 사료 2~3개가 영상의 깊이를 바꿉니다.',
        v2: '누구나 아는 나무위키 요약본은 시청자가 이미 다 본 내용입니다. 잡지사(보그, W, 엘르 등)의 과거 롱폼 텍스트 인터뷰, 라디오 DJ 시절 코멘트, 팬들이 정리한 비하인드 타래에서 “당시엔 스쳐 지나갔지만 지금 보니 소름 돋는 말” 2~3개만 발굴해도 영상의 깊이가 완전히 달라집니다.'
      }
    ],
    rights: [
      {
        src: '방송사·OTT 영상 클립', v1risk: '주의 필요', v2state: '주의 편집',
        v1: '원본 영상을 연속으로 5초 이상 무편집 송출하지 마세요. 화면 비율 변형, 프레임 액자 연출, 3~4초 단위 교차 컷 편집과 함께 비평·해설 목적의 창작 내레이션을 입혀 공정 이용(Fair Use) 요건을 충족해야 합니다.',
        v2std: '비평·해설 목적의 3~5초 이내 짧은 컷 교차 편집',
        v2tip: '무편집 연속 재생 금지. 화면 비율 변형(액자 프레임) + 내레이션 필수 결합'
      },
      {
        src: '음원 및 무대 BGM', v1risk: '수익 제한 위험', v2state: 'BGM 대체 권장',
        v1: '무대 영상 속 원곡 오디오가 길게 들어가면 콘텐츠 ID에 의해 수익이 원저작권자에게 귀속됩니다. 꼭 필요한 3~5초 하이라이트 외에는 오디오를 줄이고 저작권 프리 BGM과 내레이션으로 덮으세요.',
        v2std: '유튜브 공식 라이선스 라이브러리 또는 무드 BGM 사용',
        v2tip: '원곡 AR 5초 이상 삽입 시 즉시 저작권 수익 공유/차단 발생'
      },
      {
        src: '언론 보도사진·화보', v1risk: '비교적 안전', v2state: '안전 활용',
        v1: '기사 출처와 날짜를 화면 구석에 명시하고, 단순 사진 나열이 아닌 기사 헤드라인 스크랩·타임라인 그래픽 등 2차 가공 디자인을 더해 시각적 변형을 주면 안전합니다.',
        v2std: '출처(매체명·연도) 명시 후 변형·콜라주·줌인 연출',
        v2tip: '단순 슬라이드쇼 지양. 텍스트 하이라이트 및 그래픽 레이어 추가'
      },
      {
        src: '대본 톤앤매너 · 루머·사생활 이슈', v1risk: '필수 준수', v2state: '팩트 중심 필수',
        v1: '확인되지 않은 루머나 자극적 단정(“~라고 한다더라”)은 노란딱지 및 법적 분쟁의 원인이 됩니다. 공식 인터뷰, 보도된 팩트, 본인 발언 원문을 기반으로 긍정적·입체적 서사를 구축하세요.',
        v2std: '공식 입장문·판결문·언론 확인 팩트만 인용',
        v2tip: '확인되지 않은 찌라시 단정 표현 금지 (명예훼손 및 노란딱지 직결)'
      }
    ],
    checks: [
      '초반 30초 안에 ‘가장 화려한 순간 vs 가장 힘든 순간’ 대비 배치 완료',
      '나무위키 외 잡지 인터뷰·육성 클립 2개 이상 발굴 완료',
      '썸네일 카피 8자 이내 & 좌우 표정 대비 구도 확정',
      '방송 클립 3~5초 컷 편집 및 저작권 BGM 분리 완료'
    ]
  };

  /* 스타 대본 뼈대 생성기 — v2 포맷별 템플릿 (원문 그대로) */
  var STAR_TPL = {
    docu: function (star, kw) {
      return `[스타 시네마틱 다큐 기획안] 주인공: ${star}
■ 핵심 서사 키워드: ${kw}
■ 권장 러닝타임: 16~20분

1. [00:00~00:45] 콜드 오픈 (극단 대비 후킹)
- 화면: ${star}의 가장 화려한 전성기 무대/수상 컷 → 즉시 흑백 전환 후 고독했던 과거 인터뷰 육성
- 내레이션: "모두가 ${star}의 화려한 현재만 기억하지만, 정작 이 사람이 버텨낸 '${kw}'의 시간은 잘 알지 못합니다."

2. [00:45~05:30] 1막: 결핍과 외면의 시기
- 당시 업계의 냉혹한 평가와 ${star}가 마주했던 현실적 한계 정리
- 핵심 자료: 무명 시절 잡지 인터뷰 문구 하이라이트 + 3.5초 컷 리듬 편집

3. [05:30~13:00] 2막: 운명을 바꾼 결정적 선택
- '${kw}'을 정면 돌파하게 만든 단 하나의 작품/곡 제작 비화
- 동료 및 스태프가 증언하는 ${star}의 집요한 디테일 삽입

4. [13:00~17:30] 3막: 대체 불가능한 아이콘이 되기까지
- 과거 복선(예전 인터뷰의 다짐) 회수 + 시청자에게 여운을 남기는 엔딩 질문`;
    },
    behind: function (star, kw) {
      return `[결정적 10분 비하인드 기획안] 주인공: ${star}
■ 핵심 사건: ${kw}
■ 권장 러닝타임: 11~14분

1. [00:00~00:40] 하이라이트 줌인 후킹
- 화면: 레전드로 남은 3초 장면을 슬로우 모션으로 확대
- 내레이션: "${star}의 인생을 바꾼 단 10분, 이 표정 뒤에 숨겨진 '${kw}'의 전말을 추적합니다."

2. [00:40~04:30] 사건 발생 24시간 전
- 무대/촬영 직전까지 벌어졌던 긴박한 변수와 위기 상황 타임라인 재구성

3. [04:30~09:30] 프레임 단위 디테일 해석
- 대중이 놓쳤던 손짓, 눈빛, 애드리브가 왜 신의 한 수였는지 3가지 포인트로 해부

4. [09:30~12:00] 후폭풍과 업계의 재평가
- 이 사건 이후 달라진 ${star}의 위상과 후배들에게 미친 영향력 요약`;
    },
    rival: function (star, kw) {
      return `[라이벌·평행이론 비교 기획안] 중심 인물: ${star}
■ 핵심 비교 축: ${kw}
■ 권장 러닝타임: 14~18분

1. [00:00~00:50] 데칼코마니 분할 오프닝
- 화면: 좌우 분할 화면으로 같은 출발선에서 서로 다른 길을 택한 ${star}와 라이벌의 현재 대비
- 내레이션: "같은 시대를 연 두 스타, 하지만 '${kw}' 앞에서 두 사람의 선택은 정반대였습니다."

2. [00:50~06:30] ${star}의 전략: 본질과 정면 돌파
- 위기 상황에서 ${star}가 선택한 승부수와 그로 인해 얻은 독보적 타이틀 분석

3. [06:30~12:00] 비교 대상의 전략: 확장과 변주
- 정반대의 길을 택해 또 다른 정점을 찍은 비교 대상의 결정적 터닝 포인트

4. [12:00~15:30] 시대의 아이콘이 된 공통 DNA
- 다른 궤적 끝에서 결국 정상을 차지한 두 스타의 핵심 성공 법칙 도출`;
    },
    reval: function (star, kw) {
      return `[추락과 재평가 추적 기획안] 주인공: ${star}
■ 핵심 반전 포인트: ${kw}
■ 권장 러닝타임: 15~19분

1. [00:00~00:45] 고정관념 타격 오프닝
- 내레이션: "한때 모두가 끝났다고 말했던 ${star}, 10년 뒤 대중이 다시 이 이름에 열광하는 진짜 이유."

2. [00:45~06:00] 오해와 침묵의 시간 팩트 체크
- '${kw}' 당시 언론 보도와 실제 비하인드의 간극을 객관적 자료로 재조명

3. [06:00~13:00] 보이지 않는 곳에서 갈고닦은 무기
- 공백기 동안 묵묵히 내공을 쌓아 올린 구체적 일화 및 육성 코멘트 배치

4. [13:00~17:00] 역주행과 완벽한 재평가
- 대중의 시선을 단숨에 뒤집은 결정적 장면과 울림 있는 엔딩 메시지`;
    },
    style: function (star, kw) {
      return `[스타일·아이코닉 아카이브 기획안] 주인공: ${star}
■ 핵심 미학 키워드: ${kw}
■ 권장 러닝타임: 12~15분

1. [00:00~00:40] 아이코닉 룩 몽타주
- 화면: 비트에 맞춰 빠르게 전환되는 ${star}의 레전드 레드카펫·화보 5컷
- 내레이션: "단순히 예쁜 것을 넘어 하나의 장르가 된 ${star}, '${kw}' 스타일의 비밀을 해부합니다."

2. [00:40~05:30] 시그니처 비주얼 공식 3가지
- 실루엣, 컬러 매치, 헤어·메이크업 디테일 등 대체 불가 분위기를 만드는 핵심 규칙 분석

3. [05:30~10:30] 콘셉트 진화 연대기
- 데뷔 초 이미지에서 시대의 스타일 아이콘으로 거듭난 영리한 이미지 브랜딩 과정

4. [10:30~14:00] 글로벌 트렌드 파급력
- 완판 신화와 하이엔드 브랜드가 ${star}를 선택할 수밖에 없었던 이유 정리`;
    }
  };

  var STAR_FMT_OPTS = [
    ['docu', '01. 시네마틱 인물 다큐형 (영광과 결핍의 서사 · 일대기·철학)'],
    ['behind', '02. 결정적 10분 비하인드형 (전설의 무대·사건 분석 · 명장면·사건)'],
    ['rival', '03. 라이벌·평행이론 비교형 (상반된 선택의 미학 · 두 스타 대비)'],
    ['reval', '04. 추락과 재평가 추적형 (편견을 깬 역전 드라마 · 역주행·숨은 진심)'],
    ['style', '05. 스타일·아이코닉 아카이브형 (비주얼 세계관 해부 · 무드·변천사)']
  ];

  /* ═══════════════════════════════════════════════════════════
     렌더 — 롱폼 포맷 확장
     ═══════════════════════════════════════════════════════════ */
  function tlHTML(tl) {
    return '<div class="pb-tl">' + tl.map(function (r) {
      return '<div class="pb-tlr"><span class="pb-tlt">' + e(r[0]) + '</span>'
        + '<span class="pb-tlb"><b>' + e(r[1]) + '</b><span>' + e(r[2]) + '</span></span></div>';
    }).join('') + '</div>';
  }

  function renderLongform() {
    var el = document.getElementById('pb-longform');
    if (!el) return;

    var meta = LF.meta.map(function (m) {
      return '<div><span>' + e(m[0]) + '</span><b>' + e(m[1]) + '</b></div>';
    }).join('');

    var steps = LF.steps.map(function (s) {
      return '<div class="pb-stp">'
        + '<div class="top"><span class="pb-phase">' + e(s.ph) + '</span><span class="pb-tagm">' + e(s.tag) + '</span></div>'
        + '<h3>' + e(s.h) + '</h3><p>' + e(s.d) + '</p>'
        + '<ul class="pb-alist">' + s.li.map(function (l) {
          return '<li><b>' + e(l[0]) + '</b> ' + e(l[1]) + '</li>';
        }).join('') + '</ul></div>';
    }).join('');

    var tabs = LF.arch.map(function (a, i) {
      return '<button class="pb-tab" type="button" role="tab" aria-selected="' + (i === 0 ? 'true' : 'false')
        + '" data-lf="' + i + '">' + e(a.tab) + '</button>';
    }).join('');

    var panels = LF.arch.map(function (a, i) {
      return '<div class="pb-panel' + (i === 0 ? ' on' : '') + '" data-lfp="' + i + '">'
        + '<h3>' + e(a.h) + '</h3><p class="pb-desc">' + e(a.d) + '</p>'
        + '<div class="pb-pills">' + a.tags.map(function (t) {
          return '<span class="pb-pill' + (/길이/.test(t) ? ' mint' : '') + '">' + e(t) + '</span>';
        }).join('') + '</div>'
        + tlHTML(a.tl)
        + '<div class="pb-foot2">'
        + '<div class="pb-fb"><b>BEST FOR (추천 채널)</b><p>' + e(a.best) + '</p></div>'
        + '<div class="pb-fb warn"><b>EDITING KEY (편집 포인트)</b><p>' + e(a.edit) + '</p></div>'
        + '</div></div>';
    }).join('');

    var matrix = LF.matrix.map(function (m) {
      return '<div class="pb-mxc">'
        + '<div class="pb-mxh"><span class="pb-lv">' + e(m.lv) + '</span><h4>' + e(m.v) + '</h4></div>'
        + '<div class="pb-ba">'
        + '<div class="b"><i>BEFORE · 기존 방식</i><p>' + e(m.before) + '</p></div>'
        + '<div class="b after"><i>AFTER · 변주 적용</i><p>' + e(m.after) + '</p></div>'
        + '</div></div>';
    }).join('');

    el.innerHTML = ''
      + '<div class="pb-hero">'
      + '<span class="pb-kick"><i></i>FORMAT LAB // LONG-FORM PLAYBOOK</span>'
      + '<div class="pb-secnum" style="margin-top:8px">CREATOR SYSTEM // 03 → 08 FORMAT EXPANSION</div>'
      + '<h1>템플릿 3개의 한계를 깨는<br><em>롱폼 포맷 확장 설계도</em></h1>'
      + '<p class="pb-lead">새로운 스타일은 감각으로 짜는 것이 아니라, 검증된 타 장르 영상의 시간대별 밀도와 텐션 곡선을 해체해 내 채널의 기존 골격에 이식하는 엔지니어링 과정입니다.</p>'
      + '<p class="pb-note" style="margin-top:6px">크리에이터를 위한 롱폼 포맷 확장 플레이북</p>'
      + '<div class="pb-jump"><a href="#lf-steps">① 역설계 4단계</a><a href="#lf-formats">② 확장 포맷 5선</a><a href="#lf-matrix">③ 변주 매트릭스</a><a href="#lf-builder">④ 템플릿 설계 워크시트</a></div>'
      + '<div class="pb-meta">' + meta + '</div>'
      + '</div>'

      + '<section class="pb-sec" id="lf-steps">'
      + '<div class="pb-sechd"><span class="pb-secnum">01 // REVERSE ENGINEERING</span><h2>타 장르 레퍼런스 잡도리 4단계</h2></div>'
      + '<p class="pb-secsub">무작정 따라 만들면 내 채널 톤과 충돌합니다. 아래 4단계 기준으로 레퍼런스의 ‘뼈대’만 발라내세요.</p>'
      + '<div class="pb-steps">' + steps + '</div>'
      + '</section>'

      + '<section class="pb-sec" id="lf-formats">'
      + '<div class="pb-sechd"><span class="pb-secnum">02 // 5 NEW ARCHETYPES</span><h2>바로 꺼내 쓰는 확장 롱폼 포맷 5선</h2></div>'
      + '<p class="pb-secsub">기존 3개 템플릿 외에 채널 스펙트럼을 넓혀줄 검증된 5가지 구조입니다. 탭을 눌러 타임라인 설계를 확인하세요.</p>'
      + '<div class="pb-tabs" role="tablist" aria-label="확장 롱폼 포맷">' + tabs + '</div>'
      + panels
      + '</section>'

      + '<section class="pb-sec" id="lf-matrix">'
      + '<div class="pb-sechd"><span class="pb-secnum">03 // LOW-RISK MUTATION</span><h2>기존 템플릿 3개에서 안전하게 넘어가는 변주 공식</h2></div>'
      + '<p class="pb-secsub">구독자 이탈과 제작 번아웃을 막기 위해, 현재 가진 템플릿의 어느 부품을 교체할지 난이도별로 선택하세요.</p>'
      + '<div class="pb-mx">' + matrix + '</div>'
      + '</section>'

      + '<section class="pb-sec" id="lf-builder">'
      + '<div class="pb-sechd"><span class="pb-secnum">04 // PROTOTYPE BUILDER</span><h2>신규 4번째 롱폼 템플릿 설계 워크시트</h2></div>'
      + '<p class="pb-secsub">참고한 레퍼런스와 내 채널의 변수를 아래에 입력한 뒤, 마크다운 기획안으로 복사해 노션이나 대본 시트에 바로 붙여넣으세요.</p>'
      + '<div class="pb-form">'
      +   '<div class="pb-g2">'
      +     '<div class="pb-fg"><label for="lf-name">NEW FORMAT NAME // 새로운 템플릿 이름</label>'
      +       '<input id="lf-name" type="text" autocomplete="off" placeholder="예: [템플릿 #04] 데이터 역설 추적형"></div>'
      +     '<div class="pb-fg"><label for="lf-ref">REFERENCE BENCHMARK // 참고한 타 장르 채널 &amp; 영상</label>'
      +       '<input id="lf-ref" type="text" autocomplete="off" placeholder="예: OOO 채널의 미스터리 다큐 전개 방식"></div>'
      +     '<div class="pb-fg"><label for="lf-hook">00:00 - 00:30 HOOK // 초반 30초 후킹 장치</label>'
      +       '<textarea id="lf-hook" placeholder="인사 없이 바로 던질 질문이나 선공개할 결정적 장면"></textarea></div>'
      +     '<div class="pb-fg"><label for="lf-body">BODY SEQUENCE // 본론 전개 3단계 뼈대</label>'
      +       '<textarea id="lf-body" placeholder="1막(통념 제시) → 2막(반전 데이터/변수) → 3막(핵심 해법)"></textarea></div>'
      +     '<div class="pb-fg full"><label for="lf-edit">VISUAL &amp; EDITING RULE // 시각 연출 및 편집 규칙 (기존과 달라지는 점 1가지)</label>'
      +       '<input id="lf-edit" type="text" autocomplete="off" placeholder="예: 화자 단독 샷 5초 이상 금지, 모든 근거는 실제 화면 캡처/그래프로 시각화"></div>'
      +   '</div>'
      +   '<div class="pb-btnrow">'
      +     '<button class="pb-btn pri" type="button" data-lf-act="copy">📋 기획안 클립보드 복사 (Notion용)</button>'
      +     '<button class="pb-btn" type="button" data-lf-act="reset">초기화</button>'
      +     '<span class="pb-status" data-lf-status role="status" aria-live="polite"></span>'
      +   '</div>'
      +   '<div class="pb-out"><div class="ohd"><b>생성된 기획안 (마크다운)</b></div><pre id="lf-out"></pre></div>'
      + '</div>'
      + '</section>'

      + '<div class="pb-foot">LONG-FORM ARCHITECTURE SYSTEM — DESIGNED FOR CREATOR WORKFLOW</div>';

    bindLongform(el);
  }

  /* 롱폼: 탭 · 워크시트 */
  function bindLongform(el) {
    var K = 'sg.pb.longform.v1';
    var boxes = {
      name: el.querySelector('#lf-name'), ref: el.querySelector('#lf-ref'),
      hook: el.querySelector('#lf-hook'), body: el.querySelector('#lf-body'),
      edit: el.querySelector('#lf-edit')
    };
    var out = el.querySelector('#lf-out'), status = el.querySelector('[data-lf-status]');

    var draft = loadJSON(K, {});
    Object.keys(boxes).forEach(function (k) {
      if (draft[k] && boxes[k]) boxes[k].value = draft[k];
    });

    function markdown() {
      var name = (boxes.name.value || '').trim() || '미정';
      var ref = (boxes.ref.value || '').trim() || '미정';
      var hook = (boxes.hook.value || '').trim() || '작성 필요';
      var body = (boxes.body.value || '').trim() || '작성 필요';
      var edit = (boxes.edit.value || '').trim() || '작성 필요';
      return '## 🎬 신규 롱폼 템플릿 설계서: ' + name + '\n'
        + '- **참고 레퍼런스:** ' + ref + '\n'
        + '- **편집/연출 핵심 규칙:** ' + edit + '\n\n'
        + '### 1. 초반 30초 후킹 (00:00 ~ 00:30)\n' + hook + '\n\n'
        + '### 2. 본론 전개 시퀀스\n' + body + '\n';
    }
    function refresh() {
      out.textContent = markdown();
      var d = {};
      Object.keys(boxes).forEach(function (k) { d[k] = boxes[k].value; });
      saveJSON(K, d);
    }
    refresh();

    el.addEventListener('input', function (ev) {
      if (ev.target && boxes && Object.keys(boxes).some(function (k) { return boxes[k] === ev.target; })) refresh();
    });

    el.addEventListener('click', function (ev) {
      /* 포맷 탭 */
      var tab = ev.target.closest ? ev.target.closest('[data-lf]') : null;
      if (tab) {
        var idx = tab.getAttribute('data-lf');
        Array.prototype.forEach.call(el.querySelectorAll('[data-lf]'), function (b) {
          b.setAttribute('aria-selected', b === tab ? 'true' : 'false');
        });
        Array.prototype.forEach.call(el.querySelectorAll('[data-lfp]'), function (p) {
          p.classList.toggle('on', p.getAttribute('data-lfp') === idx);
        });
        return;
      }
      var act = ev.target.closest ? ev.target.closest('[data-lf-act]') : null;
      if (!act) return;
      var what = act.getAttribute('data-lf-act');
      if (what === 'copy') {
        copyText(markdown()).then(function (ok) {
          flash(status, ok ? '✓ 기획안이 복사되었습니다. 노션이나 메모장에 붙여넣으세요.' : '복사가 막혔습니다. 아래 생성된 기획안을 길게 눌러 복사해 주세요.', !ok);
        });
      } else if (what === 'reset') {
        Object.keys(boxes).forEach(function (k) { boxes[k].value = ''; });
        refresh();
        flash(status, '워크시트를 비웠습니다.');
        boxes.name.focus();
      }
    });
  }

  /* ═══════════════════════════════════════════════════════════
     렌더 — 스타·셀럽 플레이북
     ═══════════════════════════════════════════════════════════ */
  function renderStar() {
    var el = document.getElementById('pb-star');
    if (!el) return;

    /* 01. 4단계 서사 공식 */
    var story = STAR.story.map(function (s, i) {
      return '<div class="pb-stp">'
        + '<div class="top"><span class="pb-phase">' + e(s.step) + '</span><span class="pb-tagm">' + e(s.tag) + '</span></div>'
        + '<h3>' + e(s.h) + '</h3>'
        + '<p class="pb-alt">v2 · ' + e(s.h2) + '</p>'
        + '<p>' + e(s.d) + '</p>'
        + '<ul class="pb-alist">'
        +   '<li>' + e(s.extra) + '</li>'
        +   '<li><b>v2 관점</b> · ' + e(s.d2) + '</li>'
        + '</ul></div>';
    }).join('');

    /* 02. 포맷 5선 */
    var fmtTabs = STAR.formats.map(function (f, i) {
      return '<button class="pb-tab" type="button" role="tab" aria-selected="' + (i === 0 ? 'true' : 'false')
        + '" data-st="' + i + '">' + e(f.tab) + '</button>';
    }).join('');

    var fmtPanels = STAR.formats.map(function (f, i) {
      var v2 = f.v2, v1 = f.v1;
      return '<div class="pb-panel' + (i === 0 ? ' on' : '') + '" data-stp="' + i + '">'
        + '<h3>' + e(v2.h) + '</h3><p class="pb-desc">' + e(v2.d) + '</p>'
        + '<div class="pb-pills"><span class="pb-pill mint">' + e(v2.rec) + '</span>'
        +   '<span class="pb-pill">v1 ' + e((v1.h.match(/\(([^)]+)\)/) || [, ''])[1].replace(/\s*호흡$/, '')) + '</span>'
        +   '<span class="pb-pill amber">' + e(v1.spec) + '</span></div>'
        + '<div style="margin-top:10px;font-size:10px;font-weight:900;letter-spacing:.06em;color:#8ff0bd">v2 타임라인</div>'
        + tlHTML(v2.tl)
        + '<details><summary>v1 원본 타임라인 · 연출 시크릿 열기</summary><div class="pb-dbody">'
        +   '<div style="font-size:10px;font-weight:900;letter-spacing:.06em;color:#9db4ff;margin:2px 0 6px">v1 타임라인 · ' + e(v1.h) + '</div>'
        +   tlHTML(v1.tl)
        +   '<div class="pb-fb" style="margin-top:9px"><b>🎀 연출 시크릿</b><p>' + e(v1.secret) + '</p></div>'
        + '</div></details>'
        + '</div>';
    }).join('');

    /* 03. 디테일 노하우 */
    var det = STAR.details.map(function (d) {
      var items = d.v1.map(function (t, i) {
        return '<li><b>' + (i + 1) + '.</b> ' + e(t) + '</li>';
      }).join('');
      return '<div class="pb-stp">'
        + '<div class="top">' + (d.v1.length ? '<span class="pb-tagm">v1 규칙 ' + d.v1.length + '개</span>' : '') + '<span class="pb-phase" style="background:linear-gradient(180deg,#8ab4ff,#5b8fe0);color:#04101f">v2 심화</span></div>'
        + '<h3>' + e(d.h) + '</h3>'
        + '<p style="color:#8ff0bd;font-weight:800;font-size:11.5px">' + e(d.v2h) + '</p>'
        + (items ? '<ul class="pb-alist">' + items + '</ul>' : '')
        + '<p class="pb-v2note"><b>v2 심화</b> · ' + e(d.v2) + '</p>'
        + '<p class="pb-note">' + e(d.note) + '</p>'
        + '</div>';
    }).join('');

    /* 04. 저작권 */
    var rights = STAR.rights.map(function (r) {
      return '<div class="pb-rc">'
        + '<div class="pb-rch"><h4>' + e(r.src) + '</h4>'
        +   '<span class="pb-pill amber">v1 ' + e(r.v1risk) + '</span>'
        +   '<span class="pb-pill mint">v2 ' + e(r.v2state) + '</span></div>'
        + '<p><span class="lbl v1">v1 · 실무 회피 및 안전 활용</span>' + e(r.v1) + '</p>'
        + '<p><span class="lbl v2">v2 · 안전 사용 기준</span>' + e(r.v2std) + '</p>'
        + '<p><span class="lbl v2">v2 · 위험 요소 및 회피 팁</span>' + e(r.v2tip) + '</p>'
        + '</div>';
    }).join('');

    /* 05. 생성기 + 체크리스트 */
    var opts = STAR_FMT_OPTS.map(function (o) {
      return '<option value="' + o[0] + '">' + e(o[1]) + '</option>';
    }).join('');

    var checks = STAR.checks.map(function (c, i) {
      return '<li><button class="pb-chi" type="button" role="checkbox" aria-checked="false" data-chk="' + i + '">'
        + '<span class="bx" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="#04220f" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg></span>'
        + '<span class="tx">' + e(c) + '</span></button></li>';
    }).join('');

    el.innerHTML = ''
      + '<div class="pb-hero">'
      + '<span class="pb-kick"><i></i>THE ART OF STAR STORYTELLING · STARLIGHT EDITION</span>'
      + '<div class="pb-secnum" style="margin-top:8px">STAR ARCHIVE · CELEBRITY DOCUMENTARY &amp; STORYTELLING PLAYBOOK</div>'
      + '<h1>단순 가십을 넘어,<br><em>팬과 대중을 매혹하는 스타 다큐 롱폼</em></h1>'
      + '<p class="pb-lead">기존 3가지 템플릿의 한계를 깨고 채널의 팬덤과 평균 시청 지속 시간을 폭발시키는 스타·셀럽 서사 기획, 컷 리듬 연출, 썸네일 심리학, 저작권 방어 전략까지 한 권의 웹북에 담았습니다.</p>'
      + '<p class="pb-lead">단순 나무위키 줄글 낭독에서 벗어나, 시청자가 20분 내내 눈을 떼지 못하는 매혹적인 스타·셀럽 롱폼 다큐멘터리 제작 전략과 실전 템플릿 플레이북입니다.</p>'
      + '<p class="pb-note" style="margin-top:6px">스타·셀럽 스토리텔링 &amp; 다큐 롱폼 마스터북 · 스타·셀럽 롱폼 다큐 마스터 플레이북</p>'
      + '<div class="pb-jump"><a href="#st-formats">✦ 5가지 스타 롱폼 포맷 보기</a><a href="#st-studio">✦ 대본 뼈대 바로 생성하기</a></div>'
      + '<div class="pb-meta">'
      +   '<div><span>00:30</span><b>이탈을 막는 결정적 시네마틱 후킹</b></div>'
      +   '<div><span>5 Styles</span><b>즉시 확장 가능한 스타 서사 템플릿</b></div>'
      +   '<div><span>100% Safe</span><b>노란딱지·저작권 회피 아카이브 편집법</b></div>'
      + '</div></div>'

      + '<section class="pb-sec" id="st-story">'
      + '<div class="pb-sechd"><span class="pb-secnum">CHAPTER 01 // NARRATIVE ARCHITECTURE</span><h2>조회수가 터지는 스타 다큐의 4가지 서사 공식</h2></div>'
      + '<p class="pb-secsub">나무위키식 연대기 나열은 초반 1분 안에 이탈합니다. 연대기순 나열(“몇 년도에 데뷔했고~”)은 이탈률 1순위 — 영화처럼 감정의 낙차를 설계하세요.</p>'
      + '<p class="pb-secsub">시청자가 스타의 감정에 이입하게 만드는 드라마틱 아크(Dramatic Arc) 설계법입니다. 4단계 각각에 v1의 실행 팁과 v2의 관점을 함께 넣었습니다.</p>'
      + '<div class="pb-steps">' + story + '</div>'
      + '</section>'

      + '<section class="pb-sec" id="st-formats">'
      + '<div class="pb-sechd"><span class="pb-secnum">CHAPTER 02 // FORMAT TEMPLATES</span><h2>기존 3개 템플릿을 확장하는 스타 롱폼 포맷 5선</h2></div>'
      + '<p class="pb-secsub">기존 3개 템플릿을 확장하는 5가지 스타 다큐 포맷 — 아래 탭을 눌러 각 스타일별 분 단위 타임라인과 편집 포인트를 확인하고, 현재 채널에 가장 잘 맞는 포맷을 추가해 보세요.</p>'
      + '<p class="pb-secsub">아래 탭을 클릭하면 각 포맷의 분 단위 타임라인과 핵심 연출 공식을 바로 확인할 수 있습니다. v2 최신안을 먼저 보여주고, 접이식으로 v1 원본 타임라인과 연출 시크릿을 함께 남겼습니다.</p>'
      + '<div class="pb-tabs" role="tablist" aria-label="스타 롱폼 포맷">' + fmtTabs + '</div>'
      + fmtPanels
      + '</section>'

      + '<section class="pb-sec" id="st-craft">'
      + '<div class="pb-sechd"><span class="pb-secnum">CHAPTER 03 // VISUAL &amp; SOUND CRAFT</span><h2>클릭률과 완주율을 가르는 스타 채널 디테일 노하우</h2></div>'
      + '<p class="pb-secsub">스타·셀럽 채널 전용 클릭률 &amp; 몰입도 디테일 — 좋은 대본도 클릭되지 않으면 소용없습니다. 셀럽 콘텐츠에서 검증된 패키징과 컷 편집 노하우입니다.</p>'
      + '<p class="pb-secsub">v1의 썸네일·편집 4+4 규칙과 v2의 심화 노하우를 주제별로 합쳤습니다. 현업 셀럽 다큐 채널들이 숨기는 썸네일·컷 편집·사운드 설계 비법을 항목별로 펼쳐 두었습니다.</p>'
      + '<div class="pb-steps">' + det + '</div>'
      + '</section>'

      + '<section class="pb-sec" id="st-rights">'
      + '<div class="pb-sechd"><span class="pb-secnum">CHAPTER 04 // RISK MANAGEMENT</span><h2>수익 창출을 지키는 저작권·초상권 실무 안전 수칙</h2></div>'
      + '<p class="pb-secsub">스타·셀럽 채널은 방송 클립과 사진 활용이 필수적인 만큼, 콘텐츠 ID 차단과 명예훼손 리스크를 피하는 편집 기준이 중요합니다.</p>'
      + '<p class="pb-secsub">스타·셀럽 채널의 최대 리스크인 콘텐츠 ID 차단과 노란딱지를 피하는 기준입니다.</p>'
      + '<div class="pb-risk">' + rights + '</div>'
      + '</section>'

      + '<section class="pb-sec" id="st-studio">'
      + '<div class="pb-sechd"><span class="pb-secnum">CHAPTER 05 // INTERACTIVE PRODUCTION STUDIO</span><h2>실전 스타 롱폼 대본 뼈대 생성기 &amp; 제작 체크리스트</h2></div>'
      + '<p class="pb-secsub">주인공 스타 이름과 포맷을 입력하고 버튼을 누르면, 선택한 포맷에 맞춘 4단계 타임라인 기획안이 바로 완성됩니다. 체크리스트는 이 브라우저에 저장됩니다.</p>'
      + '<p class="pb-secsub">다음 영상으로 다룰 스타와 포맷을 입력하면 바로 대본 작업에 들어갈 수 있는 뼈대 기획안을 생성해 드립니다. 위 항목을 입력하고 버튼을 누르면 선택한 포맷에 맞춘 4단계 타임라인 기획안이 아래에 완성됩니다.</p>'
      + '<div class="pb-form">'
      +   '<div class="pb-g2">'
      +     '<div class="pb-fg"><label for="st-star">주인공 스타 / 셀럽 이름</label>'
      +       '<input id="st-star" type="text" autocomplete="off" placeholder="예: 아이유"></div>'
      +     '<div class="pb-fg"><label for="st-fmt">적용할 롱폼 포맷</label>'
      +       '<select id="st-fmt">' + opts + '</select></div>'
      +     '<div class="pb-fg"><label for="st-kw">핵심 갈등 / 반전 키워드</label>'
      +       '<input id="st-kw" type="text" autocomplete="off" placeholder="예: 10년 무명 끝에 찾아온 한 곡"></div>'
      +     '<div class="pb-fg"><label for="st-hook">00:00 오프닝 후킹 장면 / 키워드 (선택)</label>'
      +       '<input id="st-hook" type="text" autocomplete="off" placeholder="예: 대상 수상 직후 무대 뒤 오열 장면"></div>'
      +     '<div class="pb-fg full"><label for="st-msg">이 영상에서 전하고 싶은 핵심 메시지 (선택, 1~2줄)</label>'
      +       '<textarea id="st-msg" placeholder="예: 남들이 포기할 때 버틴 사람이 결국 그 자리에 남는다"></textarea></div>'
      +   '</div>'
      +   '<div class="pb-btnrow">'
      +     '<button class="pb-btn pri" type="button" data-st-act="gen">✦ 맞춤 대본 타임라인 생성하기</button>'
      +     '<button class="pb-btn" type="button" data-st-act="copy">📋 클립보드에 전체 복사하기</button>'
      +     '<span class="pb-status" data-st-status role="status" aria-live="polite"></span>'
      +   '</div>'
      +   '<div class="pb-out"><div class="ohd"><b>생성된 롱폼 기획·대본 뼈대 (노션/메모장 복사 가능)</b></div><pre id="st-out"></pre></div>'
      +   '<div class="pb-chkhd"><b>✅ 제작 체크리스트</b><span class="c" data-chk-cnt>0 / ' + STAR.checks.length + '</span></div>'
      +   '<div class="pb-chk" role="group" aria-label="제작 체크리스트"><ul style="list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px">' + checks + '</ul></div>'
      + '</div>'
      + '</section>'

      + '<div class="pb-foot">STAR ARCHIVE STUDIO · STARLIGHT EDITION — CELEBRITY DOCUMENTARY LONG-FORM PLAYBOOK</div>';

    bindStar(el);
  }

  /* 스타: 탭 · 생성기 · 체크 저장 */
  function bindStar(el) {
    var KS = 'sg.pb.star.v1', KC = 'sg.pb.star.check.v1';
    var starEl = el.querySelector('#st-star'), fmtEl = el.querySelector('#st-fmt'),
        kwEl = el.querySelector('#st-kw'), hookEl = el.querySelector('#st-hook'),
        msgEl = el.querySelector('#st-msg'), out = el.querySelector('#st-out'),
        status = el.querySelector('[data-st-status]'), cntEl = el.querySelector('[data-chk-cnt]');

    var draft = loadJSON(KS, {});
    starEl.value = draft.star || '';
    fmtEl.value = STAR_TPL[draft.fmt] ? draft.fmt : 'docu';
    kwEl.value = draft.kw || '';
    hookEl.value = draft.hook || '';
    msgEl.value = draft.msg || '';

    var chk = loadJSON(KC, {});

    function build() {
      var star = (starEl.value || '').trim() || '스타';
      var kw = (kwEl.value || '').trim() || '결정적 터닝 포인트';
      var fmt = STAR_TPL[fmtEl.value] ? fmtEl.value : 'docu';
      var body = STAR_TPL[fmt](star, kw);
      var extra = ['', '— 보조 설정 (v1 워크시트)'];
      if (hookEl.value.trim()) extra.push('■ 시작 장면: ' + hookEl.value.trim());
      if (msgEl.value.trim()) extra.push('■ 핵심 메시지(엔딩): ' + msgEl.value.trim());
      extra.push('■ 오프닝 내레이션 톤: 화려한 현재 모습과 대비되는 낮고 진정성 있는 목소리로 호기심 유발');
      extra.push('■ 추천 썸네일 카피: “결국 증명해낸 이유” / “모두가 몰랐던 한마디” (8자 이내)');
      extra.push('■ 엔딩 질문: “여러분이 기억하는 ' + star + '의 가장 빛나는 순간은 언제인가요?”');
      return body + '\n' + extra.join('\n');
    }
    function refresh() {
      out.textContent = build();
      saveJSON(KS, { star: starEl.value, fmt: fmtEl.value, kw: kwEl.value, hook: hookEl.value, msg: msgEl.value });
    }
    function paintChecks() {
      var n = 0;
      Array.prototype.forEach.call(el.querySelectorAll('[data-chk]'), function (b) {
        var i = b.getAttribute('data-chk');
        var on = chk[i] === 1;
        b.setAttribute('aria-checked', on ? 'true' : 'false');
        if (on) n++;
      });
      cntEl.textContent = n + ' / ' + STAR.checks.length;
    }
    refresh();
    paintChecks();

    el.addEventListener('input', function (ev) {
      if (ev.target === fmtEl) { refresh(); return; }
      if (ev.target === starEl || ev.target === kwEl || ev.target === hookEl || ev.target === msgEl) refresh();
    });
    el.addEventListener('change', function (ev) { if (ev.target === fmtEl) refresh(); });

    el.addEventListener('click', function (ev) {
      var tab = ev.target.closest ? ev.target.closest('[data-st]') : null;
      if (tab) {
        var idx = tab.getAttribute('data-st');
        Array.prototype.forEach.call(el.querySelectorAll('[data-st]'), function (b) {
          b.setAttribute('aria-selected', b === tab ? 'true' : 'false');
        });
        Array.prototype.forEach.call(el.querySelectorAll('[data-stp]'), function (p) {
          p.classList.toggle('on', p.getAttribute('data-stp') === idx);
        });
        return;
      }
      var cbtn = ev.target.closest ? ev.target.closest('[data-chk]') : null;
      if (cbtn) {
        var i = cbtn.getAttribute('data-chk');
        if (chk[i] === 1) { delete chk[i]; } else { chk[i] = 1; }
        saveJSON(KC, chk);
        paintChecks();
        return;
      }
      var act = ev.target.closest ? ev.target.closest('[data-st-act]') : null;
      if (!act) return;
      var what = act.getAttribute('data-st-act');
      if (what === 'gen') {
        refresh();
        flash(status, '✓ 대본 뼈대를 생성했습니다.');
        try { out.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } catch (err) {}
      } else if (what === 'copy') {
        var txt = build();
        out.textContent = txt;
        copyText(txt).then(function (ok) {
          flash(status, ok ? '✓ 복사되었습니다! 노션이나 메모장에 붙여넣으세요.' : '복사가 막혔습니다. 생성된 기획안을 길게 눌러 복사해 주세요.', !ok);
        });
      }
    });
  }

  /* ═══════════════════════════════════════════════════════════
     탭 전환 연결 (index.html 필터 칩 → 전용 뷰)
     ═══════════════════════════════════════════════════════════ */
  var VIEWS = {
    'playbook-longform': 'pb-longform',
    'playbook-star': 'pb-star'
  };

  function onTab(cat) {
    var hero = document.getElementById('hero');
    var cards = document.getElementById('cards');
    var isPb = Object.prototype.hasOwnProperty.call(VIEWS, cat);

    if (hero) hero.style.display = isPb ? 'none' : '';
    if (cards) cards.style.display = isPb ? 'none' : '';
    if (document.body) document.body.classList.toggle('pb-mode', isPb);

    Object.keys(VIEWS).forEach(function (key) {
      var v = document.getElementById(VIEWS[key]);
      if (v) v.hidden = (key !== cat);
    });

    try {
      if (isPb) {
        history.replaceState(null, '', '#' + (cat === 'playbook-longform' ? 'longform' : 'star'));
      } else if (location.hash === '#longform' || location.hash === '#star') {
        history.replaceState(null, '', location.pathname + location.search);
      }
    } catch (err) {}

    if (isPb) { try { window.scrollTo({ top: 0, behavior: 'auto' }); } catch (err2) { window.scrollTo(0, 0); } }
  }

  function init() {
    renderLongform();
    renderStar();
    /* 딥링크: strategy/#longform · strategy/#star */
    var map = { '#longform': 'playbook-longform', '#star': 'playbook-star' };
    var cat = map[location.hash];
    if (cat) {
      var chip = document.querySelector('.f[data-cat="' + cat + '"]');
      if (chip) chip.click();
    }
  }

  window.SGPlaybooks = { onTab: onTab, init: init };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
