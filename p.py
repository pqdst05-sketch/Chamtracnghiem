s=open('index.html',encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:80],s.count(a)); s=s.replace(a,b)
# --- sửa xung đột lớp CSS .sc (mũi tên danh sách) do thẻ điểm v39
rep("\n.sc{--c:#1d6fe0;border-radius:18px;","\n.scd{--c:#1d6fe0;border-radius:18px;")
rep(".sc i{display:block;",".scd i{display:block;")
rep(".sc u{display:block;",".scd u{display:block;")
rep("h('div',{class:'sc',style:'--c:'+col},","h('div',{class:'scd',style:'--c:'+col},")
# --- Nhân bản đợt sang lớp khác (hộp thoại chọn lớp)
rep("function examHead(E){",r"""function cloneExam(E,pre){
  const sel=new Set(pre||[]),nameInp=h('input',{value:E.name+' (bản sao)'});let close;
  const paint=(b,id)=>{const on=sel.has(id);b.style.background=on?'#1d6fe0':'';b.style.color=on?'#fff':''};
  const chips=S.rooms.map(z=>{const b=h('button',{class:'ch',style:'min-width:auto;padding:7px 14px;margin:0 6px 6px 0',onclick:()=>{sel.has(z.id)?sel.delete(z.id):sel.add(z.id);paint(b,z.id)}},z.name);paint(b,z.id);return b});
  close=modal(h('b',{},'Nhân bản đợt «'+E.name+'»'),h('div',{class:'muted',style:'margin:6px 0'},'Sao chép phiếu, số câu, điểm và đáp án sang đợt mới. Chọn lớp cho đợt mới (không chọn = tất cả lớp).'),
    h('div',{style:'text-align:left'},chips.length?chips:h('div',{class:'muted'},'Chưa có lớp nào.')),h('label',{class:'f',style:'text-align:left;display:block;margin-top:6px'},'Tên đợt mới'),nameInp,
    h('button',{class:'b p',style:'background:#1d6fe0;color:#fff',onclick:async()=>{const n=nameInp.value.trim();if(!n)return;const c=JSON.parse(JSON.stringify(E));c.id=uid();c.name=n;c.rooms=[...sel];S.exams.push(c);S.curExam=c.id;await saveS();close();go('exam',c.id)}},'Tạo bản sao'),h('button',{class:'b',onclick:()=>close()},'Hủy'))}
function examHead(E){""")
a=s.index("bs('Nhân bản đợt',async()=>{");b=s.index("go('exam',c.id)}}),",a)+len("go('exam',c.id)}}),")
s=s[:a]+"bs('Nhân bản đợt sang lớp khác',()=>cloneExam(E,E.rooms||[])),"+s[b:]
# --- trang chủ Quản lý: lọc theo lớp
rep("let mg={v:'home',id:null};","let mg={v:'home',id:null},mgRoomF='';")
rep("'+ Thêm lớp / phòng thi'),h('div',{class:'ph'},'2. Đợt kiểm tra'));\n  S.exams.forEach(e=>root.append(row(","""'+ Thêm lớp / phòng thi'),h('div',{class:'ph'},'2. Đợt kiểm tra'));
  if(!S.rooms.find(z=>z.id===mgRoomF))mgRoomF='';
  if(S.rooms.length)root.append(h('label',{class:'f'},'Xem theo lớp / phòng'),sel([['','Tất cả các đợt'],...S.rooms.map(z=>[z.id,z.name])],mgRoomF,v=>{mgRoomF=v;render()}));
  const exs=S.exams.filter(e=>!mgRoomF||!(e.rooms&&e.rooms.length)||e.rooms.includes(mgRoomF));
  if(mgRoomF)root.append(h('div',{class:'muted',style:'margin:2px 2px 6px'},`Lớp ${roomName(mgRoomF)}: ${exs.length} đợt (gồm các đợt áp dụng cho tất cả lớp).`));
  exs.forEach(e=>root.append(row(""")
rep("if(n){const e=newExam(n,ex().tpl);S.exams.push(e);S.curExam=e.id;await saveS();go('exam',e.id)}}},'+ Thêm đợt kiểm tra'),","if(n){const e=newExam(n,ex().tpl);if(mgRoomF)e.rooms=[mgRoomF];S.exams.push(e);S.curExam=e.id;await saveS();go('exam',e.id)}}},mgRoomF?'+ Thêm đợt cho lớp '+roomName(mgRoomF):'+ Thêm đợt kiểm tra'),")
# --- màn của lớp: các đợt kiểm tra của lớp này
rep("    h('div',{class:'ph'},'Danh sách học sinh · ',cnt),list,","""    h('div',{class:'ph'},'Các đợt kiểm tra của lớp này'),exl,
    h('button',{class:'b p',onclick:async()=>{const n=await ask('Tên đợt kiểm tra mới cho lớp '+z.name,{input:'',ph:'vd: Kiểm tra giữa kỳ 1'});if(n){const e=newExam(n,ex().tpl);e.rooms=[z.id];S.exams.push(e);S.curExam=e.id;await saveS();go('exam',e.id)}}},'+ Thêm đợt cho lớp này'),
    h('div',{class:'ph'},'Danh sách học sinh · ',cnt),list,""")
rep("function vRoom(z){z.students=z.students||[];let pend=null;","""function vRoom(z){z.students=z.students||[];let pend=null;
  const exl=h('div',{}),paintEx=async()=>{let all=[];try{all=await allBai()}catch(e){}
    const mine=S.exams.filter(e=>!(e.rooms&&e.rooms.length)||e.rooms.includes(z.id));
    exl.replaceChildren(...(mine.length?mine.map(e=>{const C=cfgOf(e),mx=OMR.maxTotalScore(C),rs=all.filter(r=>r.examId===e.id&&r.roomId===z.id);let sum=0,n=0;rs.forEach(r=>{const k=e.keys[r.made];if(k){sum+=RG(r.res,C,k).total;n++}});
      return h('div',{class:'it',onclick:()=>go('exam',e.id)},h('div',{},h('div',{class:'n'},e.name),h('div',{class:'s'},`${rs.length} bài đã chấm`+(n?` · TB ${BAI.fmt(Math.round(sum/n*100)/100)}/${BAI.fmt(mx)}`:'')+` · ${Object.keys(e.keys).length} mã đề`+(e.rooms&&e.rooms.length?'':' · áp dụng tất cả lớp'))),
        h('button',{class:'b sm',style:'margin:0 6px 0 auto;width:auto',onclick:ev=>{ev.stopPropagation();cloneExam(e,[z.id])}},'Nhân bản'),h('div',{class:'sc',style:'color:var(--mute)'},'›'))}):[h('div',{class:'muted'},'Lớp này chưa có đợt kiểm tra nào.')]))};""")
rep("  fill();return r}\nasync function vManage(){","  fill();paintEx();return r}\nasync function vManage(){")
open('index.html','w',encoding='utf-8').write(s)
w=open('sw.js').read().replace('2026-12-19o','2026-12-19p');open('sw.js','w').write(w)
