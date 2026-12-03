-- daily_rankings : 심화꼬북 날짜별·탭별 순위 기록 전용 테이블
-- 2026-12-04 실제 수동 실행본(대시보드 SQL Editor에서 실행 → Success). 이미 있으면 아무 것도 하지 않는다.
-- 적재는 scripts/save_daily_rankings.py 가 한다(PostgREST upsert, on_conflict=report_date,tab,video_id).

create table if not exists public.daily_rankings (
  report_date   date        not null,
  tab           text        not null,   -- dash | tab1 | new5 | vph | monster
  rank          int         not null,
  video_id      text        not null,
  channel_name  text,
  title         text,
  category      text,
  views         bigint,
  ratio         numeric,                -- 배수 = 이 영상 조회수 / 채널 평소 조회수
  vph           numeric,                -- 총 조회수 / 업로드 후 경과시간
  duration_sec  int,
  is_domestic   boolean,
  joined_at     date,
  uploaded_at   date,
  rank_diff     int,                    -- 전일 순위 - 오늘 순위 (양수=상승). NEW/재진입은 null
  status        text,                   -- NEW | REENTRY | UP | DOWN | SAME
  updated_at    timestamptz not null default now(),
  primary key (report_date, tab, video_id)
);

-- 영상 하나의 날짜별 순위 이력을 볼 때 쓴다.
create index if not exists dr_video on public.daily_rankings (video_id);

-- 대시보드에서 만든 테이블은 service_role 권한이 자동으로 붙지 않는다. 없으면 스크립트가 403(42501)으로 막힌다.
grant all on public.daily_rankings to service_role;

-- RLS는 켜 두고 정책은 두지 않는다(publishable 키로는 읽기·쓰기 모두 불가, service_role은 RLS 우회).
-- 화면에서 publishable 키로 읽어야 하면 아래 두 줄을 실행한다.
-- alter table public.daily_rankings enable row level security;
-- create policy "daily_rankings read" on public.daily_rankings for select to anon, authenticated using (true);

comment on table public.daily_rankings is '심화꼬북 날짜별·탭별 순위 스냅샷. 순위는 탭 안에서 배수(ratio) 내림차순, vph 탭만 vph 내림차순, 동률은 조회수 내림차순.';
