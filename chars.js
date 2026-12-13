/* 캐릭터 시안 3종: A 플랫 일러스트 / B 3D 말랑 / C 마스코트 */
let _gid=0;
/* A. 다듬은 플랫 일러스트 (사람) */
function charA(o){o=Object.assign({hair:'#3B2C4F',top:'#2B3260',acc:'#FF5C8A',style:'bob',glass:false,skin:'#FFE2D1'},o);
const hl='rgba(255,255,255,.22)';
const back=o.style==='bob'?`<path d="M40 122 C34 62 62 30 100 30 C138 30 166 62 160 122 L163 176 C142 188 58 188 37 176 Z" fill="${o.hair}"/>`
 :o.style==='pony'?`<path d="M48 104 C46 56 70 34 100 34 C130 34 154 56 152 104Z" fill="${o.hair}"/><path d="M146 70 C178 84 180 150 158 176 C166 140 160 104 140 88Z" fill="${o.hair}"/>`
 :`<path d="M50 100 C48 56 72 36 100 36 C128 36 152 56 150 100Z" fill="${o.hair}"/>`;
const bang=o.style==='short'?`<path d="M50 100 C48 60 70 42 100 42 C132 42 154 60 150 100 C146 82 134 70 118 66 C110 76 88 80 64 78 C56 84 52 92 50 100Z" fill="${o.hair}"/>`
 :`<path d="M50 106 C48 62 72 42 100 42 C130 42 154 62 150 106 C142 86 128 74 112 72 C106 86 88 92 68 88 C58 94 53 100 50 106Z" fill="${o.hair}"/>`;
return `<svg viewBox="0 0 200 240">${back}
<path d="M28 240 C30 198 60 184 100 184 C140 184 170 198 172 240Z" fill="${o.top}"/>
<path d="M80 185 L100 214 L120 185Z" fill="#fff"/><path d="M100 206 l-13 -7 v14z M100 206 l13 -7 v14z" fill="${o.acc}"/><circle cx="100" cy="206" r="4" fill="${o.acc}"/>
<path d="M88 150 h24 v34 q-12 8 -24 0z" fill="#F4C3A8"/>
<circle cx="51" cy="114" r="9" fill="#F9CDB6"/><circle cx="149" cy="114" r="9" fill="#F9CDB6"/>
<ellipse cx="100" cy="110" rx="50" ry="54" fill="${o.skin}"/>
${bang}<path d="M70 56 Q92 46 116 50" stroke="${hl}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M70 96 q9 -5 18 0 M112 96 q9 -5 18 0" stroke="${o.hair}" stroke-width="4" fill="none" stroke-linecap="round"/>
<ellipse cx="79" cy="114" rx="6.8" ry="8.6" fill="#2A2140"/><ellipse cx="121" cy="114" rx="6.8" ry="8.6" fill="#2A2140"/>
<circle cx="81.5" cy="110.5" r="2.6" fill="#fff"/><circle cx="123.5" cy="110.5" r="2.6" fill="#fff"/><circle cx="77" cy="118" r="1.2" fill="#fff"/><circle cx="119" cy="118" r="1.2" fill="#fff"/>
${o.glass?'<g fill="none" stroke="#2A2140" stroke-width="3.5"><rect x="63" y="101" width="32" height="26" rx="12"/><rect x="105" y="101" width="32" height="26" rx="12"/><path d="M95 112h10"/></g>':''}
<path d="M99 120 q-3 6 2 7" stroke="#E5A48A" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M91 134 Q100 144 109 134 Q100 137 91 134Z" fill="#D94B6E" stroke="#D94B6E" stroke-width="2" stroke-linejoin="round"/>
<ellipse cx="68" cy="130" rx="10" ry="6" fill="#FF9DB5" opacity=".55"/><ellipse cx="132" cy="130" rx="10" ry="6" fill="#FF9DB5" opacity=".55"/></svg>`}

/* B. 3D 말랑 질감 (사람) */
function charB(o){o=Object.assign({hair:['#6A5585','#2E2341'],top:['#4A5490','#1D2343'],acc:'#FF5C8A',glass:false},o);const g='b'+(_gid++);
return `<svg viewBox="0 0 200 240"><defs>
<radialGradient id="${g}f" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#FFF1E8"/><stop offset=".65" stop-color="#FFD6C2"/><stop offset="1" stop-color="#EFAF95"/></radialGradient>
<linearGradient id="${g}h" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="${o.hair[0]}"/><stop offset="1" stop-color="${o.hair[1]}"/></linearGradient>
<linearGradient id="${g}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${o.top[0]}"/><stop offset="1" stop-color="${o.top[1]}"/></linearGradient>
<radialGradient id="${g}e" cx=".5" cy=".35" r=".6"><stop offset="0" stop-color="#4B3C6E"/><stop offset="1" stop-color="#1A1430"/></radialGradient></defs>
<ellipse cx="100" cy="234" rx="64" ry="6" fill="#1D2343" opacity=".12"/>
<path d="M38 124 C30 60 62 28 100 28 C138 28 170 60 162 124 L164 172 C140 186 60 186 36 172Z" fill="url(#${g}h)"/>
<path d="M30 240 C32 198 62 182 100 182 C138 182 168 198 170 240Z" fill="url(#${g}t)"/>
<path d="M44 222 C52 200 70 192 86 190" stroke="rgba(255,255,255,.25)" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M82 183 L100 210 L118 183Z" fill="#fff"/><circle cx="100" cy="205" r="9" fill="${o.acc}"/><circle cx="97" cy="202" r="3" fill="rgba(255,255,255,.6)"/>
<rect x="88" y="150" width="24" height="34" rx="10" fill="#EDB59C"/>
<ellipse cx="100" cy="110" rx="54" ry="56" fill="url(#${g}f)"/>
<path d="M46 108 C44 62 70 40 100 40 C132 40 158 62 154 108 C146 84 130 72 112 70 C106 86 86 92 64 88 C56 94 50 100 46 108Z" fill="url(#${g}h)"/>
<ellipse cx="80" cy="58" rx="22" ry="9" transform="rotate(-18 80 58)" fill="rgba(255,255,255,.35)"/>
<ellipse cx="78" cy="116" rx="9" ry="11.5" fill="url(#${g}e)"/><ellipse cx="122" cy="116" rx="9" ry="11.5" fill="url(#${g}e)"/>
<circle cx="81.5" cy="111" r="3.6" fill="#fff"/><circle cx="125.5" cy="111" r="3.6" fill="#fff"/><circle cx="76" cy="121" r="1.6" fill="#fff"/><circle cx="120" cy="121" r="1.6" fill="#fff"/>
${o.glass?'<g fill="rgba(255,255,255,.18)" stroke="#2A2140" stroke-width="3.5"><circle cx="78" cy="116" r="17"/><circle cx="122" cy="116" r="17"/></g><path d="M95 114h10" stroke="#2A2140" stroke-width="3.5"/>':''}
<ellipse cx="64" cy="134" rx="12" ry="7" fill="#FF8FAE" opacity=".5"/><ellipse cx="136" cy="134" rx="12" ry="7" fill="#FF8FAE" opacity=".5"/>
<path d="M90 136 Q100 148 110 136Z" fill="#C8406A"/><path d="M94 140 Q100 145 106 140" fill="#FF8FA6"/>
<ellipse cx="70" cy="96" rx="10" ry="5" fill="rgba(255,255,255,.4)" transform="rotate(-20 70 96)"/></svg>`}

/* C. 마스코트 '말랑이' (직접 만든 생명체) */
function charC(o){o=Object.assign({c:['#FFA3BF','#FF5C8A'],stage:3,prop:'badge'},o);const g='c'+(_gid++);
const dark=o.c[1];
const defs=`<defs><radialGradient id="${g}b" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="${o.c[0]}"/><stop offset="1" stop-color="${o.c[1]}"/></radialGradient></defs>`;
const shadow='<ellipse cx="100" cy="228" rx="58" ry="8" fill="#1D2343" opacity=".13"/>';
if(o.stage===0) return `<svg viewBox="0 0 200 240">${defs}${shadow}
<path d="M100 60 C142 60 160 128 160 166 C160 204 134 224 100 224 C66 224 40 204 40 166 C40 128 58 60 100 60Z" fill="#FFF6E6" stroke="#1D2343" stroke-width="5"/>
<path d="M54 150 l16 -10 l12 12 l14 -12 l12 12 l14 -12 l12 12 l12 -8" fill="none" stroke="#1D2343" stroke-width="4.5" stroke-linejoin="round"/>
<circle cx="76" cy="186" r="8" fill="${o.c[0]}"/><circle cx="122" cy="196" r="6" fill="#FFC93C"/><circle cx="110" cy="96" r="5" fill="#21B98F"/>
<ellipse cx="78" cy="98" rx="10" ry="16" transform="rotate(20 78 98)" fill="#fff" opacity=".8"/></svg>`;
const s=o.stage===1?.72:1, ty=0;
const sprout=o.stage>=2?`<path d="M100 56 C100 42 98 34 101 24" stroke="#16946F" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M101 30 C88 12 66 14 62 28 C76 38 92 38 101 30Z" fill="#21B98F" stroke="#16946F" stroke-width="3"/>
<path d="M101 34 C110 20 128 20 132 30 C122 40 110 40 101 34Z" fill="#5FD3AE" stroke="#16946F" stroke-width="3"/>`
 :`<path d="M100 56 C100 46 100 42 102 36" stroke="#16946F" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="108" cy="36" rx="8" ry="5" fill="#21B98F" transform="rotate(-20 108 36)"/>`;
const crown=o.stage>=4?`<path d="M72 44 L78 14 L92 32 L100 8 L108 32 L122 14 L128 44Z" fill="#FFC93C" stroke="#1D2343" stroke-width="4" stroke-linejoin="round"/><circle cx="100" cy="30" r="4" fill="#FF5C8A"/>`:'';
const props={
 badge:`<g transform="translate(140 190)"><circle r="15" fill="#FFC93C" stroke="#1D2343" stroke-width="3.5"/><path d="M0 -8 l2.6 5.4 l6 .8 l-4.4 4.2 l1.1 6 l-5.3 -2.9 l-5.3 2.9 l1.1 -6 l-4.4 -4.2 l6 -.8z" fill="#fff"/></g>`,
 glass:`<g fill="rgba(255,255,255,.25)" stroke="#1D2343" stroke-width="4"><circle cx="76" cy="132" r="18"/><circle cx="124" cy="132" r="18"/></g><path d="M94 130h12" stroke="#1D2343" stroke-width="4"/>`,
 tie:`<path d="M92 178 h16 l-3 7 l6 22 l-11 9 l-11 -9 l6 -22z" fill="#1D2343"/>`,
 ribbon:`<g transform="translate(134 78) rotate(18)"><path d="M0 0 l-18 -11 v22z M0 0 l18 -11 v22z" fill="#FFC93C" stroke="#1D2343" stroke-width="3" stroke-linejoin="round"/><circle r="5" fill="#FFC93C" stroke="#1D2343" stroke-width="3"/></g>`,
 pencil:`<g transform="translate(168 168) rotate(25)"><rect x="-6" y="-34" width="12" height="44" rx="2" fill="#FFC93C" stroke="#1D2343" stroke-width="3"/><path d="M-6 10 l6 12 l6 -12z" fill="#FFE3C4" stroke="#1D2343" stroke-width="3" stroke-linejoin="round"/></g>`,
 none:''};
return `<svg viewBox="0 0 200 240">${defs}${shadow}<g transform="translate(${100-100*s} ${ty+ (1-s)*228}) scale(${s})">
${o.stage>=2?`<ellipse cx="22" cy="150" rx="13" ry="19" transform="rotate(35 22 150)" fill="${dark}" stroke="#1D2343" stroke-width="4.5"/><ellipse cx="178" cy="150" rx="13" ry="19" transform="rotate(-35 178 150)" fill="${dark}" stroke="#1D2343" stroke-width="4.5"/>`:''}
<ellipse cx="74" cy="218" rx="20" ry="11" fill="${dark}" stroke="#1D2343" stroke-width="4.5"/><ellipse cx="126" cy="218" rx="20" ry="11" fill="${dark}" stroke="#1D2343" stroke-width="4.5"/>
${sprout}
<path d="M100 54 C150 54 178 104 178 156 C178 200 146 220 100 220 C54 220 22 200 22 156 C22 104 50 54 100 54Z" fill="url(#${g}b)" stroke="#1D2343" stroke-width="5"/>
<ellipse cx="66" cy="92" rx="20" ry="11" transform="rotate(-32 66 92)" fill="#fff" opacity=".55"/><circle cx="90" cy="78" r="5" fill="#fff" opacity=".55"/>
<ellipse cx="76" cy="132" rx="10" ry="13" fill="#1D2343"/><ellipse cx="124" cy="132" rx="10" ry="13" fill="#1D2343"/>
<circle cx="79.5" cy="127" r="4" fill="#fff"/><circle cx="127.5" cy="127" r="4" fill="#fff"/><circle cx="73" cy="138" r="1.8" fill="#fff"/><circle cx="121" cy="138" r="1.8" fill="#fff"/>
<ellipse cx="56" cy="154" rx="12" ry="7" fill="#fff" opacity=".45"/><ellipse cx="144" cy="154" rx="12" ry="7" fill="#fff" opacity=".45"/>
<path d="M90 152 Q100 164 110 152" stroke="#1D2343" stroke-width="5" fill="#C8406A" stroke-linecap="round" stroke-linejoin="round"/>
${props[o.prop]||''}${crown}</g></svg>`}
