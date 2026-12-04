-- strategies : 🧭 전략 화면(strategy/)의 전략 카드 · 플레이북을 카테고리별로 구분해 저장하는 테이블
-- 2026-12-04 Supabase SQL Editor 에서 실행 (project agczesagavcymeojfbtg).
-- 적재: scripts/sync_strategies.py  (PostgREST upsert, on_conflict=id)
-- 읽기: strategy/index.html 이 publishable 키로 백그라운드 조회 → 내장 데이터와 같은 화면 모델로 렌더.
--
-- category 값
--   bang               방구석 크리에이터 (a1~a17)
--   rule               실전 판독 기준 (b1~b2)
--   global             해외 크리에이터 (g1~g6)
--   playbook_longform  롱폼 포맷 확장 플레이북 (pb_longform)
--   playbook_star      스타·셀럽 플레이북 (pb_star)
-- 카테고리가 늘어나도 막히지 않도록 CHECK 제약은 두지 않는다. 값은 sync_strategies.py 가 검사한다.

create table if not exists public.strategies (
  id             text primary key,                 -- a1~a17 / b1~b2 / g1~g6 / pb_longform / pb_star
  category       text        not null,             -- bang | rule | global | playbook_longform | playbook_star
  category_label text        not null,             -- 화면에 보이는 카테고리 이름 (예: 방구석 크리에이터)
  sort_order     int         not null,             -- 화면 노출 순서 (1부터)
  title          text        not null,
  subtitle       text,
  video_id       text,                             -- 유튜브 영상 ID (없으면 null)
  video_url      text,                             -- 원본/바로가기 URL
  payload        jsonb       not null default '{}'::jsonb,  -- 배지·요약 kv·체크리스트 ck·플레이북 전체 데이터
  updated_at     timestamptz not null default now()
);

-- 카테고리 탭 안의 노출 순서 조회용
create index if not exists strategies_cat_order on public.strategies (category, sort_order);

-- 공개 읽기(화면), 쓰기는 service_role 만.
alter table public.strategies enable row level security;
drop policy if exists "strategies_public_read" on public.strategies;
create policy "strategies_public_read" on public.strategies
  for select to anon, authenticated using (true);

grant select on public.strategies to anon, authenticated;
grant all    on public.strategies to service_role;

comment on table public.strategies is '심화꼬북 🧭 전략 화면 데이터. 전략 카드(a/b/g)와 플레이북(pb_*)을 category 로 구분한다. 원본은 repository 의 strategy/index.html·strategy/playbooks.js 이고, sync_strategies.py 가 멱등 upsert 로 맞춘다.';
comment on column public.strategies.payload is '카드: {catCls, badges[], kv[][], ck[], linkLabel} / 플레이북: playbooks.js 의 해당 플레이북 데이터 전체';
