/* Comic panels for dialogues: original anime-inspired characters drawn in SVG.
   comicSVG(dialogueIndex, lineIndex, {hideYou, youGender:'m'|'f', staffGender:'m'|'f'}) -> svg markup */
const CM=(()=>{
const SKIN='#f8dcc8',SKIN2='#eab99b',LINE='#2a1f24',FONT='Zen Kaku Gothic New, Hiragino Sans, Noto Sans JP, sans-serif';
const T=(x,y,t,o='')=>`<text x="${x}" y="${y}" font-family="${FONT}" font-weight="700" ${o}>${t}</text>`;
/* ---------------- backgrounds: [wall, foreground] ---------------- */
const vstrip=(x,y,t,h=92)=>`<g transform="translate(${x},${y})"><rect width="24" height="${h}" rx="2" fill="#f3e3c3" stroke="#3e1f13" stroke-width="1.5"/>${T(12,22,t,'font-size="12" fill="#2a1f24" text-anchor="middle" style="writing-mode:vertical-rl"')}</g>`;
const lantern=(x,y,t='酒',c='#d8352a')=>`<g transform="translate(${x},${y})"><line x1="0" y1="-40" x2="0" y2="0" stroke="${LINE}" stroke-width="2"/><rect x="-12" y="-2" width="24" height="6" rx="2" fill="${LINE}"/>
 <ellipse cx="0" cy="30" rx="22" ry="28" fill="${c}"/>${[16,26,36,46].map(v=>`<path d="M-20 ${v} Q0 ${v+4} 20 ${v}" stroke="#000" stroke-opacity=".18" fill="none"/>`).join('')}
 ${T(0,37,t,'font-size="18" fill="#fff4dc" text-anchor="middle"')}<rect x="-12" y="56" width="24" height="6" rx="2" fill="${LINE}"/></g>`;
const wood=(top,bot)=>`<linearGradient id="g${top.slice(1)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top}"/><stop offset="1" stop-color="${bot}"/></linearGradient>`;
const desk=(c1,c2,edge)=>`<rect x="0" y="262" width="400" height="58" fill="${c1}"/><rect x="0" y="258" width="400" height="8" fill="${edge}"/><rect x="0" y="266" width="400" height="3" fill="${c2}" opacity=".5"/>`;
const glow=(c,o=.5)=>`<radialGradient id="gl${c.slice(1)}" cx="50%" cy="15%" r="75%"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`;
const shelf=(x,y,w,items)=>`<rect x="${x}" y="${y}" width="${w}" height="5" fill="#9aa3ad"/>${items.map((c,i)=>`<rect x="${x+4+i*(w-8)/items.length}" y="${y-18}" width="${(w-8)/items.length-4}" height="18" rx="2" fill="${c}" stroke="${LINE}" stroke-width="1"/>`).join('')}`;
const BG={
 izakaya:{wall:()=>`<defs>${wood('#5a2e1d','#8b4a2b')}${glow('#ffcf7a')}</defs><rect width="400" height="320" fill="url(#g5a2e1d)"/>
  ${[30,70,110,150,190,230,270,310,350,390].map(x=>`<rect x="${x-2}" width="3" height="215" fill="#3e1f13" opacity=".5"/>`).join('')}<rect width="400" height="320" fill="url(#glffcf7a)"/>
  ${['生ビール','焼き鳥','枝豆','日本酒','唐揚げ'].map((t,i)=>vstrip(236+i*30,24,t)).join('')}${lantern(40,40)}
  <g transform="translate(92,0)">${[0,1,2].map(i=>`<rect x="${i*30}" width="27" height="70" fill="#253a73"/>`).join('')}${T(44,40,'居酒屋','font-size="20" fill="#fff" text-anchor="middle"')}</g>`,
  front:()=>`<defs>${wood('#c98a4b','#8f5a2c')}</defs><rect x="0" y="262" width="400" height="58" fill="url(#gc98a4b)"/><rect x="0" y="258" width="400" height="8" fill="#e2a967"/>
  <g transform="translate(345,232)"><rect x="-9" width="18" height="30" rx="3" fill="#f3e3c3" stroke="${LINE}" stroke-width="1.5"/><rect x="-6" y="-6" width="12" height="8" fill="#f3e3c3" stroke="${LINE}" stroke-width="1.5"/></g>`},
 cafe:{wall:()=>`<defs>${glow('#fff2d6',.7)}</defs><rect width="400" height="320" fill="#e9dcc6"/><rect width="400" height="150" fill="#d7c3a3"/>
  <rect x="200" y="20" width="170" height="96" rx="6" fill="#2f3a35" stroke="#5b4a35" stroke-width="5"/>${T(285,46,'MENU','font-size="14" fill="#f4efe6" text-anchor="middle"')}
  ${[['コーヒー','400'],['ラテ','450'],['ケーキ','500']].map((m,i)=>T(214,70+i*16,m[0],'font-size="11" fill="#f4efe6"')+T(356,70+i*16,'¥'+m[1],'font-size="11" fill="#f2c14e" text-anchor="end"')).join('')}
  ${[50,110].map(x=>`<g transform="translate(${x},0)"><line x1="0" x2="0" y1="0" y2="40" stroke="${LINE}" stroke-width="2"/><path d="M-16 40 h32 l-6 16 h-20 z" fill="#2f3a35"/><circle cy="60" r="6" fill="#fff2b0"/></g>`).join('')}
  <rect width="400" height="320" fill="url(#glfff2d6)"/>`,
  front:()=>desk('#6b4a33','#3e2a1c','#8a6446')+`<g transform="translate(345,232)"><path d="M-12 0 h22 l-3 28 h-16 z" fill="#fff" stroke="${LINE}" stroke-width="1.5"/><path d="M10 6 q8 0 6 10 q-2 6 -8 6" stroke="${LINE}" stroke-width="2" fill="none"/></g>`},
 restaurant:{wall:()=>`<defs>${glow('#ffe3b0',.55)}</defs><rect width="400" height="320" fill="#efe2c8"/><rect width="400" height="40" fill="#7a3b2a"/>
  ${[0,1,2,3,4,5,6,7,8,9].map(i=>`<rect x="${i*40}" y="40" width="40" height="175" fill="${i%2?'#e8d9bb':'#efe2c8'}"/>`).join('')}
  <g transform="translate(228,56)"><rect width="150" height="90" fill="#f8f3e7" stroke="${LINE}" stroke-width="2"/>${[0,1,2].map(i=>`<circle cx="${30+i*45}" cy="40" r="15" fill="#fff" stroke="${LINE}" stroke-width="1.5"/><circle cx="${30+i*45}" cy="40" r="9" fill="${['#e9a23b','#c8553d','#7aa05a'][i]}"/>`).join('')}${T(75,78,'本日のおすすめ','font-size="11" fill="#7a3b2a" text-anchor="middle"')}</g>
  ${lantern(40,40,'食','#e9a23b')}<rect width="400" height="320" fill="url(#glffe3b0)"/>`,
  front:()=>desk('#b07a4f','#7a5032','#cf9a6a')+`<g transform="translate(330,240)"><rect x="-6" width="4" height="22" fill="#a46a3b"/><rect x="2" width="4" height="22" fill="#a46a3b"/><ellipse cx="30" cy="20" rx="20" ry="5" fill="#fff" stroke="${LINE}" stroke-width="1.5"/></g>`},
 hotel:{wall:()=>`<defs>${glow('#fff4dc',.7)}</defs><rect width="400" height="320" fill="#e9e1d4"/><rect width="400" height="215" fill="#d9cdb8"/>
  ${[60,140,220,300,380].map(x=>`<rect x="${x-30}" y="0" width="4" height="215" fill="#c4b49a"/>`).join('')}
  <rect x="120" y="40" width="160" height="40" rx="4" fill="#253a73"/>${T(200,66,'RECEPTION  フロント','font-size="13" fill="#f2c14e" text-anchor="middle"')}
  <g transform="translate(330,70)"><rect x="-26" width="52" height="70" fill="#253a73" rx="3"/>${[0,1,2].map(r=>[0,1,2].map(c=>`<circle cx="${-14+c*14}" cy="${16+r*20}" r="3" fill="#f2c14e"/>`).join('')).join('')}</g>
  <g transform="translate(46,120)"><path d="M0 0 q-14 -30 0 -54 q14 24 0 54" fill="#5f8f58"/><path d="M0 0 q20 -26 8 -50" stroke="#5f8f58" stroke-width="8" fill="none"/><rect x="-14" y="0" width="28" height="30" fill="#b07a4f"/></g>
  <rect width="400" height="320" fill="url(#glfff4dc)"/>`,
  front:()=>desk('#3c3a52','#24223a','#8b84a8')+`<g transform="translate(345,240)"><rect x="-14" width="28" height="20" rx="3" fill="#f2c14e" stroke="${LINE}" stroke-width="1.5"/><circle cy="-4" r="6" fill="#d6a832" stroke="${LINE}" stroke-width="1.5"/></g>`},
 taxi:{wall:()=>`<rect width="400" height="320" fill="#30343f"/><path d="M0 0 H400 V150 Q200 110 0 150 Z" fill="#7fb6d9"/>
  ${[[40,60,60],[110,40,80],[300,50,90],[360,70,50]].map(([x,y,h])=>`<rect x="${x}" y="${y+60-h}" width="44" height="${h+40}" fill="#9fc4dc" opacity=".8"/>${[0,1,2].map(i=>`<rect x="${x+8}" y="${y+66-h+i*16}" width="28" height="6" fill="#d6ebf7" opacity=".7"/>`).join('')}`).join('')}
  <path d="M0 150 Q200 110 400 150 V170 H0 Z" fill="#1f222b"/><rect x="186" y="128" width="28" height="14" rx="3" fill="#1f222b"/>`,
  front:()=>`<rect x="0" y="252" width="400" height="68" fill="#262a33"/><rect x="0" y="248" width="400" height="6" fill="#444a57"/>
  <g transform="translate(110,250)"><circle r="34" fill="none" stroke="#15171c" stroke-width="9"/><circle r="7" fill="#15171c"/><path d="M-30 0 H30" stroke="#15171c" stroke-width="7"/></g>
  <g transform="translate(220,262)"><rect x="-26" y="-14" width="52" height="24" rx="4" fill="#15171c"/>${T(0,3,'¥1,500','font-size="12" fill="#ff7a5c" text-anchor="middle"')}</g>`},
 shop:{wall:()=>`<defs>${glow('#ffffff',.6)}</defs><rect width="400" height="320" fill="#f1ece6"/><rect width="400" height="215" fill="#e6ded5"/>
  <line x1="200" y1="40" x2="390" y2="40" stroke="#8c8f96" stroke-width="4"/>${['#c8553d','#3f6fb5','#e9a23b','#5f8f58','#2b2233','#e7b2c4'].map((c,i)=>`<g transform="translate(${215+i*30},40)"><path d="M0 0 v6 M-12 14 L0 6 L12 14" stroke="#8c8f96" stroke-width="2" fill="none"/><path d="M-13 14 h26 l3 60 h-32 z" fill="${c}" stroke="${LINE}" stroke-width="1.2"/></g>`).join('')}
  <g transform="translate(60,30)"><rect width="70" height="110" fill="#fff" stroke="#c9c2b8" stroke-width="3"/><rect x="8" y="8" width="54" height="94" fill="#dfe8ee"/></g>${T(96,170,'SALE','font-size="16" fill="#c8342b" text-anchor="middle"')}
  <rect width="400" height="320" fill="url(#glffffff)"/>`,
  front:()=>desk('#ffffff','#c9c2b8','#e4ddd3')+`<g transform="translate(340,236)"><path d="M-14 4 h28 l-3 24 h-22 z" fill="#c8a56a" stroke="${LINE}" stroke-width="1.5"/><path d="M-7 4 q7 -14 14 0" stroke="${LINE}" stroke-width="2" fill="none"/></g>`},
 konbini:{wall:()=>`<rect width="400" height="320" fill="#f4f6f8"/><rect width="400" height="26" fill="#2f8f5b"/><rect y="26" width="400" height="8" fill="#e9a23b"/><rect y="34" width="400" height="5" fill="#c8342b"/>
  ${T(200,19,'CONVENIENCE STORE','font-size="12" fill="#fff" text-anchor="middle"')}
  ${shelf(214,90,170,['#e9a23b','#c8553d','#3f6fb5','#7aa05a','#e7b2c4','#f2c14e'])}${shelf(214,140,170,['#7aa05a','#3f6fb5','#fff','#c8553d','#e9a23b','#253a73'])}${shelf(214,190,170,['#fff','#c8553d','#f2c14e','#3f6fb5','#7aa05a','#e9a23b'])}
  <g transform="translate(24,60)"><rect width="70" height="150" fill="#dfe8ee" stroke="#9aa3ad" stroke-width="3"/>${[0,1,2,3].map(i=>`<rect x="8" y="${10+i*34}" width="54" height="26" fill="${['#ffd9a0','#c6e3b8','#ffc3b8','#d7e3ff'][i]}"/>`).join('')}${T(35,-6,'HOT','font-size="11" fill="#c8342b" text-anchor="middle"')}</g>`,
  front:()=>desk('#dfe3e8','#9aa3ad','#b8c0c9')+`<g transform="translate(330,226)"><rect x="-22" y="0" width="44" height="34" rx="4" fill="#3b4250"/><rect x="-16" y="5" width="32" height="12" fill="#9be3b0"/>${T(0,14,'680','font-size="10" fill="#15301f" text-anchor="middle"')}</g>`},
 pharmacy:{wall:()=>`<rect width="400" height="320" fill="#f2f7f4"/><rect width="400" height="30" fill="#2f9e6e"/>${T(200,21,'PHARMACY  薬局','font-size="13" fill="#fff" text-anchor="middle"')}
  <g transform="translate(70,95)"><rect x="-26" y="-9" width="52" height="18" fill="#2f9e6e"/><rect x="-9" y="-26" width="18" height="52" fill="#2f9e6e"/></g>
  ${shelf(214,90,170,['#fff','#d7e3ff','#ffc3b8','#fff','#c6e3b8','#fff'])}${shelf(214,140,170,['#ffd9a0','#fff','#d7e3ff','#fff','#ffc3b8','#c6e3b8'])}${shelf(214,190,170,['#fff','#c6e3b8','#fff','#ffd9a0','#d7e3ff','#fff'])}`,
  front:()=>desk('#ffffff','#b8c9c0','#d6e6dd')},
 street:{wall:()=>`<rect width="400" height="320" fill="#bfe0f2"/><circle cx="350" cy="50" r="22" fill="#fff3b0"/>
  ${[[0,70,90,'#d9c9b0'],[90,40,70,'#c7b8a0'],[160,90,80,'#e6d6bd'],[240,55,75,'#d2c2a8'],[315,80,85,'#c9b89c']].map(([x,y,w,c])=>`<rect x="${x}" y="${y}" width="${w}" height="${215-y}" fill="${c}"/>${[0,1,2,3].map(r=>[0,1].map(cc=>`<rect x="${x+12+cc*(w/2-6)}" y="${y+14+r*30}" width="${w/2-24}" height="16" fill="#8fb8d0"/>`).join('')).join('')}`).join('')}
  <g transform="translate(205,92)"><rect x="-3" width="6" height="123" fill="#555"/><rect x="-36" y="0" width="72" height="22" rx="3" fill="#2f6db5"/>${T(0,15,'駅 Station →','font-size="11" fill="#fff" text-anchor="middle"')}</g>`,
  front:()=>`<rect x="0" y="262" width="400" height="58" fill="#9a9ea6"/><rect x="0" y="258" width="400" height="6" fill="#b9bdc4"/>${[0,1,2,3,4,5,6,7].map(i=>`<rect x="${i*52}" y="276" width="30" height="4" fill="#fff" opacity=".6"/>`).join('')}`},
 bakery:{wall:()=>`<defs>${glow('#ffe6b8',.7)}</defs><rect width="400" height="320" fill="#f6ead6"/><rect width="400" height="34" fill="#c0703c"/>${T(200,23,'BAKERY  パン','font-size="14" fill="#fff4dc" text-anchor="middle"')}
  ${[80,140,200].map((y,r)=>`<rect x="214" y="${y}" width="170" height="6" fill="#a8774c"/>${[0,1,2,3,4].map(i=>`<ellipse cx="${232+i*33}" cy="${y-10}" rx="14" ry="10" fill="${['#d9a05b','#c47f3d','#e8be7d'][r]}" stroke="${LINE}" stroke-width="1"/>`).join('')}`).join('')}
  <g transform="translate(60,70)"><rect width="80" height="110" rx="40" fill="#e8d4b4" stroke="#c0703c" stroke-width="4"/><path d="M14 80 q26 -30 52 0" stroke="#c0703c" stroke-width="3" fill="none"/></g><rect width="400" height="320" fill="url(#glffe6b8)"/>`,
  front:()=>desk('#b5865a','#7a5536','#d4a777')+`<g transform="translate(340,240)"><ellipse cx="0" cy="12" rx="30" ry="8" fill="#f4f1ea" stroke="${LINE}" stroke-width="1.5"/><ellipse cx="-8" cy="6" rx="12" ry="8" fill="#d9a05b" stroke="${LINE}" stroke-width="1"/><ellipse cx="10" cy="6" rx="11" ry="8" fill="#c47f3d" stroke="${LINE}" stroke-width="1"/></g>`},
 market:{wall:()=>`<rect width="400" height="320" fill="#bfe0f2"/><rect y="150" width="400" height="70" fill="#d8cdb8"/>
  <path d="M0 40 H400 V70 H0 Z" fill="#fff"/>${[0,1,2,3,4,5,6,7,8,9].map(i=>`<path d="M${i*40} 40 h20 v30 h-20 z" fill="#c8342b"/>`).join('')}${[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19].map(i=>`<path d="M${i*20} 70 q10 12 20 0" fill="${i%2?'#fff':'#c8342b'}"/>`).join('')}
  <g transform="translate(300,110)"><rect x="-40" width="80" height="34" rx="4" fill="#f3e3c3" stroke="${LINE}" stroke-width="1.5"/>${T(0,22,'¥300','font-size="16" fill="#c8342b" text-anchor="middle"')}</g>`,
  front:()=>`<rect x="0" y="248" width="400" height="72" fill="#8a5a33"/>${['#e9452f','#f2a12e','#7aa05a','#e9452f','#f2c14e','#7aa05a','#e9452f'].map((c,i)=>`<g transform="translate(${30+i*56},250)">${[[-10,0],[10,0],[0,-10],[-14,-12],[14,-12]].map(([dx,dy])=>`<circle cx="${dx}" cy="${dy}" r="10" fill="${c}" stroke="${LINE}" stroke-width="1"/>`).join('')}</g>`).join('')}`},
 station:{wall:()=>`<rect width="400" height="320" fill="#dfe3e8"/><rect width="400" height="40" fill="#3b4250"/>
  <g transform="translate(200,20)"><rect x="-120" y="-12" width="240" height="26" rx="3" fill="#15171c"/>${T(-110,6,'5番線','font-size="12" fill="#f2c14e"')}${T(-60,6,'京都 Kyoto','font-size="12" fill="#9be3b0"')}${T(110,6,'12:05','font-size="12" fill="#ff7a5c" text-anchor="end"')}</g>
  <g transform="translate(300,100)"><rect x="-70" y="0" width="140" height="80" fill="#2f6db5" rx="4"/>${T(0,24,'きっぷうりば','font-size="12" fill="#fff" text-anchor="middle"')}${T(0,42,'Tickets','font-size="11" fill="#d6ebf7" text-anchor="middle"')}<rect x="-56" y="50" width="112" height="22" fill="#d6ebf7"/></g>
  <g transform="translate(70,110)"><rect x="-26" y="0" width="52" height="52" rx="26" fill="#2f9e6e"/>${T(0,33,'JR','font-size="16" fill="#fff" text-anchor="middle"')}</g>`,
  front:()=>desk('#9aa3ad','#6b737c','#c4cbd2')+`<rect x="0" y="292" width="400" height="10" fill="#f2c14e"/>`}
};
/* ---------------- characters ---------------- */
const fillEyes=(face,iris)=>{const e=x=>{
  if(face==='happy')return `<path d="M${x-7} 2 Q${x} -7 ${x+7} 2" stroke="${LINE}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
  if(face==='surprised')return `<circle cx="${x}" cy="0" r="7.5" fill="#fff" stroke="${LINE}" stroke-width="2"/><circle cx="${x}" cy="1" r="3.6" fill="${LINE}"/>`;
  return `<ellipse cx="${x}" cy="0" rx="6.5" ry="9" fill="${LINE}"/><ellipse cx="${x}" cy="2" rx="4.5" ry="6" fill="${iris}"/><circle cx="${x-2}" cy="-3" r="2.6" fill="#fff"/><circle cx="${x+2.5}" cy="4" r="1.2" fill="#fff"/>`};
  const brow=face==='unsure'||face==='sorry'?`<path d="M-21 -16 L-9 -13 M21 -16 L9 -13" stroke="${LINE}" stroke-width="2.4" stroke-linecap="round"/>`:face==='surprised'?`<path d="M-21 -19 Q-15 -23 -9 -20 M21 -19 Q15 -23 9 -20" stroke="${LINE}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`
   :`<path d="M-21 -15 Q-15 -19 -9 -16 M21 -15 Q15 -19 9 -16" stroke="${LINE}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
  return brow+e(-15)+e(15)};
const mouth=(face,talk)=>{if(talk)return `<path d="M-7 22 Q0 32 7 22 Z" fill="#8c2b2b" stroke="${LINE}" stroke-width="1.6"/><path d="M-4 27 Q0 30 4 27" fill="#e2716c"/>`;
  if(face==='surprised')return `<ellipse cx="0" cy="25" rx="4" ry="5" fill="#8c2b2b" stroke="${LINE}" stroke-width="1.6"/>`;
  if(face==='unsure'||face==='sorry')return `<path d="M-5 25 Q0 22 5 25" stroke="${LINE}" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  return `<path d="M-6 22 Q0 28 6 22" stroke="${LINE}" stroke-width="2" fill="none" stroke-linecap="round"/>`};
const HAIR={
 bunDark:(acc='')=>`<circle cx="0" cy="-44" r="15" fill="#2b2233" stroke="${LINE}" stroke-width="2"/><path d="M-37 6 Q-42 -40 0 -42 Q42 -40 37 6 L30 -6 Q24 -24 8 -24 Q14 -14 4 -10 Q0 -22 -12 -22 Q-8 -12 -20 -8 Q-24 -18 -30 -8 Z" fill="#2b2233" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/>${acc}`,
 shortDark:(acc='')=>`<path d="M-36 4 Q-42 -42 0 -42 Q42 -42 36 4 L32 -12 L26 -6 L22 -22 L12 -12 L6 -26 L-4 -14 L-12 -26 L-18 -12 L-26 -20 L-30 -6 Z" fill="#26212e" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/>${acc}`,
 spikyBrown:()=>`<path d="M-36 8 Q-44 -38 -4 -42 Q40 -44 38 2 L32 -10 L30 -2 L24 -20 L16 -8 L10 -24 L0 -10 L-8 -26 L-14 -10 L-22 -22 L-28 -4 Z" fill="#a0673e" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/><path d="M-14 -34 Q0 -40 14 -34" stroke="#c98a5a" stroke-width="3" fill="none" stroke-linecap="round"/>`,
 ponyBrown:()=>`<path d="M30 -20 Q62 -10 56 40 Q52 62 40 70 Q46 40 30 10 Z" fill="#8a5232" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/><path d="M-37 14 Q-44 -42 0 -42 Q44 -42 37 14 L32 -4 Q28 -22 12 -26 Q10 -12 -2 -8 Q-2 -22 -16 -24 Q-14 -10 -28 -6 Q-32 -2 -34 8 Z" fill="#8a5232" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/><circle cx="34" cy="-18" r="5" fill="#f2a1b4" stroke="${LINE}" stroke-width="1.5"/>`,
 cap:(base,c,badge='')=>base+`<path d="M-38 -14 Q-36 -50 0 -50 Q36 -50 38 -14 Z" fill="${c}" stroke="${LINE}" stroke-width="2"/><path d="M-40 -14 H42 Q30 -4 -40 -10 Z" fill="#15171c" stroke="${LINE}" stroke-width="2"/>${badge}`,
 bandana:(base,c)=>base+`<path d="M-37 -16 Q0 -40 37 -16 L34 -6 Q0 -26 -34 -6 Z" fill="${c}" stroke="${LINE}" stroke-width="2"/>`};
const headband=`<path d="M-36 -18 Q0 -34 36 -18" stroke="#fff" stroke-width="6" fill="none"/><path d="M-36 -18 Q0 -34 36 -18" stroke="#c8342b" stroke-width="2" fill="none" stroke-dasharray="4 5"/>`;
const badge=(c='#fff')=>`<rect x="14" y="52" width="20" height="12" rx="2" fill="${c}" stroke="${LINE}" stroke-width="1.4"/><rect x="17" y="56" width="14" height="2" fill="#9aa3ad"/>`;
const torso=(c,extra='')=>`<path d="M-48 110 Q-46 40 -22 34 L22 34 Q46 40 48 110 Z" fill="${c}" stroke="${LINE}" stroke-width="2.2"/>${extra}`;
const shirtV=`<path d="M-14 34 L0 62 L14 34" fill="#f3f0ea" stroke="${LINE}" stroke-width="2"/>`;
const ROLE={ /* outfit, sleeve, hair(gender) */
 server:{body:torso('#253a73',shirtV+`<path d="M-22 34 L-6 110 M22 34 L6 110" stroke="#c8342b" stroke-width="5"/>${T(0,96,'祭','font-size="13" fill="#fff" text-anchor="middle"')}`),sleeve:'#253a73',hair:g=>g==='f'?HAIR.bunDark(headband):HAIR.shortDark(headband)},
 cafe:{body:torso('#f3f0ea',`<path d="M-30 60 H30 L34 110 H-34 Z" fill="#7a4b2a" stroke="${LINE}" stroke-width="2"/><path d="M-22 60 L-16 40 M22 60 L16 40" stroke="#7a4b2a" stroke-width="4"/>`),sleeve:'#f3f0ea',hair:g=>g==='f'?HAIR.ponyBrown().replace(/#8a5232/g,'#3b2a2a'):HAIR.shortDark()},
 hotel:{body:torso('#1f2a4d',shirtV+`<path d="M-4 40 L0 70 L4 40 Z" fill="#c8342b"/>`+badge('#f2c14e')),sleeve:'#1f2a4d',hair:g=>g==='f'?HAIR.bunDark():HAIR.shortDark()},
 konbini:{body:torso('#d7ecff',`${[0,1,2,3,4,5].map(i=>`<path d="M${-44+i*16} 44 L${-46+i*16} 110" stroke="#3f6fb5" stroke-width="3"/>`).join('')}<path d="M-14 34 Q0 46 14 34" fill="#fff" stroke="${LINE}" stroke-width="2"/>`+badge()),sleeve:'#d7ecff',hair:g=>g==='f'?HAIR.ponyBrown().replace(/#8a5232/g,'#2b2233'):HAIR.shortDark()},
 driver:{body:torso('#4b5563',shirtV+`<path d="M-4 40 L0 66 L4 40 Z" fill="#253a73"/>`),sleeve:'#4b5563',hair:g=>HAIR.cap(g==='f'?HAIR.bunDark():HAIR.shortDark(),'#4b5563',`<circle cx="0" cy="-34" r="5" fill="#f2c14e" stroke="${LINE}" stroke-width="1.2"/>`)},
 shop:{body:torso('#2b2233',`<path d="M-12 34 Q0 46 12 34" fill="#f8dcc8" stroke="${LINE}" stroke-width="2"/><path d="M-14 36 L0 80 L14 36" stroke="#c8342b" stroke-width="3" fill="none"/><rect x="-8" y="78" width="16" height="12" rx="2" fill="#fff" stroke="${LINE}" stroke-width="1.4"/>`),sleeve:'#2b2233',hair:g=>g==='f'?HAIR.ponyBrown().replace(/#8a5232/g,'#2b2233'):HAIR.shortDark()},
 pharmacist:{body:torso('#ffffff',`<path d="M-14 34 L0 62 L14 34" fill="#7fb6d9" stroke="${LINE}" stroke-width="2"/><path d="M0 62 V110" stroke="#c9c2b8" stroke-width="2"/>`+badge('#c6e3b8')),sleeve:'#ffffff',hair:g=>g==='f'?HAIR.bunDark():HAIR.shortDark()},
 local:{body:torso('#c8553d',`<path d="M-12 34 Q0 48 12 34" fill="#f2f2f2" stroke="${LINE}" stroke-width="2"/>`),sleeve:'#c8553d',hair:g=>g==='f'?HAIR.bunDark():HAIR.shortDark()},
 baker:{body:torso('#ffffff',`<circle cx="-8" cy="56" r="3" fill="${LINE}"/><circle cx="-8" cy="76" r="3" fill="${LINE}"/><circle cx="8" cy="56" r="3" fill="${LINE}"/><circle cx="8" cy="76" r="3" fill="${LINE}"/>`),sleeve:'#ffffff',hair:g=>HAIR.bandana(g==='f'?HAIR.bunDark():HAIR.shortDark(),'#c0703c')},
 vendor:{body:torso('#e9e1d4',`<path d="M-30 56 H30 L34 110 H-34 Z" fill="#2f8f5b" stroke="${LINE}" stroke-width="2"/>`),sleeve:'#e9e1d4',hair:g=>HAIR.bandana(g==='f'?HAIR.bunDark():HAIR.shortDark(),'#253a73')},
 station:{body:torso('#253a73',shirtV+`<path d="M-4 40 L0 66 L4 40 Z" fill="#2f9e6e"/>`+badge()),sleeve:'#253a73',hair:g=>HAIR.cap(g==='f'?HAIR.bunDark():HAIR.shortDark(),'#253a73',`<rect x="-6" y="-40" width="12" height="8" fill="#2f9e6e" stroke="${LINE}" stroke-width="1"/>`)}
};
const TRAVELLER={
 m:{iris:'#2f6b8f',hair:HAIR.spikyBrown,body:torso('#3f8a6b',`<path d="M-12 34 Q0 48 12 34" fill="#f2f2f2" stroke="${LINE}" stroke-width="2"/><path d="M-30 40 L-18 110" stroke="${LINE}" stroke-width="5"/><path d="M-12 34 L-16 62 M12 34 L16 62" stroke="#2f6d54" stroke-width="2"/>`),sleeve:'#3f8a6b'},
 f:{iris:'#4a6b3a',hair:HAIR.ponyBrown,body:torso('#e8705a',`<path d="M-12 34 Q0 48 12 34" fill="#fff6ea" stroke="${LINE}" stroke-width="2"/><path d="M-30 40 L-18 110" stroke="${LINE}" stroke-width="5"/><path d="M-12 34 L-16 62 M12 34 L16 62" stroke="#c4553f" stroke-width="2"/>`),sleeve:'#e8705a'}
};
/* hands and props */
const fist=`<circle r="9" fill="${SKIN}" stroke="${LINE}" stroke-width="2"/>`;
const fingers=n=>fist+[...Array(n)].map((_,i)=>`<rect x="${-3-(n-1)*4+i*8}" y="-30" width="6" height="24" rx="3" fill="${SKIN}" stroke="${LINE}" stroke-width="2" transform="rotate(${(i-(n-1)/2)*9})"/>`).join('');
const open=`<path d="M-8 -6 L14 -14 L16 -8 L18 -2 L16 4 L-6 8 Z" fill="${SKIN}" stroke="${LINE}" stroke-width="2" stroke-linejoin="round"/>`;
const palm=`<path d="M-9 8 L-9 -14 Q-9 -20 -4 -20 L6 -20 Q10 -20 10 -14 L10 8 Z" fill="${SKIN}" stroke="${LINE}" stroke-width="2"/>${[-6,-1,4].map(x=>`<line x1="${x}" y1="-20" x2="${x}" y2="-12" stroke="${LINE}" stroke-width="1.2"/>`).join('')}`;
const PROP={
 umbrella:`<g transform="translate(-6,-6)"><path d="M0 0 L0 -70" stroke="${LINE}" stroke-width="3"/><path d="M-62 -66 Q0 -128 62 -66 Q46 -76 31 -66 Q16 -76 0 -66 Q-16 -76 -31 -66 Q-46 -76 -62 -66Z" fill="#e3432b" stroke="${LINE}" stroke-width="2.5"/><path d="M0 -112 L0 -122" stroke="${LINE}" stroke-width="3"/></g>`,
 menu:`<g transform="rotate(-8)"><rect x="-26" y="-44" width="40" height="54" rx="3" fill="#f3e3c3" stroke="${LINE}" stroke-width="2"/>${T(-6,-26,'MENU','font-size="9" text-anchor="middle" fill="#2a1f24"')}${[-16,-9,-2,5].map(y=>`<line x1="-20" y1="${y}" x2="8" y2="${y}" stroke="#a07c52" stroke-width="2"/>`).join('')}</g>`,
 card:`<g transform="rotate(-12)"><rect x="-22" y="-30" width="38" height="24" rx="3" fill="#3f6fb5" stroke="${LINE}" stroke-width="2"/><rect x="-18" y="-24" width="9" height="7" rx="1" fill="#f2c14e"/></g>`,
 suica:`<g transform="rotate(-12)"><rect x="-22" y="-30" width="38" height="24" rx="3" fill="#7fc97a" stroke="${LINE}" stroke-width="2"/>${T(-3,-14,'IC','font-size="10" fill="#fff" text-anchor="middle"')}</g>`,
 passport:`<g transform="rotate(-10)"><rect x="-20" y="-40" width="30" height="40" rx="3" fill="#7a1f2b" stroke="${LINE}" stroke-width="2"/><circle cx="-5" cy="-24" r="6" fill="none" stroke="#f2c14e" stroke-width="1.6"/></g>`,
 ticket:`<g transform="rotate(-10)"><rect x="-24" y="-24" width="42" height="20" rx="2" fill="#d6ebf7" stroke="${LINE}" stroke-width="2"/><line x1="-14" y1="-16" x2="10" y2="-16" stroke="#2f6db5" stroke-width="2"/></g>`,
 glass:`<g><path d="M-10 -40 h22 l-3 34 h-16 z" fill="#f2c14e" stroke="${LINE}" stroke-width="2"/><rect x="-10" y="-46" width="22" height="9" rx="3" fill="#fff" stroke="${LINE}" stroke-width="2"/></g>`,
 sake:`<g><path d="M-8 -26 h18 l-2 18 h-14 z" fill="#fff" stroke="${LINE}" stroke-width="2"/></g>`,
 receipt:`<g transform="rotate(-6)"><path d="M-14 -40 h26 v34 l-4 -3 l-4 3 l-5 -3 l-4 3 l-5 -3 l-4 3 z" fill="#fff" stroke="${LINE}" stroke-width="2"/>${[-32,-26,-20].map(y=>`<line x1="-9" y1="${y}" x2="7" y2="${y}" stroke="#9aa3ad" stroke-width="2"/>`).join('')}</g>`,
 medicine:`<g transform="rotate(-6)"><rect x="-20" y="-36" width="34" height="26" rx="3" fill="#fff" stroke="${LINE}" stroke-width="2"/><rect x="-6" y="-31" width="6" height="16" fill="#2f9e6e"/><rect x="-11" y="-26" width="16" height="6" fill="#2f9e6e"/></g>`,
 bread:`<ellipse cx="-2" cy="-14" rx="18" ry="11" fill="#d9a05b" stroke="${LINE}" stroke-width="2"/><path d="M-10 -18 q4 -4 8 0 M0 -18 q4 -4 8 0" stroke="#a8774c" stroke-width="2" fill="none"/>`,
 phone:`<rect x="-8" y="-30" width="16" height="30" rx="4" fill="#3b4250" stroke="${LINE}" stroke-width="2"/>`,
 coins:`<circle cx="-6" cy="-12" r="8" fill="#f2c14e" stroke="${LINE}" stroke-width="1.6"/><circle cx="6" cy="-16" r="8" fill="#d9d9d9" stroke="${LINE}" stroke-width="1.6"/>`,
 towel:`<rect x="-22" y="-26" width="36" height="22" rx="4" fill="#fff" stroke="${LINE}" stroke-width="2"/><line x1="-22" y1="-12" x2="14" y2="-12" stroke="#7fb6d9" stroke-width="3"/>`,
 bag:`<path d="M-16 -30 h28 l3 30 h-34 z" fill="#fff" stroke="${LINE}" stroke-width="2"/><path d="M-8 -30 q6 -12 12 0" stroke="${LINE}" stroke-width="2" fill="none"/>`,
 chopsticks:`<path d="M-18 -30 L10 -2 M-12 -34 L14 -6" stroke="#a46a3b" stroke-width="3.5" stroke-linecap="round"/>`,
 shirt:`<path d="M-24 -40 l10 -6 h14 l10 6 l-4 8 h-4 v26 h-18 v-26 h-4 z" fill="#3f6fb5" stroke="${LINE}" stroke-width="2"/>`
};
function arm(c,from,to,hand){const [x1,y1]=from,[x2,y2]=to,mx=(x1+x2)/2+10,my=(y1+y2)/2+8;
  return `<path d="M${x1} ${y1} Q${mx} ${my} ${x2} ${y2}" stroke="${LINE}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M${x1} ${y1} Q${mx} ${my} ${x2} ${y2}" stroke="${c.sleeve}" stroke-width="15.5" fill="none" stroke-linecap="round"/><g transform="translate(${x2},${y2})">${hand}</g>`}
function person(c,x,pose,face,talk,flip,prop){const s=flip?-1:1;let arms='',tilt=0,hy=0,extra='';
  const P=prop&&PROP[prop]?PROP[prop]+fist:'';
  switch(pose){
   case 'bow':tilt=14;hy=8;break;
   case 'nod':tilt=6;hy=3;break;
   case 'sorry':tilt=16;hy=9;extra=`<path d="M40 -26 q6 10 0 14 q-6 -4 0 -14" fill="#9fd3ff" stroke="${LINE}" stroke-width="1.4"/>`;break;
   case 'wave':arms=arm(c,[30,52],[54,-2],`<g transform="rotate(-10)">${palm}</g>`);break;
   case 'two':arms=arm(c,[30,52],[50,10],fingers(2));break;
   case 'three':arms=arm(c,[30,52],[50,10],fingers(3));break;
   case 'point':arms=arm(c,[30,52],[86,56],open);break;
   case 'pointUp':arms=arm(c,[30,52],[70,0],`<g transform="rotate(-40)">${open}</g>`);break;
   case 'ask':arms=arm(c,[30,52],[44,0],`<g transform="rotate(-20)">${open}</g>`);break;
   case 'think':arms=arm(c,[30,52],[14,34],fist);break;
   case 'wait':arms=arm(c,[30,52],[58,20],palm);break;
   case 'give':arms=arm(c,[30,52],[80,52],P||open);break;
   case 'hold':arms=arm(c,[30,52],[62,44],P||fist);break;
   case 'raise':arms=arm(c,[30,52],[56,-6],P||fist);break;
   case 'phone':arms=arm(c,[30,52],[30,8],`<g transform="rotate(20)">${PROP.phone}</g>`+fist);break;
   case 'pray':arms=arm(c,[30,52],[6,46],`<path d="M-5 10 L-5 -18 Q0 -26 5 -18 L5 10 Z" fill="${SKIN}" stroke="${LINE}" stroke-width="2"/>`);break;
   case 'ear':arms=arm(c,[30,52],[40,-14],`<g transform="rotate(-70)">${open}</g>`);break;
   case 'dish':arms=arm(c,[30,52],[78,88],open);break;
  }
  const sweat=(face==='unsure'&&pose!=='sorry')?`<path d="M40 -26 q6 10 0 14 q-6 -4 0 -14" fill="#9fd3ff" stroke="${LINE}" stroke-width="1.4"/>`:'';
  return `<g transform="translate(${x},178) scale(${s},1)"><g transform="rotate(${tilt},0,110)">${c.body}<rect x="-9" y="26" width="18" height="14" fill="${SKIN2}"/>
   <g transform="translate(0,${-12+hy})"><ellipse cx="0" cy="0" rx="34" ry="38" fill="${SKIN}" stroke="${LINE}" stroke-width="2.2"/>
    <g transform="translate(0,6)">${fillEyes(face,c.iris||'#5a3a2a')}<ellipse cx="-21" cy="15" rx="6" ry="3" fill="#f39b9b" opacity=".55"/><ellipse cx="21" cy="15" rx="6" ry="3" fill="#f39b9b" opacity=".55"/>
    <path d="M0 10 l-1.5 5 h3" stroke="${SKIN2}" stroke-width="1.6" fill="none"/>${mouth(face,talk)}</g>${c.hairSvg}${sweat}${extra}</g>${arms}</g></g>`}
/* ---------------- speech bubble ---------------- */
function wrap(t,n=14){const parts=t.replace(/\n/g,'').match(/[^、。！？…]+[、。！？…]*/g)||[t];let out=[],cur='';
  for(const p of parts){if((cur+p).length<=n){cur+=p;continue}if(cur)out.push(cur);cur='';
    if(p.length>n){let r=p;while(r.length>n){let cut=n;if(/^[、。！？…]+$/.test(r.slice(cut)))cut=r.length;out.push(r.slice(0,cut));r=r.slice(cut)}cur=r}else cur=p}
  if(cur)out.push(cur);
  out=out.reduce((a,l)=>{if(a.length&&/^[、。！？…]+$/.test(l))a[a.length-1]+=l;else a.push(l);return a},[]);
  return out.slice(0,3)}
function bubble(text,side,think){const lines=think?['……？']:wrap(text),w=Math.min(250,Math.max(...lines.map(l=>l.length))*15+34),h=lines.length*22+18;
  const x=side==='s'?14:400-14-w,y=10,tx=side==='s'?x+44:x+w-44;
  const tail=think?`<circle cx="${tx}" cy="${y+h+10}" r="5" fill="#fff" stroke="${LINE}" stroke-width="2"/><circle cx="${tx+(side==='s'?-4:4)}" cy="${y+h+22}" r="3" fill="#fff" stroke="${LINE}" stroke-width="2"/>`
    :`<path d="M${tx-10} ${y+h-2} L${tx+(side==='s'?-6:6)} ${y+h+20} L${tx+12} ${y+h-2}" fill="#fff" stroke="${LINE}" stroke-width="2.5" stroke-linejoin="round"/>`;
  return `<g class="cm-b">${tail}<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${Math.min(h/2.2,22)}" fill="#fff" stroke="${LINE}" stroke-width="2.5"/>
   ${think?'':`<rect x="${tx-9}" y="${y+h-5}" width="20" height="6" fill="#fff"/>`}
   ${lines.map((l,i)=>T(x+w/2,y+30+i*22,l.replace(/&/g,'&amp;').replace(/</g,'&lt;'),'font-size="16" fill="#1b1b22" text-anchor="middle"')).join('')}</g>`}
/* ---------------- panel ---------------- */
function svg(d,k,o){const D=DLG[d],S=CMX[d];if(!D||!S)return '';const L=D.lines[k]||D.lines[0],kk=D.lines[k]?k:0,pz=S.p[kk]||['idle','smile'];
  const sp=L.w,bg=BG[S.bg]||BG.izakaya;
  const staff=Object.assign({iris:'#5a3a2a'},ROLE[S.role]||ROLE.local);staff.hairSvg=staff.hair(o.staffGender||'f');
  const you=Object.assign({},TRAVELLER[o.youGender||'m']);you.hairSvg=you.hair();
  /* the non-speaker keeps the last pose they had, so props stay in hand */
  let lastS=['idle','smile'],lastY=['idle','smile'];for(let i=0;i<=kk;i++){const w=D.lines[i].w,p=S.p[i]||['idle','smile'];if(w==='s')lastS=p;else lastY=p}
  const sP=sp==='s'?pz:[['give','hold','raise','phone'].includes(lastS[0])?lastS[0]:'idle','smile',lastS[2]];
  const yP=sp==='y'?pz:[['give','hold','raise','phone'].includes(lastY[0])?lastY[0]:'idle','smile',lastY[2]];
  const hide=o.hideYou&&sp==='y';
  return `<svg viewBox="0 0 400 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${(sp==='s'?'They say: ':'You say: ')+L.en.replace(/"/g,'')}">${bg.wall()}
   <g style="transform-origin:${sp==='s'?'25% 60%':'75% 60%'};transform:scale(1.05)">${person(staff,112,sP[0],sP[1],sp==='s',false,sP[2])}${person(you,298,yP[0],hide?'unsure':yP[1],sp==='y'&&!hide,true,yP[2])}${bg.front()}
   ${(sp==='s'?pz[0]:lastS[0])==='dish'?`<g transform="translate(198,246)"><ellipse cx="0" cy="12" rx="26" ry="7" fill="#f4f1ea" stroke="${LINE}" stroke-width="1.5"/><ellipse cx="0" cy="8" rx="13" ry="5" fill="#6b8f3e"/></g>`:''}</g>
   ${bubble(L.ja,sp,hide)}</svg>`}
/* ---------------- game panels (animated, decorative) ---------------- */
function game(kind,yg,sg){
  const you=Object.assign({},TRAVELLER[yg||'f']);you.hairSvg=you.hair();
  const staff=r=>{const o=Object.assign({iris:'#5a3a2a'},ROLE[r]);o.hairSvg=o.hair(sg||'f');return o};
  const bub=(w,x,y,cls,st)=>`<g class="${cls}" style="${st||''}"><g transform="translate(${x},${y})"><rect x="${-w.length*9-10}" y="-16" width="${w.length*18+20}" height="30" rx="15" fill="#fff" stroke="${LINE}" stroke-width="2"/>${T(0,5,w,'font-size="17" text-anchor="middle" fill="#1b1b22"')}</g></g>`;
  const css=`<style>.gdrop{animation:gfall linear infinite}@keyframes gfall{from{transform:translateY(-40px)}to{transform:translateY(270px)}}
.gwave{animation:gwave 1.6s ease-out infinite;transform-origin:160px 128px}@keyframes gwave{0%{opacity:.9;transform:scale(.6)}100%{opacity:0;transform:scale(1.5)}}
.gblk{animation:gblk 4.8s ease-in infinite}@keyframes gblk{0%{transform:translateY(-170px);opacity:0}8%{opacity:1}22%,86%{transform:none;opacity:1}100%{transform:none;opacity:0}}
.gnum{opacity:0;animation:gnum 4.5s steps(1) infinite}@keyframes gnum{0%,32%{opacity:1}33%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.gdrop,.gwave,.gblk,.gnum{animation:none}.gnum{opacity:0}.gnum.last{opacity:1}}</style>`;
  let body='';
  if(kind==='rain'){
    const words=[['水',60,0],['駅',150,1.2],['ビール',250,.5],['ありがとう',330,1.8],['お茶',100,2.4],['すみません',210,3],['トイレ',300,.9]];
    const rain=Array.from({length:26},(_,i)=>`<line x1="${(i*37)%400}" y1="${(i*53)%220}" x2="${(i*37)%400-6}" y2="${(i*53)%220+16}" stroke="#cfe3f5" stroke-width="2" opacity=".7"/>`).join('');
    body=`<defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6f96"/><stop offset="1" stop-color="#9fb4d3"/></linearGradient></defs>
     <rect width="400" height="240" fill="url(#gsky)"/>${[[0,120,70],[70,95,60],[300,105,100]].map(([x,y,w])=>`<rect x="${x}" y="${y}" width="${w}" height="${240-y}" fill="#7b8bab"/>`).join('')}${rain}
     <g transform="translate(0,-60)">${person(you,200,'raise','happy',false,false,'umbrella')}</g>
     ${words.map(([w,x,d],i)=>bub(w,x,0,'gdrop',`animation-delay:${-d}s;animation-duration:${3.4+(i%3)*.5}s`)).join('')}<rect x="0" y="214" width="400" height="26" fill="#6b7894"/>`;
  }else if(kind==='pick'){
    body=`<g transform="scale(1,.75)">${BG.station.wall()}</g><g transform="translate(0,-62)">${person(staff('station'),110,'idle','happy',true,false)}${person(you,300,'ear','surprised',false,true)}</g>
     ${[0,.5,1].map(d=>`<path class="gwave" style="animation-delay:${d}s" d="M168 112 q12 16 0 32 M182 104 q20 24 0 48" stroke="#e3432b" stroke-width="4" fill="none" stroke-linecap="round"/>`).join('')}
     ${bub('5番線です',112,20,'')}<rect x="0" y="216" width="400" height="24" fill="#f2c14e"/>`;
  }else if(kind==='build'){
    const blk=[['これ',70],['を',140],['ください',232]];
    body=`<rect width="400" height="240" fill="#f6ead6"/><rect y="170" width="400" height="70" fill="#e4d3b4"/>
     <g transform="translate(0,-70) scale(1)">${person(you,345,'think','unsure',false,true)}</g>
     <rect x="20" y="176" width="280" height="10" rx="5" fill="#c9b48e"/>
     ${blk.map(([w,x],i)=>`<g class="gblk" style="animation-delay:${i*.45}s"><rect x="${x-w.length*11-12}" y="132" width="${w.length*22+24}" height="42" rx="8" fill="#fff" stroke="${LINE}" stroke-width="2.5"/>${T(x,161,w,'font-size="21" text-anchor="middle" fill="#1b1b22"')}</g>`).join('')}`;
  }else{
    const nums=['¥150','¥480','¥680'];
    body=`<g transform="scale(1,.75)">${BG.konbini.wall()}</g><g transform="translate(0,-62)">${person(staff('konbini'),95,'idle','smile',true,false)}${person(you,315,'hold','happy',false,true,'coins')}</g>
     <rect x="0" y="196" width="400" height="44" fill="#dfe3e8"/><rect x="0" y="192" width="400" height="6" fill="#b8c0c9"/>
     <g transform="translate(200,150)"><rect x="-58" y="-34" width="116" height="62" rx="8" fill="#3b4250" stroke="${LINE}" stroke-width="2.5"/><rect x="-48" y="-24" width="96" height="40" rx="4" fill="#9be3b0"/>
     ${nums.map((n,i)=>`<g class="gnum${i===2?' last':''}" style="animation-delay:${i*1.5}s">${T(0,6,n,'font-size="24" text-anchor="middle" fill="#15301f"')}</g>`).join('')}</g>`;
  }
  return `<svg viewBox="0 0 400 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-hidden="true">${css}${body}</svg>`}
/* small static scenes: hands-free (listening on the go) and Daily review all caught up */
function scene(kind,yg){
  const you=Object.assign({},TRAVELLER[yg||'f']);you.hairSvg=you.hair();
  if(kind==='listen'){const hx=250,hy=106;
    const notes=[[150,60,'♪'],[110,100,'♫'],[345,52,'♪'],[372,110,'♫']].map(([x,y,n])=>T(x,y,n,'font-size="26" fill="#e3432b"')).join('');
    return `<svg viewBox="0 0 400 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="400" height="200" fill="#bfe0f2"/><circle cx="60" cy="44" r="20" fill="#fff3b0"/>
     <path d="M0 150 Q120 120 240 150 T400 140 V200 H0Z" fill="#8fc48a"/><path d="M0 172 Q200 150 400 176 V200 H0Z" fill="#6aa864"/>
     <path d="M20 186 Q200 170 390 190" stroke="#d9c9a8" stroke-width="10" fill="none" stroke-linecap="round"/>
     <g transform="translate(0,-60)">${person(you,hx,'wave','happy',false,true)}</g>
     <path d="M${hx-37} ${hy} Q${hx} ${hy-62} ${hx+37} ${hy}" stroke="#2b2233" stroke-width="7" fill="none"/>
     <rect x="${hx-46}" y="${hy-6}" width="14" height="26" rx="6" fill="#e3432b" stroke="${LINE}" stroke-width="2"/><rect x="${hx+32}" y="${hy-6}" width="14" height="26" rx="6" fill="#e3432b" stroke="${LINE}" stroke-width="2"/>
     ${notes}</svg>`}
  /* tea: all caught up */
  const cup=`<g transform="translate(286,142)"><path d="M-22 -18 h44 l-5 34 h-34 z" fill="#fff" stroke="${LINE}" stroke-width="2.5"/><path d="M22 -10 q12 0 10 12 q-2 8 -12 8" stroke="${LINE}" stroke-width="2.5" fill="none"/><rect x="-18" y="-15" width="36" height="6" fill="#7aa05a"/>
   ${[-10,2,14].map(x=>`<path d="M${x} -28 q-6 -10 0 -20 q6 -10 0 -20" stroke="#9aa3ad" stroke-width="2.5" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
  return `<svg viewBox="0 0 400 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="400" height="200" fill="#efe2c8"/><rect width="400" height="34" fill="#7a3b2a"/>
   <g transform="translate(40,52)"><rect width="90" height="70" fill="#f8f3e7" stroke="${LINE}" stroke-width="2"/>${T(45,30,'よくできました','font-size="11" text-anchor="middle" fill="#7a3b2a"')}${T(45,56,'✓','font-size="26" text-anchor="middle" fill="#2f9e6e"')}</g>
   <g transform="translate(0,-84)">${person(you,200,'idle','happy',false,true)}</g>
   <rect x="0" y="160" width="400" height="40" fill="#b07a4f"/><rect x="0" y="156" width="400" height="6" fill="#cf9a6a"/>${cup}</svg>`}
/* end-of-session reactions: mood 'great' | 'good' | 'rough', variant 0-2 */
function react(mood,v,yg){
  const you=Object.assign({},TRAVELLER[yg||'f']);you.hairSvg=you.hair();
  const css=`<style>.rpop{animation:rpop .6s cubic-bezier(.3,1.6,.5,1) both}@keyframes rpop{from{transform:scale(.2);opacity:0}to{transform:none;opacity:1}}
.rfall{animation:rfall 2.2s ease-in both}@keyframes rfall{from{transform:translateY(-60px) rotate(0)}to{transform:translateY(240px) rotate(300deg)}}
.rjump{animation:rjump .5s ease-out 3 both;transform-origin:200px 240px}@keyframes rjump{0%,100%{transform:none}50%{transform:translateY(-16px)}}
.rdrip{animation:rdrip 1s linear 3 both}@keyframes rdrip{from{transform:translateY(-10px);opacity:0}30%{opacity:1}to{transform:translateY(40px);opacity:0}}
.rsink{animation:rsink 1.2s ease-out both}@keyframes rsink{from{transform:translateY(-20px)}to{transform:none}}
@media (prefers-reduced-motion:reduce){.rpop,.rfall,.rjump,.rdrip,.rsink{animation:none}.rfall{display:none}}</style>`;
  let bg,fx='',who='';
  if(mood==='great'){
    bg=['#ffe9a8','#d8ecff','#ffd9e4'][v%3];
    const cols=['#e3432b','#f2c14e','#3f6fb5','#2f9e6e','#e7b2c4'];
    fx=Array.from({length:22},(_,i)=>`<rect class="rfall" style="animation-delay:${(i%7)*.12}s" x="${(i*53)%390}" y="${(i*29)%60}" width="10" height="6" rx="1" fill="${cols[i%5]}" transform="rotate(${i*37} ${(i*53)%390} ${(i*29)%60})"/>`).join('')
      +[[70,60],[330,70]].map(([x,y],k)=>`<g class="rpop" style="animation-delay:${.2+k*.3}s;transform-origin:${x}px ${y}px">${Array.from({length:10},(_,i)=>{const a=i*36*Math.PI/180;return `<line x1="${x}" y1="${y}" x2="${(x+Math.cos(a)*28).toFixed(1)}" y2="${(y+Math.sin(a)*28).toFixed(1)}" stroke="${cols[(i+k)%5]}" stroke-width="4" stroke-linecap="round"/>`}).join('')}</g>`).join('');
    who=`<g class="rjump"><g transform="translate(0,-50)">${person(you,200,v===1?'two':'raise','happy',true,true,v===2?'glass':null)}</g></g>`;
  }else if(mood==='good'){
    bg=['#e3f3e6','#eef1fb','#fff3dc'][v%3];
    fx=`<g class="rpop" style="transform-origin:320px 70px">${T(320,82,'◎','font-size="54" text-anchor="middle" fill="#e3432b"')}</g>`;
    who=`<g transform="translate(0,-50)">${person(you,200,v===1?'wave':'bow','happy',true,true)}</g>`;
  }else{
    bg=['#dfe3ea','#e6e1ea','#e2e6e2'][v%3];
    const cloud=`<g class="rsink"><g transform="translate(200,30)"><ellipse cx="-30" cy="10" rx="34" ry="22" fill="#8c95a6"/><ellipse cx="10" cy="0" rx="40" ry="28" fill="#8c95a6"/><ellipse cx="44" cy="14" rx="28" ry="18" fill="#8c95a6"/><rect x="-50" y="10" width="110" height="22" rx="11" fill="#8c95a6"/></g></g>`;
    const drips=[[170,0],[200,.3],[232,.6],[186,.15],[218,.45]].map(([x,d])=>`<path class="rdrip" style="animation-delay:${d}s" d="M${x} 66 q5 9 0 13 q-5 -4 0 -13" fill="#6fa8dc"/>`).join('');
    fx=cloud+drips;
    who=`<g transform="translate(0,-40)">${person(you,200,v===1?'think':'sorry',v===1?'unsure':'sorry',false,true)}</g>`;
  }
  return `<svg viewBox="0 0 400 220" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${css}<rect width="400" height="220" fill="${bg}"/>${fx}${who}<rect y="204" width="400" height="16" fill="rgba(0,0,0,.08)"/></svg>`}
return {svg,game,scene,react};
})();
