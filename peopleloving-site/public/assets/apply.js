// 상담 신청 폼: /api/apply 로 전송 (Cloudflare Pages Function)
(function () {
  var f = document.getElementById('apply'), out = document.getElementById('result');
  if (!f) return;
  f.addEventListener('submit', async function (e) {
    e.preventDefault();
    if (!f.reportValidity()) return;
    var data = Object.fromEntries(new FormData(f).entries());
    out.textContent = '보내는 중입니다…';
    try {
      var r = await fetch('/api/apply', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
      var j = await r.json().catch(function () { return {}; });
      if (r.ok && j.ok) { out.textContent = '신청이 접수되었습니다. 영업일 기준 1–2일 안에 연락드리겠습니다.'; f.reset(); if (window.turnstile) turnstile.reset(); }
      else out.textContent = j.error || '접수하지 못했습니다. 02-566-9184 또는 카카오톡으로 문의해 주세요.';
    } catch (err) {
      out.textContent = '서버에 연결하지 못했습니다(샘플 미리보기에서는 전송되지 않습니다). 02-566-9184로 문의해 주세요.';
    }
  });
})();
