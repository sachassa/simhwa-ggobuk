-- unboxing_channels : 🎁 대리깡·랜덤박스 탭의 한국 채널 목록 + 자동 분류 결과
-- 2026-12-18 작성 (project agczesagavcymeojfbtg). Supabase SQL Editor 에서 1회 실행하면 된다.
-- 적재: scripts/sync_unboxing_channels.py  (PostgREST upsert, on_conflict=cid)
-- 원본: data/unboxing_channels.json 과 1:1 (필드 이름만 snake_case 로 맞췄고 설명 컬럼은 desc 가 예약어라 description)
--
-- 분류 값
--   cat  : TCG-포켓몬 | TCG-원피스 | TCG-기타 | 스포츠카드 | 아트토이 | 이치방쿠지 | K-POP |
--          애니굿즈 | 레고프라모델 | 스쿱자연물 | 뷰티문구 | 레트로미스터리 | 이색뽑기 | 패션럭키백
--   type : 오리파 | 랜덤박스 | 브레이크 | 쿠지 | 뽑기·가챠 | 언박싱·개봉
--   form : 판매·대행형 | 개봉·콘텐츠형
--   items: 포켓몬·원피스·라부부·이치방쿠지·산리오·진주·조개 등 세부 품목 (text[])
-- 값이 늘어나도 막히지 않도록 CHECK 제약은 두지 않는다. 값 검사는 적재 스크립트가 한다.

create table if not exists public.unboxing_channels (
  cid          text primary key,                 -- YouTube 채널 ID (UC...)
  name         text        not null,             -- 채널 이름
  name_prev    text,                             -- 이름이 바뀐 경우 이전 이름
  handle       text,                             -- @핸들
  url          text        not null,             -- https://www.youtube.com/channel/{cid}
  cat          text,                             -- 장르 (14종)
  catfull      text,                             -- 장르 설명
  country      text        default 'KR',
  country_name text        default '국내',
  subs         bigint,                           -- 구독자 (null = 비공개)
  subs_t       text,                             -- 화면 표기 (예: 5.5천)
  videos       int,                              -- 총 영상 수
  type         text,                             -- 유형 6종
  form         text,                              -- 판매·대행형 / 개봉·콘텐츠형
  live         boolean     not null default false, -- 적재 시점 라이브 중
  live90       int         not null default 0,   -- 최근 90일 라이브 횟수
  last_live    date,                             -- 마지막 라이브 날짜
  last_upload  date,                             -- 마지막 업로드 날짜
  next_live    text,                             -- 예정 라이브
  items        text[]      not null default '{}', -- 세부 품목 태그
  links        text[]      not null default '{}', -- 판매·문의 링크
  cnote        text,                             -- 링크가 없을 때 대신 보여줄 문구
  description  text,                             -- 카드에 보이는 한두 문장 설명
  title        text,                             -- 최근 라이브·영상 제목
  vid          text,                             -- 그 영상 ID
  created      date,                             -- 채널 개설일
  tier         text,                             -- A = 라이브 실측, B = 업로드만
  surveyed     date        not null default current_date,  -- 실측 기준일
  updated_at   timestamptz not null default now()
);

create index if not exists unboxing_channels_cat   on public.unboxing_channels (cat);
create index if not exists unboxing_channels_type  on public.unboxing_channels (type);
create index if not exists unboxing_channels_live  on public.unboxing_channels (live) where live;
create index if not exists unboxing_channels_subs  on public.unboxing_channels (subs desc nulls last);

-- 공개 읽기(화면·통계), 쓰기는 service_role 만.
alter table public.unboxing_channels enable row level security;

drop policy if exists unboxing_channels_public_read on public.unboxing_channels;
create policy unboxing_channels_public_read on public.unboxing_channels
  for select to anon, authenticated using (true);

grant select on public.unboxing_channels to anon, authenticated;
grant all    on public.unboxing_channels to service_role;

-- 확인용
-- select count(*)                                               from public.unboxing_channels;
-- select cat, count(*) from public.unboxing_channels group by 1 order by 2 desc;
-- select type, count(*) from public.unboxing_channels group by 1 order by 2 desc;
