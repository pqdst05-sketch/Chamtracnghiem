s=open('index.html',encoding='utf-8').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:90],s.count(a)); s=s.replace(a,b)
# ---- 1. Tự xoay phiếu 90° khi không thấy 4 góc theo chiều dọc
rep("      try { return scanImage0(bgr, tpl, cfg, keys, detectCore, name); } finally { if (small) small.delete(); }",
"""      try {
        const o = scanImage0(bgr, tpl, cfg, keys, detectCore, name);
        if (o.status !== 'ok') { // phiếu chụp ngang: xoay 90° rồi thử lại (chiều 180° đã có bước tự xoay)
          const rt = new cv.Mat();
          try { cv.transpose(bgr, rt); cv.flip(rt, rt, 1); const o2 = scanImage0(rt, tpl, cfg, keys, detectCore, name); if (o2.status === 'ok') { o2.rotated90 = true; return o2; } }
          catch (e) { /* giữ kết quả ban đầu */ } finally { rt.delete(); }
        }
        return o;
      } finally { if (small) small.delete(); }""")
rep("const r=detectCore(gray,sw,sh,ar);if(r.ok)missN=0;","let r=detectCore(gray,sw,sh,ar);if(!r.ok){const r2=detectCore(gray,sw,sh,1/ar);if(r2.ok)r=r2}if(r.ok)missN=0;")
rep("if(o.rotated)e.msg+=' · đã tự xoay phiếu 180°';","if(o.rotated)e.msg+=' · đã tự xoay phiếu 180°';if(o.rotated90)e.msg+=' · đã tự xoay phiếu 90°';")
# ---- 2. Đọc điểm bằng giọng nói
rep("async function loadSeen(E){","""/** Đọc số bằng tiếng Việt: 8,25 → "tám phẩy hai mươi lăm". */
const VD=['không','một','hai','ba','bốn','năm','sáu','bảy','tám','chín'];
function viet2(n){if(n<10)return VD[n];if(n<20)return 'mười'+(n%10?' '+(n%10===5?'lăm':VD[n%10]):'');const t=Math.floor(n/10),u=n%10;return VD[t]+' mươi'+(u?' '+(u===1?'mốt':u===5?'lăm':VD[u]):'')}
function vietNum(n){n=Math.round(n*100)/100;const [i,f]=String(Math.abs(n)).split('.');let t=+i<100?viet2(+i):[...i].map(c=>VD[+c]).join(' ');
  if(f)t+=' phẩy '+(f.length===1?VD[+f]:(f[0]==='0'?'không '+VD[+f[1]]:viet2(+f)));return(n<0?'âm ':'')+t}
function sayText(t){try{if(!S.voice||!('speechSynthesis' in window))return;const u=new SpeechSynthesisUtterance(t);u.lang='vi-VN';const v=(speechSynthesis.getVoices()||[]).find(x=>/^vi/i.test(x.lang));if(v)u.voice=v;u.rate=1.05;speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}}
function sayResult(L){if(!S.voice)return;const who=L.name||('số báo danh '+String(L.sbd||'').split('').map(c=>/\\d/.test(c)?VD[+c]:'chưa rõ').join(' '));
  let t=who+'. ';if(!L.hasKey)t+='Chưa có đáp án cho mã đề này.';else t+=vietNum(L.score)+' điểm.';if(L.dup)t+=' Trùng số báo danh.';else if(L.notIn)t+=' Số báo danh không có trong lớp.';else if(L.review)t+=' Cần soát lại.';sayText(t)}
const voiceBtn=cls=>{const b=h('button',{class:cls||'b sm',onclick:()=>{S.voice=!S.voice;saveS();b.textContent=S.voice?'🔊 Đọc điểm: Bật':'🔇 Đọc điểm: Tắt';if(S.voice)sayText('Đã bật đọc điểm bằng giọng nói');else try{speechSynthesis.cancel()}catch(e){}}},S.voice?'🔊 Đọc điểm: Bật':'🔇 Đọc điểm: Tắt');return b};
async function loadSeen(E){""")
rep("lastScan={id:newId,ok:","if(!(prog&&prog.total>3))sayResult({name:nm,sbd:R.sbd,hasKey:!!k,score:sc.total,dup,notIn,review:real.length>0});lastScan={id:newId,ok:")
rep("    pcard,\n    h('div',{class:'tb'},...[['fast','Chấm nhanh']","    pcard,voiceBtn('b sm'),\n    h('div',{class:'tb'},...[['fast','Chấm nhanh']")
open('index.html','w',encoding='utf-8').write(s)
w=open('sw.js').read().replace('2026-12-19v','2026-12-19w');open('sw.js','w').write(w)
