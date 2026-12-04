-- bookmark_plans : 📝 보관함 영상별 '기획·대본' 작성 내역
-- 2026-12-04 Supabase SQL Editor 에서 실행 (project agczesagavcymeojfbtg). 재실행 안전(if not exists / drop policy).
--
-- 구조
--   · 계정(user_id) + 영상(vid) + 종류(plan_type) 한 조합에 1건. 같은 조합을 다시 저장하면 덮어쓴다(upsert).
--   · plan_type
--       longform  🎬 롱폼 포맷 확장 워크시트 (입력 f_name·f_ref·f_hook·f_body·f_edit / 출력 마크다운 설계서)
--       star      🌟 스타·셀럽 대본 생성기 (입력 starName·format·coreKeyword·hookScene·coreMessage / 출력 4단계 타임라인)
--   · title     보관함 카드에 보여줄 한 줄 요약 (템플릿 이름 / 주인공 스타명 + 포맷)
--   · inputs    화면 입력값 원본(jsonb) — 다시 열어 수정할 때 그대로 복원한다.
--   · output_text 생성 결과 전문 — 복사·미리보기용.
--   · 로그인 전(localStorage)에 만든 기획은 로그인할 때 프론트가 이 표로 올린다(최신 updated_at 우선).
--
-- 권한
--   · RLS 켜고 정책은 '본인 행만' 하나. auth.uid() = user_id 로 SELECT/INSERT/UPDATE/DELETE 전부 제한.
--   · anon(비로그인)은 정책이 없어 아무 행도 읽거나 쓸 수 없다. service_role 은 전체 허용.
--
-- 프론트 연결 (index.html, 2026-12-04)
--   · 조회  GET    /rest/v1/bookmark_plans?select=*&user_id=eq.{uid}
--   · 저장  POST   /rest/v1/bookmark_plans?on_conflict=user_id,vid,plan_type   (Prefer: resolution=merge-duplicates)
--   · 삭제  DELETE /rest/v1/bookmark_plans?vid=eq.{vid}&plan_type=eq.{type}&user_id=eq.{uid}

create extension if not exists pgcrypto;

create table if not exists public.bookmark_plans (
  id          uuid        primary key default gen_random_uuid(),
  user_id     uuid        not null references auth.users(id) on delete cascade,
  vid         text        not null,                              -- 유튜브 영상 ID (bookmarks.vid 와 같은 값)
  plan_type   text        not null check (plan_type in ('longform', 'star')),
  title       text                 default '',                   -- 카드 요약: 템플릿명 / 주인공 스타명
  inputs      jsonb       not null default '{}'::jsonb,          -- 화면 입력값 원본
  output_text text        not null default '',                   -- 생성 결과 전문
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  unique (user_id, vid, plan_type)
);

-- 보관함 한 화면에서 본인 기획을 영상별로 모아 읽는다
create index if not exists bookmark_plans_user_vid on public.bookmark_plans (user_id, vid);

-- RLS: 본인 계정 행만
alter table public.bookmark_plans enable row level security;
drop policy if exists bookmark_plans_own on public.bookmark_plans;
create policy bookmark_plans_own on public.bookmark_plans
  for all to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);

grant select, insert, update, delete on public.bookmark_plans to authenticated;
grant all on public.bookmark_plans to service_role;

-- updated_at 자동 갱신 (앱이 값을 안 보내도 마지막 수정 시각이 남는다)
create or replace function public.touch_bookmark_plans()
returns trigger language plpgsql as $$
begin
  new.updated_at = now();
  return new;
end $$;

drop trigger if exists bookmark_plans_touch on public.bookmark_plans;
create trigger bookmark_plans_touch
  before update on public.bookmark_plans
  for each row execute function public.touch_bookmark_plans();

comment on table  public.bookmark_plans is '심화꼬북 📝 보관함 영상별 기획·대본 작성 내역. 계정(user_id)·영상(vid)·종류(plan_type) 한 조합에 1건, upsert 로 덮어쓴다. RLS 로 본인 행만 접근.';
comment on column public.bookmark_plans.plan_type   is 'longform(🎬 롱폼 포맷 확장) | star(🌟 스타·셀럽 대본)';
comment on column public.bookmark_plans.inputs      is '워크시트 입력값 원본 jsonb — 팝업을 다시 열 때 복원용';
comment on column public.bookmark_plans.output_text is '생성 결과 전문(마크다운/타임라인 텍스트) — 미리보기·복사용';
