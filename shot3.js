const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + e.message));
  await p.goto('file:///home/user/bcourse/index.html');
  const n = await p.evaluate(() => slides.length);
  // 키 하나로 전 단계 진행하며 각 장의 최종 상태 캡처
  await p.evaluate(() => go(2));
  let shots = 0, lastIdx = 2;
  await p.waitForTimeout(2500);
  for (let k = 0; k < 140; k++) {
    const before = await p.evaluate(() => i);
    const pending = await p.evaluate(() => [...slides[i].querySelectorAll('.b')].some(x => !x.classList.contains('in')));
    if (!pending) { await p.waitForTimeout(900); await p.screenshot({ path: `shots3/s${String(before).padStart(2, '0')}.png` }); shots++; }
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(pending ? 700 : 2400);
    const after = await p.evaluate(() => i);
    if (after === n - 1 && before === n - 1) break;
  }
  const over = await p.evaluate(() => { const out = []; slides.forEach((s, k) => { go(k); s.querySelectorAll('*').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'hidden' && e.clientWidth > 0 && !e.closest('#s-op')) out.push(k + ':' + e.className + ':' + e.textContent.slice(0, 20)); }); }); return out; });
  console.log('slides', n, 'shots', shots, 'overflow', over, 'errors', errs);
  await b.close();
})();
