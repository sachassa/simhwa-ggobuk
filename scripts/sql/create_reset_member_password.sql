-- ============================================================================
-- reset_member_password — 톡방 회원 비밀번호 초기화 (2026-12-04 구축)
-- Supabase 프로젝트: agczesagavcymeojfbtg (simhwa-ggobuk)
-- 실행 위치: Supabase SQL Editor (한 번 실행하면 함수가 갱신된다 — 재실행 안전)
--
-- 입력: p_nick(톡방 닉네임) · p_username(아이디) · p_new_password(새 비밀번호)
-- 검증: allowed_members 의 nickname(소문자·앞뒤 공백 정규화 — check_member_nickname 과 동일 규칙)
--       으로 claimed_by(auth.users.id)를 찾고,
--       auth.users.email = lower(trim(p_username)) || '@simhwa.local' 이 일치해야 한다.
-- 동작: auth.users.encrypted_password 를 bcrypt(extensions.crypt)로 즉시 교체.
--       → 새 비밀번호로 곧바로 로그인 가능(토큰 재발급 필요 없음).
-- 보안: security definer + search_path 고정, anon·authenticated 실행 허용.
--       어느 값이 틀렸는지는 알려주지 않고 동일 문구로 응답(브루트포스 힌트 차단).
-- ============================================================================

create or replace function public.reset_member_password(
  p_nick text,
  p_username text,
  p_new_password text
) returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_nick  text := lower(trim(coalesce(p_nick, '')));
  v_user  text := lower(trim(coalesce(p_username, '')));
  v_pw    text := coalesce(p_new_password, '');
  v_uid   uuid;
  v_email text;
begin
  if v_nick = '' or v_user = '' then
    return jsonb_build_object('ok', false, 'reason', 'missing',
      'message', '톡방 닉네임과 아이디를 모두 입력해 주세요.');
  end if;

  if char_length(v_pw) < 6 then
    return jsonb_build_object('ok', false, 'reason', 'weak_password',
      'message', '새 비밀번호는 6자 이상이어야 합니다.');
  end if;

  if octet_length(v_pw) > 72 then
    return jsonb_build_object('ok', false, 'reason', 'password_too_long',
      'message', '새 비밀번호가 너무 깁니다. 72바이트(영문 72자) 이하로 입력해 주세요.');
  end if;

  -- 1) 톡방 닉네임 → 가입에 사용된 auth.users.id
  select m.claimed_by
    into v_uid
    from public.allowed_members m
   where lower(trim(m.nickname)) = v_nick
     and m.claimed_by is not null
   limit 1;

  -- 2) 그 계정의 아이디가 입력값과 같은지
  if v_uid is not null then
    select u.email into v_email from auth.users u where u.id = v_uid;
  end if;

  if v_uid is null
     or v_email is null
     or lower(v_email) <> (v_user || '@simhwa.local') then
    return jsonb_build_object('ok', false, 'reason', 'not_member',
      'message', '톡방 닉네임 또는 아이디가 일치하지 않습니다. 아이디까지 잊으셨다면 톡방장에게 문의해 주세요.');
  end if;

  -- 3) bcrypt 해시로 교체 (pgcrypto 는 Supabase 에서 extensions 스키마에 있다)
  update auth.users
     set encrypted_password = extensions.crypt(v_pw, extensions.gen_salt('bf')),
         updated_at = now()
   where id = v_uid;

  return jsonb_build_object('ok', true, 'username', v_user);
end;
$$;

revoke all on function public.reset_member_password(text, text, text) from public;
grant execute on function public.reset_member_password(text, text, text) to anon, authenticated;

-- 확인용
-- select public.reset_member_password('없는닉네임', 'nobody', '123456');  -- not_member
-- select proname, prosecdef, pg_get_function_identity_arguments(oid)
--   from pg_proc where proname = 'reset_member_password';
