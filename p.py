s=open('index.html',encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:90],s.count(a)); s=s.replace(a,b)
# ---- bộ nhớ đệm SBD đã chấm: Map(SBD -> lớp)
rep("let dirty=0,sync=null,seenC=null,listOrder=[];","let dirty=0,sync=null,seenC=null,seenLoading=false,listOrder=[];")
rep("let seen;if(seenC&&seenC.id===E.id)seen=seenC.set;else{seen=new Set((await allBai()).filter(x=>x.examId===E.id).map(x=>x.sbd));seenC={id:E.id,set:seen}}","if(!(seenC&&seenC.id===E.id))await loadSeen(E);const seen=seenC.set")
rep("const dup=!/\\?/.test(R.sbd)&&!!R.sbd&&seen.has(R.sbd);","const dup=!/\\?/.test(R.sbd)&&!!R.sbd&&seen.has(nk(R.sbd));")
rep("await addBai({ts:Date.now(),name:f.name,","const newId=await addBai({ts:Date.now(),name:f.name,")
rep("img:blob});if(R.sbd)seen.add(R.sbd);c.width=c.height=0;","img:blob});if(R.sbd)seen.set(nk(R.sbd),room);e.id=newId;c.width=c.height=0;")
# ---- tên học sinh, cảnh báo SBD không có trong lớp
rep("const k=E.keys[R.made],sc=RG(R,C,k),real=R.warnings.filter(w=>!/Không tìm thấy đáp án/.test(w));","const k=E.keys[R.made],sc=RG(R,C,k),real=R.warnings.filter(w=>!/Không tìm thấy đáp án/.test(w)),roster=stuMap(E,room),hasR=Object.keys(roster).length>0,stu=roster[nk(R.sbd||'')],notIn=hasR&&!stu&&!!R.sbd&&!/\\?/.test(R.sbd),nm=stu?stu.name:'';")
rep("e.msg=`SBD ${R.sbd||'?'} · mã đề","e.msg=(nm?nm+' · ':'')+`SBD ${R.sbd||'?'} · mã đề")
rep("if(dup){e.msg='⚠ TRÙNG SBD (đã chấm trước đó) · '+e.msg;e.cls='bad'}lastScan={ok:!dup&&!real.length&&!!k,big:(k?fmt(sc.total):'–'),note:'SBD '+(R.sbd||'?')+(dup?' · TRÙNG':real.length?' · cần soát':'')};",
"if(dup){e.msg='⚠ TRÙNG SBD (đã chấm trước đó) · '+e.msg;e.cls='bad'}if(notIn){e.msg+=' · ⚠ SBD không có trong danh sách lớp';e.cls='bad'}lastScan={id:newId,ok:!dup&&!notIn&&!real.length&&!!k,big:(k?fmt(sc.total):'–'),name:nm,note:(nm?'':'SBD '+(R.sbd||'?'))+(nm?'SBD '+(R.sbd||'?'):'')+(dup?' · TRÙNG':notIn?' · KHÔNG CÓ TRONG LỚP':real.length?' · cần soát':'')};")
# ---- hàm tiến độ
rep("// ---- các màn hình\nfunction vCap(){","""async function loadSeen(E){let recs=[];try{recs=(await allBai()).filter(x=>x.examId===E.id)}catch(e){}seenC={id:E.id,set:new Map(recs.map(x=>[nk(x.sbd||''),x.roomId]))}}
function progOf(E,rf){if(!(seenC&&seenC.id===E.id))return null;const roster=Object.values(stuMap(E,rf)),set=seenC.set;if(!roster.length)return{done:set.size,total:0,missing:[],extra:0};
  let done=0;const missing=[],keys=new Set();roster.forEach(st=>{const k=nk(st.sbd);keys.add(k);set.has(k)?done++:missing.push(st)});let extra=0;set.forEach((room,k)=>{if((!rf||room===rf)&&k&&!/\\?/.test(k)&&!keys.has(k))extra++});return{done,total:roster.length,missing,extra}}
// ---- các màn hình
function vCap(){""")
rep("function vCap(){let E=ex();const rf=S.curRoom,exs=S.exams.filter(e=>!rf||!(e.rooms&&e.rooms.length)||e.rooms.includes(rf));if(rf&&exs.length&&!exs.some(e=>e.id===E.id)){S.curExam=exs[0].id;E=ex()}",
"""function vCap(){let E=ex();const rf=S.curRoom,exs=S.exams.filter(e=>!rf||!(e.rooms&&e.rooms.length)||e.rooms.includes(rf));if(rf&&exs.length&&!exs.some(e=>e.id===E.id)){S.curExam=exs[0].id;E=ex()}
  if(!(seenC&&seenC.id===E.id)&&!seenLoading){seenLoading=true;const E0=E;loadSeen(E0).catch(()=>{seenC={id:E0.id,set:new Map()}}).finally(()=>{seenLoading=false;if(tab==='cap')render()})}
  const pg=progOf(E,rf),pcard=pg?h('div',{class:'box'},h('b',{},pg.total?`Tiến độ ${rf?roomName(rf):'tất cả các lớp'}: ${pg.done} / ${pg.total} học sinh`:`Đã chấm ${pg.done} bài trong đợt này`),
    pg.total?h('div',{style:'height:10px;border-radius:6px;background:var(--line);overflow:hidden;margin:8px 0'},h('div',{style:`height:100%;width:${Math.round(100*pg.done/pg.total)}%;background:var(--tc)`})):'',
    pg.extra?h('div',{class:'muted'},`${pg.extra} bài có SBD không có trong danh sách lớp`):'',
    pg.missing.length?h('details',{},h('summary',{style:'cursor:pointer;font-weight:800;color:var(--tc)'},`Còn thiếu ${pg.missing.length} học sinh, bấm để xem`),h('div',{style:'margin-top:6px;line-height:1.7'},...pg.missing.map(st=>h('div',{},h('b',{},st.sbd),' · '+(st.name||'(chưa có tên)'))))):(pg.total?h('div',{style:'color:#1f8a5b;font-weight:800'},'Đã chấm đủ cả lớp ✓'):'')):'';""")
rep("    h('div',{class:'tb'},...[['fast','Chấm nhanh']","    pcard,\n    h('div',{class:'tb'},...[['fast','Chấm nhanh']")
# ---- nút huỷ ở nhật ký chấm
rep("log.map(e=>h('div',{class:'box '+e.cls},h('b',{},e.name),h('div',{},e.msg))))}","log.map(e=>h('div',{class:'box '+e.cls},h('b',{},e.name),h('div',{},e.msg),e.id&&!e.cancelled?h('button',{class:'b sm del',style:'width:auto;margin-top:6px',onclick:async()=>{await delBai(e.id);e.cancelled=true;e.msg='Đã huỷ bài này (không lưu).';e.cls='';render()}},'Huỷ bài này'):'')))}")
# ---- camera: tên, nút huỷ, tiến độ
rep("if(lastScan){const p=h('div',{style:'position:absolute;left:50%;top:35%;transform:translate(-50%,-50%);color:#fff;border-radius:16px;padding:14px 28px;text-align:center;font-size:22px;background:'+(lastScan.ok?'#1f8a5bee':'#b3263eee')},h('div',{style:'font-size:56px;font-weight:700'},lastScan.big),lastScan.note);root.append(p);setTimeout(()=>p.remove(),1800)}done++;st.textContent=`Đã chấm ${done} bài. ${log[0]?log[0].msg:''} — đưa phiếu tiếp theo vào khung`",
"""if(lastScan){const L0=lastScan,p=h('div',{style:'position:absolute;left:50%;top:32%;transform:translate(-50%,-50%);color:#fff;border-radius:16px;padding:14px 22px;text-align:center;font-size:20px;min-width:240px;max-width:90%;background:'+(L0.ok?'#1f8a5bee':'#b3263eee')},L0.name?h('div',{style:'font-size:24px;font-weight:800'},L0.name):'',h('div',{style:'font-size:52px;font-weight:700;line-height:1.1'},L0.big),h('div',{},L0.note),
    L0.id?h('button',{style:'margin-top:10px;background:#fff3;color:#fff;border:1.5px solid #fff9;border-radius:10px;padding:8px 16px;font:inherit;font-size:15px;font-weight:700',onclick:async()=>{await delBai(L0.id);p.remove();done=Math.max(0,done-1);const le=log.find(x=>x.id===L0.id);if(le){le.cancelled=true;le.msg='Đã huỷ bài này (không lưu).';le.cls=''}st.textContent='Đã huỷ bài vừa chấm. Đưa phiếu vào khung để chấm lại'}},'Huỷ bài vừa chấm'):'');root.append(p);setTimeout(()=>p.remove(),4000)}done++;const gp=progOf(ex(),S.curRoom);st.textContent=`Đã chấm ${done} bài.`+(gp&&gp.total?` Lớp: ${gp.done}/${gp.total}.`:'')+` ${log[0]?log[0].msg:''} — đưa phiếu tiếp theo vào khung`""")
open('index.html','w',encoding='utf-8').write(s)
w=open('sw.js').read().replace('2026-12-19t','2026-12-19u');open('sw.js','w').write(w)
