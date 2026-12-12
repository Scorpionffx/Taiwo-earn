import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Taiwo Earn - V22 Founder Only", page_icon="💰", layout="centered")
st.markdown("<style>#MainMenu, footer, header {visibility: hidden;} .block-container{padding:0 !important;}</style>", unsafe_allow_html=True)
html_code = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Taiwo Earn V22 - Founder Only</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:'Inter',-apple-system,Segoe UI,Roboto,sans-serif}
body{background:#0F172A;color:#F1F5F9;min-height:100vh}
.top{padding:20px 18px 10px;display:flex;justify-content:space-between;align-items:center}
.logo{font-size:24px;font-weight:900;cursor:pointer}.logo span{color:#38BDF8}
.badge{background:#1E293B;padding:7px 12px;border-radius:100px;font-size:12px;color:#94A3B8}
.hero{margin:14px 18px;background:linear-gradient(135deg,#0EA5E9,#7C3AED);padding:22px;border-radius:20px}
.hero h2{font-size:22px;line-height:1.2}.hero p{font-size:13px;opacity:.9;margin-top:8px;line-height:1.5}
.hero-btn{margin-top:16px;background:white;color:#0F172A;border:none;padding:12px 18px;border-radius:12px;font-weight:800;width:100%;cursor:pointer}
.card{margin:12px 18px;background:#1E293B;border:1px solid #334155;padding:16px;border-radius:18px}
.card h3{font-size:15px}.card p{font-size:12.5px;color:#94A3B8;margin-top:6px;line-height:1.5}
.progress{height:8px;background:#0F172A;border-radius:100px;margin-top:12px;overflow:hidden}
.progress i{display:block;height:100%;background:#38BDF8;width:33%}
.row{display:flex;gap:10px;margin:0 18px}
.mini{flex:1;background:#1E293B;border:1px solid #334155;padding:14px;border-radius:16px;text-align:center}
.mini b{font-size:20px;display:block}.mini span{font-size:11px;color:#94A3B8}
.task{background:#1E293B;border:1px solid #334155;margin:0 18px 12px;padding:16px;border-radius:18px}
.task-top{display:flex;justify-content:space-between;align-items:center}
.tag{font-size:11px;padding:5px 9px;border-radius:100px;background:#0F172A;border:1px solid #334155;color:#38BDF8}
.task h4{font-size:15px;margin-top:10px}.task p{font-size:12.5px;color:#94A3B8;margin-top:6px;line-height:1.5}
.task-btn{margin-top:12px;width:100%;padding:12px;border-radius:12px;border:none;background:#38BDF8;color:#0F172A;font-weight:800;cursor:pointer}
.task-btn2{background:#1E293B;color:white;border:1px solid #334155}.task-btn:disabled{opacity:.5}
input{width:100%;padding:13px;border-radius:12px;border:1px solid #334155;background:#0F172A;color:white;margin-top:10px;outline:none}
.leader{margin:12px 18px;background:#1E293B;border:1px solid #334155;padding:16px;border-radius:18px}
.leader-row{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid #334155;font-size:13px}
.rank{width:28px;height:28px;border-radius:100px;background:#F59E0B;color:#0F172A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:12px}
.admin{margin:12px 18px;background:#FEF3C7;color:#0F172A;padding:16px;border-radius:18px;display:none}
.admin h3{color:#92400E}.admin p{font-size:12.5px;margin-top:6px;line-height:1.5;color:#78350F}
.bottom{position:fixed;bottom:0;left:0;right:0;background:#0F172A;border-top:1px solid #334155;display:flex;padding:10px 10px 18px;gap:6px}
.bottom button{flex:1;padding:12px;border:none;border-radius:12px;background:transparent;color:#94A3B8;font-weight:700;cursor:pointer}
.bottom button.active{background:white;color:#0F172A}
.page{display:none;padding-bottom:100px}.page.active{display:block}
.motivate{margin:12px 18px;background:#111827;border:1px solid #38BDF8;padding:14px;border-radius:16px;font-size:13px;line-height:1.6;color:#E0F2FE}
.loginBox{margin:14px 18px;background:#1E293B;border:1px solid #334155;padding:20px;border-radius:20px}
.fast{margin:12px 18px;background:#065F46;border:1px solid #10B981;padding:16px;border-radius:18px}
.fast h3{font-size:15px}.fast p{font-size:12.5px;color:#D1FAE5;margin-top:6px}
</style>
</head>
<body>
<div id="login" class="page active">
  <div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge">V22 Founder Only</div></div>
  <div class="loginBox"><h2>Welcome Helper 👋</h2><p style="color:#94A3B8;font-size:13px;margin-top:8px">Enter your name to help Taiwo. No payment here - you are helping the founder. Taiwo will thank top helpers offline.</p>
  <input id="helperName" placeholder="Your Full Name e.g. Chinedu">
  <input id="helperPhone" placeholder="Your WhatsApp Number e.g. 0803...">
  <button class="task-btn" onclick="login()">Enter App To Help →</button>
  <p style="font-size:11px;color:#64748B;margin-top:12px;text-align:center">No balance, no withdraw in this app. Money goes to Founder.</p></div>
</div>
<div id="home" class="page">
  <div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge" id="helloBadge">Helper</div></div>
  <div class="hero"><h2 id="greeting">Good morning,<br>Helper.</h2><p>Thank you for helping Taiwo today. Complete 1 task honestly.</p><button class="hero-btn" onclick="showPage('tasks')">See Today's Tasks →</button></div>
  <div class="row"><div class="mini"><b id="doneCount">0</b><span>You Helped</span></div><div class="mini"><b id="totalHelps">0</b><span>All Helpers</span></div><div class="mini"><b id="rankCount">#--</b><span>Your Rank</span></div></div>
  <div class="fast"><h3>⚡ FAST CASH THIS WEEK - For Taiwo</h3><p>PalmPay + OPay referrals pay instantly. Do those first, then CPA tasks for next month money.</p></div>
  <div class="card"><h3>Today's Mission</h3><p>Goal: 20 helpers do 1 task each today.</p><div class="progress"><i id="progressBar"></i></div><p style="margin-top:10px" id="progressText">0 of 20 helps</p></div>
  <div class="motivate">💬 <b>From Taiwo:</b><br>Thank you for showing up. One honest task is better than 10 fake ones.</div>
  <div class="card"><h3>How Helping Works</h3><p>1. Tap Tasks<br>2. Open Taiwo's link<br>3. Complete it carefully<br>4. Enter proof code<br>5. Taiwo sees you helped.</p></div>
</div>
<div id="tasks" class="page">
  <div class="top"><div class="logo">Tasks</div><div class="badge">Help Taiwo</div></div>
  <div class="task"><div class="task-top"><span class="tag">FAST CASH • PALMPAY</span><span>Task 1</span></div><h4>PalmPay Referral - INSTANT</h4><p>Install PalmPay with Taiwo's link, register. Enter your PalmPay username. This pays Taiwo fast.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_PALMPAY_LINK')">Open PalmPay →</button><input id="code1" placeholder="Your PalmPay username"><button class="task-btn task-btn2" id="btn1" onclick="submitTask(1,'code1','btn1')">Submit Proof I Helped</button></div>
  <div class="task"><div class="task-top"><span class="tag">FAST CASH • OPAY</span><span>Task 2</span></div><h4>OPay Referral - INSTANT</h4><p>Install OPay with Taiwo's link, register. Enter your OPay username.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_OPAY_LINK')">Open OPay →</button><input id="code2" placeholder="Your OPay username"><button class="task-btn task-btn2" id="btn2" onclick="submitTask(2,'code2','btn2')">Submit Proof I Helped</button></div>
  <div class="task"><div class="task-top"><span class="tag">CPA • OGADS</span><span>Task 3</span></div><h4>App Install Task - OGAds</h4><p>Install and explore via Taiwo's OGAds link. Enter code after you finish.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_OGADS_LINK')">Open App Task →</button><input id="code3" placeholder="Enter proof code"><button class="task-btn task-btn2" id="btn3" onclick="submitTask(3,'code3','btn3')">Submit Proof I Helped</button></div>
  <div class="task"><div class="task-top"><span class="tag">CPA • MYLEAD $20 MIN</span><span>Task 4</span></div><h4>MyLead Task - Lowest Cashout</h4><p>Complete MyLead offer via Taiwo's link. MyLead pays from $20, fastest to cash out.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_MYLEAD_LINK')">Open MyLead Task →</button><input id="code4" placeholder="Enter proof code"><button class="task-btn task-btn2" id="btn4" onclick="submitTask(4,'code4','btn4')">Submit Proof I Helped</button></div>
  <div class="task"><div class="task-top"><span class="tag">CPA • ADWORK MEDIA</span><span>Task 5</span></div><h4>AdWork Media Task</h4><p>Complete AdWork offer via Taiwo's link. Good lockers + SmartLink.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_ADWORK_LINK')">Open AdWork Task →</button><input id="code5" placeholder="Enter proof code"><button class="task-btn task-btn2" id="btn5" onclick="submitTask(5,'code5','btn5')">Submit Proof I Helped</button></div>
  <div class="task"><div class="task-top"><span class="tag">CPA • ADGATE / LOOTABLY</span><span>Task 6</span></div><h4>Offerwall Task - AdGate / Lootably</h4><p>Complete survey / offer on Taiwo's offerwall link.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_ADGATE_LOOTABLY_LINK')">Open Offerwall →</button><input id="code6" placeholder="Enter proof code"><button class="task-btn task-btn2" id="btn6" onclick="submitTask(6,'code6','btn6')">Submit Proof I Helped</button></div>
  <div class="motivate">⚠️ No withdraw, no balance. Money goes to Founder's OGAds / MyLead / AdWork / PalmPay / OPay. Helpers thanked offline.</div>
</div>
<div id="helpers" class="page">
  <div class="top"><div class="logo">Helpers</div><div class="badge">Live</div></div>
  <div class="card"><h3>📣 Announcement</h3><p>Thank you to all helpers. Top helpers will be thanked by Taiwo personally.</p></div>
  <div class="leader"><h3>🏆 Top Helpers - Who Helped Most</h3><div id="leaderList"><div class="leader-row"><span><span class="rank">1</span> You</span><span id="yourTasks">0 Helps</span></div></div></div>
  <div class="card"><h3>Invite More Helpers</h3><p>Share this app with family. Tell them: Help Taiwo, do 1 task.</p><button class="task-btn" onclick="invite()">Copy Invite Link</button></div>
</div>
<div id="profile" class="page">
  <div class="top"><div class="logo">My Profile</div><div class="badge">Helper</div></div>
  <div class="card"><h3>Your Help Record</h3><p>Name: <b id="profileName">-</b><br>Phone: <b id="profilePhone">-</b><br>Tasks You Helped: <b id="profileDone">0</b><br>Note: No balance, no withdraw.</p></div>
  <div class="card"><h3>Support</h3><p>Stuck? Chat with Taiwo.</p><button class="task-btn task-btn2" onclick="openLink('PASTE_YOUR_WHATSAPP_LINK')">Chat On WhatsApp →</button></div>
  <div id="adminBox" class="admin"><h3>🔐 FOUNDER ONLY - Only Taiwo Sees This</h3><p><b>Total Helps Today:</b> <span id="adminToday">0</span><br><b>Total Helpers:</b> <span id="adminHelpers">1</span><br><b>Pending Proofs:</b> <span id="adminPending">0</span><br><b>Est. Earnings:</b> ₦<span id="adminEarn">0</span> (Est. ₦800 per task)<br><b>All Proof Codes:</b> <span id="adminCodes">None yet</span></p><p><b>Withdraw Guide:</b><br>1. OGAds / MyLead / AdWork pay to Payoneer / PayPal / USDT<br>2. USDT to Bybit → P2P → Sell → NGN → OPay<br>3. PalmPay / OPay referrals pay instantly<br>4. Confirm OPay first, then Release in Bybit.</p><p><b>Plan This Week:</b><br>Today: MyLead + AdWork signup<br>Tomorrow: AdGate + Lootably<br>This Week: Push PalmPay + OPay referrals for instant cash. CPA pays next month.</p></div>
  <p style="text-align:center;font-size:11px;color:#475569;padding:10px">Founder: Tap any logo 5 times to unlock Founder Dashboard</p>
</div>
<div class="bottom"><button class="active" onclick="showPage('home',this)">Home</button><button onclick="showPage('tasks',this)">Tasks</button><button onclick="showPage('helpers',this)">Helpers</button><button onclick="showPage('profile',this)">Profile</button></div>
<script>
let helper = localStorage.getItem('te_helper')||'';
let phone = localStorage.getItem('te_phone')||'';
let done = parseInt(localStorage.getItem('te_done')||0);
let total = parseInt(localStorage.getItem('te_total')||0);
let submitted = JSON.parse(localStorage.getItem('te_submitted')||'[]');
let codes = JSON.parse(localStorage.getItem('te_codes')||'[]');
let taps=0;
function login(){ let n=document.getElementById('helperName').value.trim(); let p=document.getElementById('helperPhone').value.trim(); if(!n||!p){alert('Please enter your name and WhatsApp number');return;} helper=n; phone=p; localStorage.setItem('te_helper',n); localStorage.setItem('te_phone',p); showPage('home'); updateUI(); }
function updateUI(){ document.getElementById('doneCount').innerText=done; document.getElementById('totalHelps').innerText=total; document.getElementById('profileDone').innerText=done; document.getElementById('profileName').innerText=helper||'-'; document.getElementById('profilePhone').innerText=phone||'-'; document.getElementById('yourTasks').innerText=done+' Helps'; document.getElementById('helloBadge').innerText=helper?helper.split(' ')[0]:'Helper'; let m=Math.min(total,20); document.getElementById('progressBar').style.width=(m/20*100)+'%'; document.getElementById('progressText').innerText=total+' of 20 helps'; document.getElementById('adminToday').innerText=total; document.getElementById('adminPending').innerText=total; document.getElementById('adminEarn').innerText=(total*800).toLocaleString(); document.getElementById('adminCodes').innerText=codes.length?codes.join(', '):'None yet'; submitted.forEach(n=>{let b=document.getElementById('btn'+n); if(b){b.disabled=true;b.innerText='Submitted ✓ Thank You';}}); if(helper){ document.getElementById('greeting').innerHTML='Good day,<br>'+helper.split(' ')[0]+'.'; } }
function showPage(id,btn){ document.querySelectorAll('.page').forEach(p=>p.classList.remove('active')); document.getElementById(id).classList.add('active'); document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active')); if(btn) btn.classList.add('active'); else {let map={home:0,tasks:1,helpers:2,profile:3}; if(map[id]!==undefined) document.querySelectorAll('.bottom button')[map[id]].classList.add('active');} window.scrollTo(0,0); }
function openLink(url){ if(!url||url.includes('PASTE_YOUR')){alert('Founder: Replace PASTE_YOUR_ link in code with real link first.');return;} window.open(url,'_blank'); }
function submitTask(n,inputId,btnId){ if(submitted.includes(n)){alert('You already submitted this task.');return;} let v=document.getElementById(inputId).value.trim(); if(!v){alert('Please enter proof code first.');return;} done++; total++; submitted.push(n); codes.push(helper+': Task'+n+'='+v); localStorage.setItem('te_done',done); localStorage.setItem('te_total',total); localStorage.setItem('te_submitted',JSON.stringify(submitted)); localStorage.setItem('te_codes',JSON.stringify(codes)); updateUI(); alert('Thank you '+helper.split(' ')[0]+'! Your help is recorded.'); document.getElementById(inputId).value=''; }
function invite(){ navigator.clipboard.writeText(location.href).then(()=>alert('Invite link copied! Share on WhatsApp: Help Taiwo, do 1 task.')); }
document.querySelectorAll('.logo').forEach(logo=>{ logo.addEventListener('click',()=>{ taps++; if(taps>=5){ document.getElementById('adminBox').style.display='block'; showPage('profile'); alert('Founder Dashboard Unlocked. Only you see earnings.'); taps=0; } }); });
if(helper){ showPage('home'); } updateUI();
</script>
</body>
</html>"""
components.html(html_code, height=900, scrolling=True)
