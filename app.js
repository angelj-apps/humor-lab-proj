const seeds = [
  ["The couch search","Campus spaces","A student wants a comfortable seat after studying in Butler.","Finding a couch on campus is my new independent research project.","Columbia announces a task force to investigate the possibility of soft seating by 2038."],
  ["Finals and the holidays","Academics","An exam runs late enough to complicate a student's holiday travel.","My finals schedule has entered a committed relationship with my flight itinerary.","The University is pleased to offer students an immersive holiday experience in the examination hall."],
  ["The campus film set","Campus life","A student walking to class is redirected by a film crew.","I went to class and apparently missed my casting call.","Columbia introduces a new pedestrian curriculum, featuring mandatory detours and a minor in background acting."],
  ["The registration puzzle","Academics","A student cannot register because the system does not recognize a prerequisite.","I have completed the prerequisite for understanding why I cannot take the course.","The registrar has introduced a prerequisite for viewing prerequisites. Enrollment opens next semester."],
  ["The shared gym","Campus spaces","A shared weight room is reserved for a small private class.","Today my workout was waiting outside the workout room.","The gym announces expanded access to the experience of looking through the door."],
  ["The campus club dilemma","Campus life","A student has to choose between two unusually specific campus clubs.","I need to update my résumé before joining the professional Roblox club.","The new Society for Professional Leisure requires three references and a summer internship."],
  ["The advising chatbot","Academics","A student builds a virtual advisor after struggling to get advising help.","My backup plan for academic advising is to become an engineer.","The advising office is delighted to announce its new automated response: please contact your advisor."],
  ["The graduation dinner","Campus life","A student receives a graduation dinner invitation without a time.","Graduation is confirmed. The concept of time is still under review.","The University invites all graduates to a ceremonial celebration at a time to be determined after graduation."]
];
const key = "campus-humor-workbench-v1";
let data = seeds.map(([title,category,summary,a,b],i)=>({id:i,title,category,summary,a,b,ra:"",rb:"",example:true}));
try {
  const saved = JSON.parse(localStorage.getItem(key));
  if(Array.isArray(saved) && saved.length && saved.every(s=>s && typeof s.title==="string" && typeof s.summary==="string")) data=saved;
} catch {}
let current=0;
const el=id=>document.getElementById(id);
function save(){
  try { localStorage.setItem(key,JSON.stringify(data)); return true; }
  catch { el("status").textContent="Storage is unavailable. Export your work before closing."; return false; }
}
function render(){
  const s=data[current];
  el("list").replaceChildren();
  data.forEach((item,i)=>{
    const button=document.createElement("button");
    button.textContent=item.title;
    button.setAttribute("aria-current",String(i===current));
    button.onclick=()=>{current=i;el("status").textContent="";render();};
    el("list").append(button);
  });
  const values={category:s.category+(s.example?" · Example captions":" · Added captions"),title:s.title,summary:s.summary,captionA:s.a,captionB:s.b,
    promptA:"Write one short, understated observational caption about this campus situation. Return only the caption. Situation: "+s.summary,
    promptB:"Write one short fictional university announcement using deadpan institutional satire about this situation. Return only the caption. Situation: "+s.summary};
  Object.entries(values).forEach(([id,value])=>el(id).textContent=value);
  [["ratingA","ra"],["ratingB","rb"]].forEach(([id,field])=>{
    const group=el(id);
    group.querySelectorAll("button").forEach(b=>b.remove());
    for(let n=1;n<=5;n++){
      const b=document.createElement("button");
      b.type="button";b.textContent=String(n);
      b.setAttribute("aria-label","Rate "+(field==="ra"?"dry observation":"institutional satire")+" "+n+" out of 5");
      b.setAttribute("aria-pressed",String(s[field]===String(n)));
      b.onclick=()=>{
        s[field]=String(n);
        group.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));
        el("status").textContent=save()?"Rating saved.":"Storage unavailable. Export your work.";
      };
      group.append(b);
    }
  });
}
el("promptBtn").onclick=()=>{
  const panel=el("prompts");
  panel.hidden=!panel.hidden;
  el("promptBtn").setAttribute("aria-expanded",String(!panel.hidden));
};
el("add").onclick=()=>el("dialog").showModal();
el("cancel").onclick=()=>el("dialog").close();
el("form").onsubmit=e=>{
  e.preventDefault();
  const [title,summary,a,b]=["newTitle","newSummary","newA","newB"].map(id=>el(id).value.trim());
  if(!title||!summary||!a||!b)return;
  data.push({id:Date.now(),title,summary,a,b,category:"Custom scenario",ra:"",rb:"",example:false});
  current=data.length-1;
  el("dialog").close();el("form").reset();render();
  el("status").textContent=save()?"Scenario saved.":"Storage unavailable. Export your work.";
};
el("export").onclick=()=>{
  const quote=v=>'"'+String(v??"").replace(/"/g,'""')+'"';
  const rows=[["Scenario","Summary","Caption source","Dry caption","Dry humor rating","Satire caption","Satire humor rating"],...data.map(s=>[s.title,s.summary,s.example?"Illustrative example":"User supplied",s.a,s.ra,s.b,s.rb])];
  const blob=new Blob([rows.map(r=>r.map(quote).join(",")).join("\r\n")],{type:"text/csv;charset=utf-8"});
  const url=URL.createObjectURL(blob);
  const a=document.createElement("a");a.href=url;a.download="campus-humor-ratings.csv";a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
  el("status").textContent="CSV export prepared.";
};
render();
