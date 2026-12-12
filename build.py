import re
S='src/'
ad_css=open(S+'ad_css.txt').read()
ad_html=open(S+'ad_html.txt').read()
js_old=open(S+'js_old.txt').read()

css = r'''
:root{--bg:#050608;--panel:#12151C;--line:#262B36;--tx:#F4F5F7;--dim:#8A93A5;--ac:#C8FF4D;--warn:#FF5266}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#000;overflow:hidden}
body{font-family:"Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans CJK KR","Noto Sans KR",sans-serif;color:var(--tx);word-break:keep-all;-webkit-font-smoothing:antialiased}
#viewport{position:fixed;inset:0;overflow:hidden}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center;background:var(--bg);overflow:hidden}
.slide{position:absolute;inset:0;padding:0 140px;opacity:0;visibility:hidden;transition:opacity .35s;display:flex;flex-direction:column;justify-content:center}
.slide.on{opacity:1;visibility:visible}
.k{position:absolute;left:140px;top:84px;font-size:28px;font-weight:700;letter-spacing:.08em;color:var(--dim)}
.src{position:absolute;left:140px;bottom:56px;font-size:22px;color:#565E6E}
#hud{position:absolute;right:140px;bottom:52px;font-size:22px;color:#565E6E;font-variant-numeric:tabular-nums;z-index:5}
#bar{position:absolute;left:0;bottom:0;height:5px;background:var(--ac);transition:width .35s;z-index:5}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
button:focus-visible{outline:4px solid #fff;outline-offset:4px}
.ac{color:var(--ac)}.dm{color:var(--dim)}
.rv{opacity:0;transform:translateY(30px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
.b{opacity:0;transform:translateY(40px) scale(.96);transition:opacity .55s cubic-bezier(.2,.7,.2,1),transform .55s cubic-bezier(.2,.7,.2,1)}
.b.in{opacity:1;transform:none}
.giant{font-size:360px;font-weight:900;letter-spacing:-.05em;line-height:.95}
.huge{font-size:220px;font-weight:900;letter-spacing:-.04em;line-height:1}
.big{font-size:132px;font-weight:900;letter-spacing:-.03em;line-height:1.1}
.line{font-size:88px;font-weight:800;letter-spacing:-.02em;line-height:1.2}
.sub{font-size:46px;font-weight:600;color:var(--dim);line-height:1.35}
.center{align-items:center;text-align:center}
.num{font-variant-numeric:tabular-nums}
.gap1{margin-top:28px}.gap2{margin-top:56px}
.strike{position:relative;display:inline-block;color:var(--dim)}
.strike::after{content:"";position:absolute;left:-2%;right:-2%;top:52%;height:.09em;background:var(--warn);transform:scaleX(0);transform-origin:left;transition:transform .5s .2s}
.strike.in::after,.b.in .strike::after{transform:scaleX(1)}

/* 시작 */
#s-start .k{color:var(--ac)}
#s-start .giant span{color:var(--ac)}
#startBtn{margin-top:70px;height:112px;padding:0 56px;border-radius:56px;background:var(--ac);color:#0A0D14;font-size:42px;font-weight:800;align-self:flex-start}
#s-start .keys{margin-top:40px;font-size:26px;color:#565E6E}
.cta{height:170px;padding:0 130px;border-radius:85px;background:var(--ac);color:#0A0D14;font-size:92px;font-weight:900;display:flex;align-items:center;transition:transform .15s,box-shadow .3s;box-shadow:0 0 0 0 rgba(200,255,77,.5)}
.cta.press{transform:scale(.93);box-shadow:0 0 0 60px rgba(200,255,77,0)}
'''+ad_css+r'''
/* 어디를 가도 */
.where{display:grid;grid-template-columns:1fr 1fr;gap:0 80px;width:100%}
.where div{font-size:84px;font-weight:900;letter-spacing:-.02em;line-height:1.5;color:#2A3040;transition:color .4s}
.where div.in{color:var(--tx)}
.where div small{font-size:30px;font-weight:600;color:var(--dim);margin-left:22px;opacity:0;transition:opacity .4s}
.where div.in small{opacity:1}

/* 동심원 */
.rings{position:relative;width:820px;height:820px;flex:none}
.ring{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%) scale(0);transition:transform .9s cubic-bezier(.2,.8,.2,1);display:flex;align-items:flex-start;justify-content:center;padding-top:36px;font-size:40px;font-weight:800}
.ring.in{transform:translate(-50%,-50%) scale(1)}
.r1{width:300px;height:300px;background:#2A3040;color:var(--dim);align-items:center;padding:0}
.r2{width:560px;height:560px;background:#1B2030;color:var(--tx)}
.r3{width:820px;height:820px;background:var(--ac);color:#0A0D14;font-size:52px}
.ringtxt{margin-left:90px;flex:1}

/* 학점 */
.credits{width:100%;display:grid;gap:30px}
.cr{display:grid;grid-template-columns:420px 1fr 240px;align-items:center;gap:40px}
.cr span{font-size:46px;font-weight:800}
.cr i{display:block;height:64px;border-radius:32px;background:#2A3040;width:0;transition:width 1.1s cubic-bezier(.2,.8,.2,1)}
.cr.in i{width:var(--w)}
.cr.hi i{background:var(--ac)}.cr.hi span,.cr.hi em{color:var(--ac)}
.cr em{font-style:normal;font-size:120px;font-weight:900;text-align:right;font-variant-numeric:tabular-nums;letter-spacing:-.04em}

/* 엑셀 */
.sheet{width:1180px;border-radius:24px;overflow:hidden;border:2px solid var(--line);background:#0F1420}
.sheet .fx{display:flex;align-items:center;gap:20px;height:84px;padding:0 30px;background:#182033;font-size:36px;font-weight:700;font-family:ui-monospace,Menlo,Consolas,monospace}
.sheet .fx b{color:var(--ac);font-style:italic}
.sheet .rw{display:grid;grid-template-columns:80px 240px 240px 1fr;height:96px;border-top:2px solid var(--line);align-items:center;font-size:42px;font-weight:600}
.sheet .rw>div{padding:0 26px}
.sheet .rw .n{color:#565E6E;font-size:28px;text-align:center;padding:0}
.sheet .rw .v{text-align:right;font-variant-numeric:tabular-nums}
.sheet .rw .g i{display:block;height:38px;border-radius:10px;background:var(--ac);width:0;transition:width .9s cubic-bezier(.2,.8,.2,1)}
.sheet .rw.t{background:#141B2B;font-weight:900}
.sheet .rw.t .v{color:var(--ac);font-size:56px}
.tools{display:flex;gap:24px;margin-top:50px}
.chip{display:inline-flex;align-items:center;height:76px;padding:0 36px;border-radius:38px;border:2px solid var(--ac);font-size:38px;font-weight:700;color:var(--ac)}

/* 절반 길 */
.path{display:flex;gap:26px;margin-top:60px}
.path i{width:134px;height:134px;border-radius:50%;background:#1B2030;border:4px solid #2A3040;transition:all .35s}
.path i.lit{background:var(--ac);border-color:var(--ac);box-shadow:0 0 50px rgba(200,255,77,.4)}

/* 하·중·상 */
.tiers{width:100%;display:grid;gap:14px}
.tr{display:grid;grid-template-columns:260px 1fr;align-items:center;transition:all .5s cubic-bezier(.2,.8,.2,1);transform-origin:left center;opacity:.25}
.tr .lv{font-size:40px;font-weight:800;color:var(--dim)}
.tr .mean{font-size:120px;font-weight:900;letter-spacing:-.03em;line-height:1.05}
.tr .say{font-size:40px;font-weight:600;color:var(--ac);margin-top:10px;max-height:0;overflow:hidden;opacity:0;transition:all .5s}
.tr.in{opacity:1}
.tr.in .say{max-height:120px;opacity:1}
.tr.in .lv{color:var(--ac)}
.tiers.focus .tr{opacity:.18}
.tiers.focus .tr.now{opacity:1;transform:scale(1.06)}

/* A vs B */
.ab{display:grid;grid-template-columns:1fr 1fr;gap:60px;width:100%}
.ab>div{border-radius:36px;padding:60px 64px;min-height:520px;display:flex;flex-direction:column;justify-content:center}
.ab .a{background:var(--panel);border:2px solid var(--line)}
.ab .bb{background:var(--ac);color:#0A0D14}
.ab h3{font-size:60px;font-weight:900;margin-bottom:34px}
.ab p{font-size:48px;font-weight:700;line-height:1.5}
.ab .bb p{color:#1A2208}
.ab .plus{margin-top:30px;font-size:60px;font-weight:900;border-top:3px solid rgba(0,0,0,.25);padding-top:26px}
.ab .a .plus{border-top-color:var(--line);color:var(--dim);font-size:48px;font-weight:600}

/* 로드맵 */
.rm{width:100%;display:grid;gap:34px}
.rm .row{display:grid;grid-template-columns:280px 1fr;align-items:center}
.rm .lab{font-size:44px;font-weight:800}
.rm .ch{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.rm .ch i{font-style:normal;font-size:40px;color:var(--dim)}
.rm .bx{height:110px;border-radius:20px;background:var(--panel);border:2px solid var(--line);padding:0 34px;display:flex;align-items:center;font-size:38px;font-weight:800;white-space:nowrap}
.rm .bx.g{background:var(--ac);border-color:var(--ac);color:#0A0D14}
.rm .bx.dash{border-style:dashed;color:var(--dim)}

/* 자세한 안내 */
.tl{width:100%;display:grid;grid-template-columns:repeat(6,1fr);gap:18px}
.tl .col{background:var(--panel);border:2px solid var(--line);border-radius:24px;padding:26px 16px;min-height:560px}
.tl .col.b.in{border-color:#3a4356}
.tl .when{font-size:32px;font-weight:900;letter-spacing:-.02em}
.tl .mo{font-size:24px;color:var(--dim);margin:4px 0 22px}
.tl .it{min-height:84px;border-radius:16px;background:#1a2030;border:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:25px;font-weight:800;margin-bottom:12px;white-space:nowrap;padding:8px 6px}
.tl .it small{display:block;font-size:17px;font-weight:600;color:var(--dim);margin-top:4px}
.tl .it.g small{color:#2a3310}
.tl .it.g{background:var(--ac);border-color:var(--ac);color:#0A0D14}
.tl .it.dim{border-style:dashed;color:var(--dim);background:transparent}
.tl .why{font-size:22px;color:var(--dim);line-height:1.4;margin-top:18px}
.sup{width:100%;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.sup div{height:230px;border-radius:24px;background:var(--panel);border:2px solid var(--line);padding:0 30px;display:flex;flex-direction:column;justify-content:center}
.sup b{font-size:44px;font-weight:900;letter-spacing:-.02em;line-height:1.15;margin-bottom:12px}
.sup span{font-size:26px;color:var(--dim);font-weight:600}
/* 순위표 */
.rk{flex:1;display:grid;grid-template-columns:150px repeat(3,1fr);gap:18px}
.rk .lab{display:grid;grid-template-rows:70px 170px 170px;gap:18px}
.rk .lab span,.rk .yr span{display:flex;align-items:center;font-size:40px;font-weight:800;color:var(--dim)}
.rk .yr{display:grid;grid-template-rows:70px 170px 170px;gap:18px}
.rk .yr span{justify-content:center;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:34px}
.rk .yr div{border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:900;letter-spacing:-.02em}
.rk .yr .x1{background:var(--ac);color:#0A0D14;box-shadow:0 0 60px rgba(200,255,77,.25)}
.rk .yr .x2{background:var(--panel);border:2px solid var(--line);color:var(--dim)}
/* 점 그리드 */
.wl{flex:none;width:900px}
.wl .line{font-size:72px}
.waf{display:grid;grid-template-columns:repeat(12,40px);gap:12px}
.waf i{width:40px;height:40px;border-radius:50%;background:#1B2030;transition:background .25s,transform .25s;transform:scale(.6)}
.waf i.on{background:var(--ac);transform:none;box-shadow:0 0 18px rgba(200,255,77,.35)}
.waf i.off{transform:none}
.wkey{margin-top:26px;font-size:26px;color:var(--dim);font-weight:600}
.wkey b{color:var(--ac)}
/* 궤도 */
.orb{position:relative;width:940px;height:860px;flex:none}
.orb .o{position:absolute;left:50%;top:50%;border:2px solid #2A3040;border-radius:50%;animation:spin 40s linear infinite}
.orb .o::after{content:"";position:absolute;top:-8px;left:50%;width:14px;height:14px;border-radius:50%;background:var(--ac);box-shadow:0 0 20px var(--ac)}
.orb .o1{width:720px;height:640px;margin:-320px 0 0 -360px}
.orb .o2{width:440px;height:400px;margin:-200px 0 0 -220px;animation-duration:24s;animation-direction:reverse}
@keyframes spin{to{transform:rotate(360deg)}}
.orb .core{position:absolute;left:50%;top:50%;width:250px;height:250px;margin:-125px 0 0 -125px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#E4FF9A,var(--ac) 45%,#7DA81E);color:#0A0D14;display:flex;align-items:center;justify-content:center;text-align:center;font-size:54px;font-weight:900;line-height:1.1;z-index:1}
.orb .glow{position:absolute;left:50%;top:50%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%;background:radial-gradient(circle,rgba(200,255,77,.35),rgba(200,255,77,0) 62%);animation:breath 2.4s ease-in-out infinite}
@keyframes breath{50%{transform:scale(1.15);opacity:.7}}
.orb .nd{position:absolute;left:var(--x);top:var(--y);transform:translate(-50%,-50%);background:var(--panel);border:2px solid #3a4356;border-radius:22px;padding:18px 30px;text-align:center;font-size:42px;font-weight:900;white-space:nowrap;z-index:2}
.orb .nd.b{transform:translate(-50%,-50%) scale(.6)}
.orb .nd.b.in{transform:translate(-50%,-50%)}
.orb .nd small{display:block;font-size:24px;font-weight:600;color:var(--ac);margin-top:6px}
.orbtxt{margin-left:40px;flex:1}
/* 도미노 */
.dom{display:grid;grid-template-columns:150px repeat(5,1fr);gap:16px;margin-top:44px;width:100%}
.dom .rl{display:flex;align-items:center;font-size:34px;font-weight:800;color:var(--dim)}
.dom .rl.ac{color:var(--ac)}
.dom .t{height:132px;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-size:31px;white-space:nowrap;font-weight:900;letter-spacing:-.02em;padding:0 10px}
.dom .t small{font-size:19px;font-weight:600;margin-top:6px;opacity:.75}
.dom .t.d{background:var(--ac);color:#0A0D14;transform-origin:50% 100%;transform:perspective(900px) rotateX(-88deg);opacity:.2;transition:transform .55s cubic-bezier(.3,1.4,.5,1),opacity .2s}
.dom .t.d.fall{transform:none;opacity:1}
.dom .t.l{border:2px dashed #3B4356;color:var(--dim)}
/* 사람 */
.ppl{display:flex;gap:34px}
.ppl .p{display:flex;flex-direction:column;align-items:center;gap:12px;font-size:32px;font-weight:800}
.ppl svg{width:110px;height:140px}
.ppl .c svg{fill:var(--ac)}.ppl .c{color:var(--ac)}
.ppl .it svg{fill:#E8ECF4}
/* 로드맵 연결선 */
.tl{position:relative}
.tl .col{position:relative}
.tl .col::before{content:"";position:absolute;left:-2px;right:-2px;top:-2px;height:8px;border-radius:24px 24px 0 0;background:var(--ac);transform:scaleX(0);transform-origin:left;transition:transform .6s .15s}
.tl .col.in::before{transform:none}
.where.one{grid-template-columns:1fr}
.where.one div{font-size:112px}
.where.one div.ac.in{color:var(--ac)}
.dt{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:22px 30px}
.dt div{height:176px;border-radius:24px;background:var(--panel);border:2px solid var(--line);padding:0 40px;display:flex;flex-direction:column;justify-content:center}
.dt b{font-size:28px;color:var(--ac);font-weight:800;margin-bottom:10px}
.dt span{font-size:38px;font-weight:700;line-height:1.3}

/* 퀴즈 */
.qz{width:100%;display:grid;gap:14px}
.qz .q{font-size:60px;font-weight:700;display:flex;align-items:center;gap:22px;height:132px;border-bottom:2px solid var(--line)}
.qz .q i{font-style:normal;font-size:30px;color:var(--dim);width:64px;font-weight:800}
.blank{display:inline-flex;align-items:center;justify-content:center;min-width:200px;height:92px;padding:0 30px;border-radius:18px;border:3px dashed #3B4356;font-size:60px;font-weight:900;color:transparent;transition:all .3s}
.blank.in{border:3px solid var(--ac);color:var(--ac);background:rgba(200,255,77,.1);transform:none;opacity:1}

#s-end .cta{margin-top:50px}
@media (prefers-reduced-motion:reduce){.rv,.b,.slide,.ring,.cr i,.tr{transition:none!important}.glitch #ad-q{animation:none}}
@media print{html,body{overflow:visible;height:auto}#viewport{position:static}#stage{position:static;transform:none!important;height:auto}.slide{position:relative;height:1080px;opacity:1;visibility:visible;page-break-after:always}.rv,.b{opacity:1;transform:none}#hud,#bar,#s-ad,#s-start{display:none}}
'''

body = r'''
<section class="slide" id="s-start">
  <div class="k">금융정보과 · 2학년 과정 설명회</div>
  <div class="giant"><span>B</span>코스</div>
  <button id="startBtn" data-i>▶ 시작</button>
  <div class="keys">→ 키 하나로 끝까지 진행됩니다 · ← 이전 · F 전체 화면 · M 소리 <span id="snd">켜짐</span></div>
</section>
'''+ad_html+r'''
<section class="slide">
  <div class="k">B코스</div>
  <div class="big rv"><span class="strike">컴퓨터 배우는 반</span></div>
  <div class="big ac b gap1">취업 기본기를 따는 반</div>
  <div class="sub b gap2">컴퓨터가 목적이 아닙니다. 문서와 표를 다루는 능력을 자격증으로 만드는 반입니다.</div>
</section>

<section class="slide">
  <div class="k">퀴즈</div>
  <div class="line rv">기업이 채용 공고에서<br>가장 많이 찾는 능력은?</div>
  <div class="huge ac b gap2">엑셀</div>
  <div class="sub b gap1">코딩도, 포토샵도 아닙니다. 표를 만들고 계산하는 능력입니다.</div>
  <div class="src">잡코리아 2023~2025년 채용공고 분석 (한국경제, 2026.3)</div>
</section>

<section class="slide" style="flex-direction:row;align-items:center;gap:90px">
  <div class="k">채용 공고가 찾는 능력 순위</div>
  <div style="flex:none">
    <div class="giant ac rv num" style="font-size:300px"><span data-count="3">0</span>년</div>
    <div class="line rv">연속 1위</div>
  </div>
  <div class="rk">
    <div class="lab"><span></span><span>1위</span><span>2위</span></div>
    <div class="yr b"><span>2023</span><div class="x1">엑셀</div><div class="x2">포토샵</div></div>
    <div class="yr b"><span>2024</span><div class="x1">엑셀</div><div class="x2">포토샵</div></div>
    <div class="yr b"><span>2025</span><div class="x1">엑셀</div><div class="x2">포토샵</div></div>
  </div>
  <div class="src">잡코리아 2023~2025년 채용공고 분석 (한국경제, 2026.3) · 3~5위는 PPT·일러스트레이터·워드</div>
</section>

<section class="slide center">
  <div class="big rv">사무 능력은<br>선택이 아니라 <span class="ac">기본</span>입니다</div>
</section>

<section class="slide" data-type="waf" style="flex-direction:row;align-items:center;justify-content:space-between">
  <div class="k">공기업 사무직 138곳</div>
  <div class="wl">
    <div class="giant ac rv num"><span data-count="60">0</span>%</div>
    <div class="line rv">컴활을<br>인정합니다</div>
    <div class="sub b gap1">10곳 중 6곳이<br>컴활에 점수를 줍니다.</div>
  </div>
  <div class="rv"><div class="waf" data-on="83"></div><div class="wkey"><b>●</b> 인정 83곳 · 점 하나가 공기업 한 곳</div></div>
  <div class="src">사무 직렬 채용 138곳 중 83곳 · 2026년 공고, 패스베리 집계</div>
</section>

<section class="slide" data-type="waf" style="flex-direction:row;align-items:center;justify-content:space-between">
  <div class="k">공기업 사무직 138곳</div>
  <div class="wl">
    <div class="giant ac rv num"><span data-count="41">0</span>%</div>
    <div class="line rv">사무자동화산업기사를<br>인정합니다</div>
    <div class="sub b gap1">10곳 중 4곳.<br>B코스에서 따는 바로 그 자격증입니다.</div>
  </div>
  <div class="rv"><div class="waf" data-on="57"></div><div class="wkey"><b>●</b> 인정 57곳 · 점 하나가 공기업 한 곳</div></div>
  <div class="src">사무 직렬 채용 138곳 중 57곳 · 2026년 공고, 패스베리 집계</div>
</section>

<section class="slide" style="flex-direction:row;align-items:center">
  <div class="k">사무 능력을 보는 곳</div>
  <div class="orb">
    <i class="glow"></i><i class="o o1"></i><i class="o o2"></i>
    <div class="core rv">사무<br>능력</div>
    <div class="nd b" style="--x:50%;--y:9%">민간 기업<small>공고 1위 엑셀</small></div>
    <div class="nd b" style="--x:88%;--y:34%">공기업<small>100여 곳 우대</small></div>
    <div class="nd b" style="--x:80%;--y:84%">한국은행<small>특성화고 전형 우대</small></div>
    <div class="nd b" style="--x:20%;--y:84%">소방공무원<small>컴활 1급 3% 가산</small></div>
    <div class="nd b" style="--x:12%;--y:34%">군 간부<small>장교·부사관 가점</small></div>
  </div>
  <div class="orbtxt">
    <div class="big ac b">어디를<br>가도.</div>
    <div class="sub b gap1">회사도, 공기업도, 공무원도<br>사무 능력은 똑같이 봅니다.</div>
  </div>
  <div class="src">대한상공회의소 · 한국은행 2026년 채용 공고 · 2026년 소방 가산점 기준</div>
</section>

<section class="slide" style="flex-direction:row;align-items:center">
  <div class="k">사무자동화와 컴활</div>
  <div class="rings">
    <div class="ring r3 b">사무자동화산업기사</div>
    <div class="ring r2 b">컴활 1급</div>
    <div class="ring r1 b">컴활 2급</div>
  </div>
  <div class="ringtxt">
    <div class="big rv">사무자동화는<br>컴활을 <span class="ac">품습니다</span></div>
    <div class="sub gap1 b">한글 · PPT · 엑셀 · 액세스<br>컴활은 따로 응시해 추가로 딸 수 있습니다</div>
  </div>
  <div class="src">실기 과목 기준</div>
</section>

<section class="slide">
  <div class="k">학점은행제가 인정하는 학점</div>
  <div class="credits">
    <div class="cr b" style="--w:37.5%"><span>컴활 2급</span><i></i><em>6</em></div>
    <div class="cr b" style="--w:87.5%"><span>컴활 1급</span><i></i><em>14</em></div>
    <div class="cr hi b" style="--w:100%"><span>사무자동화산업기사</span><i></i><em>16</em></div>
  </div>
  <div class="sub b gap2">나라가 매긴 값입니다. 사무자동화산업기사가 컴활 1급보다 높습니다.</div>
  <div class="src">국가평생교육진흥원 학점은행 · 최대 인정 학점</div>
</section>

<section class="slide" data-type="demo" style="flex-direction:row;align-items:center;gap:80px">
  <div class="k">실제로 하는 일</div>
  <div class="rv">
    <div class="sheet">
      <div class="fx"><b>fx</b><span id="fxT">&nbsp;</span></div>
      <div class="rw"><div class="n">1</div><div>3월</div><div class="v">120</div><div class="g"><i data-w="50"></i></div></div>
      <div class="rw"><div class="n">2</div><div>4월</div><div class="v">180</div><div class="g"><i data-w="75"></i></div></div>
      <div class="rw"><div class="n">3</div><div>5월</div><div class="v">150</div><div class="g"><i data-w="62.5"></i></div></div>
      <div class="rw"><div class="n">4</div><div>6월</div><div class="v">240</div><div class="g"><i data-w="100"></i></div></div>
      <div class="rw t"><div class="n">5</div><div>합계</div><div class="v" id="sumV">?</div><div></div></div>
    </div>
    <div class="b" data-act="sum" style="height:0;overflow:hidden"></div>
  </div>
  <div>
    <div class="big rv">어렵지<br>않습니다</div>
    <div class="tools rv"><span class="chip">한글</span><span class="chip">PPT</span><span class="chip">엑셀</span><span class="chip">액세스</span></div>
  </div>
</section>

<section class="slide" data-type="half">
  <div class="k">배울 것 10가지</div>
  <div style="display:flex;align-items:baseline;gap:60px"><div class="huge ac rv num"><span data-count="5">0</span><span class="dm" style="font-size:110px"> / 10</span></div><div class="line rv">이미 절반 왔습니다</div></div>
  <div class="dom rv" id="dom"></div>
  <div class="sub b gap1">1학년 수업이 그대로 자격증 과정의 절반이었습니다. 2학년에 나머지 5가지를 합니다.</div>
</section>

<section class="slide center">
  <div class="big rv"><span class="strike">학원</span></div>
  <div class="big ac b gap1">수업 시간에 땁니다</div>
  <div class="sub b gap2">따로 학원 갈 필요 없이, 2학년 수업만 따라오면 됩니다.</div>
</section>

<section class="slide center">
  <div class="big rv"><span class="strike">외우는 수업</span></div>
  <div class="big ac b gap1">만드는 수업</div>
  <div class="sub b gap2">실기는 직접 만들고, 지필은 선생님이 만든 교재로 반복합니다</div>
</section>

<section class="slide" data-type="tier">
  <div class="k">같은 자격증, 다른 의미</div>
  <div class="tiers">
    <div class="tr b"><div class="lv">하위권</div><div><div class="mean">첫 성공 경험</div><div class="say">꾸준히 나오면 딸 수 있습니다</div></div></div>
    <div class="tr b"><div class="lv">중위권</div><div><div class="mean">이력서 한 줄 차이</div><div class="say">비슷한 친구들과 여기서 갈립니다</div></div></div>
    <div class="tr b"><div class="lv">상위권</div><div><div class="mean">공기업 가점 확보</div><div class="say">2학년에 미리 끝냅니다</div></div></div>
  </div>
</section>

<section class="slide">
  <div class="k">자주 하는 오해</div>
  <div class="big rv"><span class="strike">금융마스터반은 A코스만?</span></div>
  <div class="big ac b gap1">B코스도 됩니다</div>
  <div class="sub b gap1">학교 방침입니다. 금융마스터반 방과후와 겹치면 B코스 방과후는 과제로 대체할 수 있습니다.</div>
</section>

<section class="slide">
  <div class="k">A코스와 B코스</div>
  <div class="line rv" style="margin-bottom:50px">달라지는 건 <span class="ac">과목 두 개</span></div>
  <div class="ab">
    <div class="a b"><h3>A코스</h3><p>기업과 경영<br>기업 자원 통합 관리</p><div class="plus">나머지 수업은 같습니다</div></div>
    <div class="bb b"><h3>B코스</h3><p>컴퓨터 네트워크<br>정보 처리와 관리</p><div class="plus b">+ 사무자동화산업기사</div></div>
  </div>
  <div class="sub b gap1">회계·금융 수업도, 금융마스터반도, 공기업 준비도 두 코스 모두 같습니다.</div>
</section>

<section class="slide">
  <div class="k">자격증 로드맵</div>
  <div class="big rv"><span class="strike">자격증, 아직 하나도 없는데요?</span></div>
  <div class="big ac b gap1">그래서 순서를 짰습니다</div>
  <div class="sub b gap2">전산회계 2급이 없는 학생 기준입니다. 이번 겨울방학부터 시작합니다.</div>
</section>

<section class="slide">
  <div class="k">1학년 겨울방학부터 3학년까지 · 취업부 추천 자격증</div>
  <div class="tl">
    <div class="col b"><div class="when">1학년 겨울방학</div><div class="mo">2027년 1~2월 · 지금</div><div class="it">컴활 2급 필기<small>상시 시험 · 1월</small></div><div class="it dim">전산회계 2급 공부 시작</div><div class="why">방학에 시작하면<br>1학기가 가볍습니다</div></div>
    <div class="col b"><div class="when">2학년 1학기</div><div class="mo">3~7월</div><div class="it">컴활 2급 실기<small>상시 · 수업 엑셀 그대로</small></div><div class="it">전산회계 2급<small>4월 · 놓치면 6월</small></div><div class="why">회계 시험은 두 달마다<br>한 번 떨어져도 바로 다음</div></div>
    <div class="col b"><div class="when">여름방학</div><div class="mo">8월</div><div class="it">ITQ 마스터<small>8월 · 한글·엑셀·PPT</small></div><div class="it dim">전산회계 1급 준비</div><div class="why">3과목 A등급이면 마스터<br>하루에 다 볼 수 있습니다</div></div>
    <div class="col b"><div class="when">2학년 2학기</div><div class="mo">9~12월</div><div class="it">전산회계 1급<small>10월</small></div><div class="it">한국사 심화<small>10월 · 놓치면 11월</small></div><div class="it">틴매경TEST<small>12월</small></div><div class="why">공기업 서류 조건을<br>2학년에 다 채웁니다</div></div>
    <div class="col b"><div class="when">2학년 겨울방학</div><div class="mo">2028년 2~3월</div><div class="it g">사무자동화산업기사<small>외부평가 · 2~3월</small></div><div class="why">본 시험<br>1년 공부의 결실</div></div>
    <div class="col b"><div class="when">3학년</div><div class="mo">2028년 3~10월</div><div class="it">전산세무 2급<small>4월 · 놓치면 6월</small></div><div class="it">NCS<small>매일 조금씩</small></div><div class="it dim">공채 지원</div><div class="why">서류에 자격증 8개<br>남은 건 면접</div></div>
  </div>
  <div class="sub b gap2">한 학기에 두 개씩. 시험 달은 최근 시행 일정으로 잡은 예상입니다.</div>
  <div class="src">대한상공회의소 · 한국세무사회 · 한국생산성본부 · 국사편찬위원회 · 매일경제 · CQ-Net 최근 일정 기준</div>
</section>

<section class="slide">
  <div class="k">B코스 지원</div>
  <div class="big rv"><span class="strike">혼자 하라고요?</span></div>
  <div class="b gap1" style="display:flex;align-items:center;gap:80px"><div class="huge ac">4명</div>
    <div class="ppl"><div class="p c"><svg viewBox="0 0 100 130"><circle cx="50" cy="30" r="25"/><path d="M6 130Q6 64 50 64Q94 64 94 130Z"/></svg>상업</div><div class="p c"><svg viewBox="0 0 100 130"><circle cx="50" cy="30" r="25"/><path d="M6 130Q6 64 50 64Q94 64 94 130Z"/></svg>상업</div><div class="p it"><svg viewBox="0 0 100 130"><circle cx="50" cy="30" r="25"/><path d="M6 130Q6 64 50 64Q94 64 94 130Z"/></svg>정보</div><div class="p it"><svg viewBox="0 0 100 130"><circle cx="50" cy="30" r="25"/><path d="M6 130Q6 64 50 64Q94 64 94 130Z"/></svg>정보</div></div></div>
  <div class="line b">전담 선생님이 붙습니다</div>
  <div class="sub b gap1">상업 선생님 2분, 정보 선생님 2분. 수업부터 방과후, 동아리, 대외 활동까지 1:1로 챙깁니다.</div>
</section>

<section class="slide">
  <div class="k">B코스에만 있는 것</div>
  <div class="sup">
    <div class="b"><b>전용 실습실</b><span>자습실까지 따로</span></div>
    <div class="b"><b>캠프 연 2회</b><span>학기마다 한 번</span></div>
    <div class="b"><b>응시료 페이백</b><span>자격증 따면 돌려받습니다</span></div>
    <div class="b"><b>방과후비 페이백</b><span>출석률 90% 이상이면</span></div>
    <div class="b"><b>매일 아침 NCS</b><span>등교하면 한 세트</span></div>
    <div class="b"><b>AI 학습 지원</b><span>막히는 문제, 바로 풀이</span></div>
    <div class="b"><b>대외 활동</b><span>여러 사업으로 기회 많음</span></div>
    <div class="b"><b>1:1 밀착 관리</b><span>산업기사 전문 동아리 포함</span></div>
  </div>
  <div class="sub b gap2">돈과 시간을 학교가 댑니다. 학생은 출석과 연습만 하면 됩니다.</div>
</section>

<section class="slide">
  <div class="k">이런 사람을 찾습니다</div>
  <div class="where one">
    <div class="b">공부할 사람</div>
    <div class="b">열심히 할 사람</div>
    <div class="b ac">의지가 있는 사람</div>
  </div>
  <div class="sub b gap2">매일 아침 NCS 한 세트부터 시작합니다. 1년을 버틸 마음이면 됩니다.</div>
</section>

<section class="slide">
  <div class="k">자세한 안내 · 질문 받을 때</div>
  <div class="dt rv">
    <div><b>시험 구성</b><span>지필 40 · 실무 60 (한글·PPT·엑셀·액세스)</span></div>
    <div><b>합격 기준</b><span>수업 평가 50% + 시험 50%, 평균 80점 이상</span></div>
    <div><b>첫 시험</b><span>2학년을 마친 뒤 2~3월경 · 3학년에 재응시 가능</span></div>
    <div><b>시험을 보려면</b><span>과목별 출석 75% 이상, 수업 평가 60점 이상</span></div>
    <div><b>방과후</b><span>학기마다 1과목 (총무보안관리, SQL작성)</span></div>
    <div><b>과제 대체</b><span>다른 방과후 40시간 이상이면 두 과목 모두 가능</span></div>
  </div>
  <div class="src">한국산업인력공단 CQ-Net · 시험 시기는 2026년 일정 기준, 해마다 공고</div>
</section>

<section class="slide">
  <div class="k">이것만 기억하세요</div>
  <div class="qz rv">
    <div class="q"><i>01</i>채용 공고 1위 능력은 <span class="blank b">엑셀</span></div>
    <div class="q"><i>02</i>B코스는 <span class="blank b">사무자동화산업기사</span> 과정</div>
    <div class="q"><i>03</i>배울 것 10가지 중 이미 끝낸 것은 <span class="blank b">5가지</span></div>
    <div class="q"><i>04</i>사무자동화를 공부하면 <span class="blank b">컴활</span>도 함께</div>
    <div class="q"><i>05</i>금융마스터반은 B코스도 <span class="blank b">갈 수 있다</span></div>
  </div>
</section>

<section class="slide center" id="s-end">
  <div class="big rv">이어하시겠습니까?</div>
  <div class="cta rv">B코스</div>
  <div class="sub rv gap2">질문 받겠습니다</div>
</section>
'''

# ---- JS: 기존 광고·소리·조작 코드를 재사용하고, enter/step을 새로 씀 ----
js = js_old
# 셀 관련: 광고 셀만 남김
js = js.replace("$('#ad-cells').innerHTML=cellHTML(DONE.concat(LEFT));$('#half-a').innerHTML=easyHTML(DONE);$('#half-b').innerHTML=easyHTML(LEFT);",
                "$('#ad-cells').innerHTML=cellHTML(DONE.concat(LEFT));"+
                "$('#dom').innerHTML='<div class=\"rl ac\">1학년 ✓</div>'+DONE.map(t=>`<div class=\"t d\">${EASY[t]}<small>${t}</small></div>`).join('')+'<div class=\"rl\">2학년</div>'+LEFT.map(t=>`<div class=\"t l\">${EASY[t]}<small>${t}</small></div>`).join('');"+
                "$$('.waf').forEach(w=>{w.innerHTML='<i></i>'.repeat(138)});")
# enter 교체
a=js.index('function enter(el){'); b=js.index('/* 13초 오프닝 영상')
enter = r'''function enter(el){
  const rv=$$('.rv',el);rv.forEach(e=>e.classList.remove('in'));$$('.b',el).forEach(e=>e.classList.remove('in'));$$('.strike',el).forEach(e=>e.classList.remove('in'));void el.offsetWidth;
  rv.forEach((e,k)=>RM?e.classList.add('in'):later(120+k*160,()=>e.classList.add('in')));
  $$('.rv .strike',el).forEach(e=>later(RM?0:700,()=>e.classList.add('in')));
  $$('[data-count]',el).forEach(e=>{e.textContent='0';later(350,()=>countUp(e))});
  const t=el.dataset.type;
  if(t==='ad')playAd();
  if(t==='half'){const d=$$('.dom .t.d',el);d.forEach(x=>x.classList.remove('fall'));d.forEach((x,k)=>later(RM?0:700+k*170,()=>{x.classList.add('fall');tick();ping(523+k*98)}))}
  if(t==='waf'){const w=el.querySelector('.waf'),on=+w.dataset.on,d=$$('i',w);d.forEach(x=>x.classList.remove('on','off'));d.forEach((x,k)=>later(RM?0:(k<on?500+k*9:500+on*9+(k-on)*4),()=>x.classList.add(k<on?'on':'off')))}
  if(t==='demo'){$('#sumV').textContent='?';$('#fxT').innerHTML='&nbsp;';$$('.sheet .g i').forEach(d=>d.style.width='0')}
  if(t==='tier'){$('.tiers',el).classList.remove('focus');$$('.tr',el).forEach(x=>x.classList.remove('now'))}
}
'''
js = js[:a]+enter+js[b:]
# step 교체
a=js.index('/* 다음 키 하나로 진행'); b=js.index('const next=')
step = r'''/* 다음 키 하나로 진행: 장 안에 남은 단계(.b)가 있으면 먼저 실행 */
function doSum(){$('#fxT').textContent='=SUM(B1:B4)';$('#sumV').textContent='690';$$('.sheet .g i').forEach((d,k)=>setTimeout(()=>{d.style.width=d.dataset.w+'%';ping(523+k*98)},k*160))}
function step(){const el=slides[i],b=$$('.b',el).find(x=>!x.classList.contains('in'));if(!b)return false;
  b.classList.add('in');if(b.dataset.act==='sum')doSum();else ping(b.classList.contains('blank')?659:587);
  if(el.dataset.type==='tier'){const ts=$('.tiers',el);ts.classList.add('focus');$$('.tr',el).forEach(x=>x.classList.remove('now'));b.classList.add('now');if($$('.b',el).every(x=>x.classList.contains('in')))later(900,()=>{ts.classList.remove('focus');b.classList.remove('now')})}
  return true}
'''
js = js[:a]+step+js[b:]
# 옛 클릭 핸들러 제거 (.opt, .tier button, .blank, #sumBtn)
js = re.sub(r"\$\$\('\.opt'\)\.forEach\(.*?\n", "", js)
js = re.sub(r"\$\$\('\.tier button'\)\.forEach\(.*?\n", "", js)
js = re.sub(r"\$\$\('\.blank'\)\.forEach\(.*?\n", "", js)
js = re.sub(r"\$\('#sumBtn'\)\.addEventListener\(.*?\n", "", js)

html = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>금융정보과 B코스 설명회</title>
<meta name="claude:search" content="금융정보과 2학년 B코스(사무자동화산업기사 과정평가형 과정)를 학생에게 소개하는 키노트식 발표 슬라이드. 13초 자동 재생 오프닝 영상(입자·글리치 연출)으로 시작해 한 화면에 큰 글자 하나, 숫자 하나씩 화살표 키로 넘기며 본다. 검은 바탕에 연두색 강조이며, 엑셀 합계 시연과 빈칸 퀴즈가 들어 있다.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>'''+css+'''</style>
</head>
<body>
<div id="viewport"><div id="stage">
'''+body+'''
<div id="hud"></div><div id="bar"></div>
</div></div>
'''+js
open('index.html','w',encoding='utf-8').write(html)
print(html.count('<section class="slide"'), 'slides')
