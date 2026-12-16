// POST /api/apply — 상담 신청 저장 (Cloudflare Pages Function + D1)
// 바인딩: D1 데이터베이스 → DB, 비밀값 → TURNSTILE_SECRET
const MAX = { name: 40, phone: 20, email: 80, grade: 40, program: 40, when: 40, message: 2000 };
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json; charset=utf-8' } });

export async function onRequestPost({ request, env }) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: '잘못된 요청입니다.' }, 400); }

  // 1) 스팸 차단: Turnstile 검증
  const ts = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: d['cf-turnstile-response'] || '', remoteip: request.headers.get('CF-Connecting-IP') || '' }),
  }).then(r => r.json()).catch(() => ({ success: false }));
  if (!ts.success) return json({ ok: false, error: '자동 입력 방지 확인에 실패했습니다. 다시 시도해 주세요.' }, 403);

  // 2) 입력 검증 (길이 제한, 필수값, 동의)
  const v = {};
  for (const k in MAX) v[k] = String(d[k] ?? '').trim().slice(0, MAX[k]);
  if (!v.name || !v.phone || !v.program) return json({ ok: false, error: '이름, 연락처, 관심 과정을 입력해 주세요.' }, 400);
  if (!/^[0-9+\-\s()]{8,20}$/.test(v.phone)) return json({ ok: false, error: '연락처 형식을 확인해 주세요.' }, 400);
  if (v.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email)) return json({ ok: false, error: '이메일 형식을 확인해 주세요.' }, 400);
  if (d.agree !== 'on') return json({ ok: false, error: '개인정보 수집·이용에 동의해 주세요.' }, 400);

  // 3) 저장 (바인딩된 파라미터만 사용 → SQL 인젝션 없음)
  await env.DB.prepare(
    'INSERT INTO applications (name, phone, email, grade, program, desired_when, message, created_at) VALUES (?,?,?,?,?,?,?,datetime("now"))'
  ).bind(v.name, v.phone, v.email, v.grade, v.program, v.when, v.message).run();

  // (선택) 알림: env.NOTIFY_WEBHOOK 이 있으면 이름·과정만 전송 (연락처는 보내지 않음)
  if (env.NOTIFY_WEBHOOK) await fetch(env.NOTIFY_WEBHOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text: `새 상담 신청: ${v.name} / ${v.program}` }) }).catch(() => {});
  return json({ ok: true });
}
export const onRequest = () => json({ ok: false, error: 'POST only' }, 405);
