
/* ---- staff lines ("What did they say?"): staff speak in the other voice, replies in yours ---- */
const STAFF=__STAFF__;
const STF=STAFF.map(([id,r])=>({x:byId[id],r:r.map(i=>byId[i]).filter(Boolean)})).filter(s=>s.x);
const STFby=Object.fromEntries(STF.map(s=>[s.x.id,s]));
const HFSU=__HFSU__;
const OVk=()=>st.voice==='m'?'f':'m';
function sayStaff(id,slow){la.pause();const v=OVk(),o=OFF[slow?'d':'p'][v][id];if(o)clip('phrases'+(v==='m'?'-m':'')+(slow?'-md':'')+'.mp3',o)}
/* ---- signs ---- */
const SGN=__SIGNS__;
const SGG=__SGG__;
const SGOFF=__SGOFF__;
var SQ={on:false};
const saySign=id=>{la.pause();const o=SGOFF[st.voice][id];if(o)clip('signs'+VP()+'.mp3',o)};
