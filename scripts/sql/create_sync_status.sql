-- sync_status: 파이썬 DB 갱신 시각(하트비트) 테이블 — 1회 실행용 (2026-12-04 구축 완료)
-- Supabase Dashboard > SQL Editor 에 붙여 넣고 Run. index.html 상단 `🔄 DB 갱신` 배지가 이 표를 읽는다.
--
--   · 쓰기: scripts/db_heartbeat.py 의 beat()  (secret key = service_role)
--   · 읽기: index.html (publishable 키, RLS 정책으로 SELECT 만 허용)

create table if not exists public.sync_status (
  id              text primary key,          -- 스크립트명 (crawl_pool / track_72h / api_precollect / save_daily_rankings / daily_reports)
  source          text,                      -- 같은 값(사람이 읽는 출처명)
  last_updated_at timestamptz not null default now(),  -- 마지막 실행 완료 시각 (UTC 저장, 화면에서 KST 변환)
  detail          jsonb                      -- {"status":"ok","at_kst":"2026-12-04 00:27:51","rows":260, ...}
);

alter table public.sync_status enable row level security;

drop policy if exists "sync_status_public_read" on public.sync_status;
create policy "sync_status_public_read" on public.sync_status
  for select to anon, authenticated using (true);

grant select on public.sync_status to anon, authenticated;
grant all    on public.sync_status to service_role;
