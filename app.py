import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Taiwo Earn - V25 Premium", page_icon="💰", layout="centered")
st.markdown("<style>#MainMenu, footer, header {visibility: hidden;} .block-container{padding:0 !important;}</style>", unsafe_allow_html=True)
html_code = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Taiwo Earn - Premium</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:'Inter',sans-serif}
body{background:#0B1220;color:#E2E8F0;min-height:100vh;-webkit-font-smoothing:antialiased}
.top{padding:22px 20px 8px;display:flex;justify-content:space-between;align-items:center}
.logo{font-size:22px;font-weight:900;letter-spacing:-0.5px;color:#fff;cursor:pointer}.logo span{color:#C9A227}
.badge{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);padding:7px 12px;border-radius:100px;font-size:11px;color:#CBD5E1;letter-spacing:.3px}
.hero{margin:16px 20px;background:linear-gradient(135deg,#111E3A 0%,#1A2B4A 55%,#2A2A1A 100%);border:1px solid rgba(201,162,39,.35);padding:24px;border-radius:22px;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.hero-eyebrow{font-size:11px;letter-spacing:1.5px;color:#C9A227;font-weight:800}
.hero h2{font-size:26px;line-height:1.15;margin-top:8px;color:#fff;font-weight:900;letter-spacing:-.5px}.hero p{font-size:13.5px;color:#94A3B8;margin-top:10px;line-height:1.6}
.hero-btn{margin-top:18px;background:#C9A227;color:#0B1220;border:none;padding:14px;border-radius:13px;font-weight:800;width:100%;cursor:pointer;font-size:14px}
.card{margin:12px 20px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:18px;border-radius:20px}
.card h3{font-size:15px;color:#fff}.card p{font-size:13px;color:#94A3B8;margin-top:7px;line-height:1.6}
.progress{height:8px;background:#0B1220;border-radius:100px;margin-top:12px;overflow:hidden;border:1px solid rgba(255,255,255,.08)}
.progress i{display:block;height:100%;background:#C9A227;width:0%;transition:.5s}
.row{display:flex;gap:10px;margin:0 20px}
.mini{flex:1;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:16px 10px;border-radius:18px;text-align:center}
.mini b{font-size:21px;display:block;color:#fff}.mini span{font-size:11px;color:#94A3B8}
.task{background:#121C30;border:1px solid rgba(255,255,255,.08);margin:0 20px 12px;padding:18px;border-radius:20px}
.task-top{display:flex;justify-content:space-between;align-items:center}
.tag{font-size:11px;padding:6px 10px;border-radius:100px;background:#0B1220;border:1px solid rgba(255,255,255,.12);color:#C9A227;font-weight:700}
.task h4{font-size:15.5px;margin-top:11px;color:#fff}.task p{font-size:13px;color:#94A3B8;margin-top:6px;line-height:1.6}
.task-btn{margin-top:13px;width:100%;padding:13px;border-radius:13px;border:none;background:#C9A227;color:#0B1220;font-weight:800;cursor:pointer}
.task-btn2{background:#0B1220;color:#E2E8F0;border:1px solid rgba(255,255,255,.14)}
.task-btn:disabled{opacity:.5}
input{width:100%;padding:14px;border-radius:13px;border:1px solid rgba(255,255,255,.14);background:#0B1220;color:#fff;margin-top:11px;outline:none;font-size:14px}
input:focus{border-color:#C9A227}
.leader{margin:12px 20px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:18px;border-radius:20px}
.leader-row{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1px solid rgba(255,255,255,.07);font-size:13.5px}
.rank{width:30px;height:30px;border-radius:100px;background:#C9A227;color:#0B1220;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:12px}
.rank2{background:#334155;color:#fff}
.admin{margin:12px 20px;background:#FFFBEB;color:#0B1220;padding:18px;border-radius:20px;display:none}
.admin h3{color:#92400E}.admin p{font-size:13px;margin-top:7px;line-height:1.6;color:#78350F}.admin input{background:#fff;color:#000;border:1px solid #D6C27A}
.bottom{position:fixed;bottom:0;left:0;right:0;background:rgba(11,18,32,.96);backdrop-filter:blur(10px);border-top:1px solid rgba(255,255,255,.08);display:flex;padding:12px 12px 20px;gap:6px;z-index:99}
.bottom button{flex:1;padding:12px;border:none;border-radius:12px;background:transparent;color:#94A3B8;font-weight:700;cursor:pointer}
.bottom button.active{background:#fff;color:#0B1220}
.page{display:none;padding-bottom:115px}.page.active{display:block}
.motivate{margin:12px 20px;background:#0F1A33;border:1px solid rgba(201,162,39,.25);padding:16px;border-radius:18px;font-size:13.5px;line-height:1.65;color:#E2E8F0}
.loginBox{margin:14px 20px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:22px;border-radius:22px}
.prize{margin:12px 20px;background:linear-gradient(135deg,#151F36,#1E2A1A);border:1px solid rgba(201,162,39,.4);padding:20px;border-radius:22px;text-align:center}
.prize h3{font-size:13px;letter-spacing:1.2px;color:#C9A227}.prize .big{font-size:32px;font-weight:900;color:#fff;margin:8px 0}.prize p{font-size:13px;color:#94A3B8;line-height:1.6}
.spinBox{margin:12px 20px;background:#121C30;border:1px dashed rgba(201,162,39,.6);padding:20px;border-radius:20px;text-align:center}
.badgeRow{display:flex;gap:8px;flex-wrap:wrap;margin-top:11px}
.badgePill{background:#0B1220;border:1px solid rgba(201,162,39,.5);padding:7px 11px;border-radius:100px;font-size:12px;color:#E2E8F0}
.badgePill.lock{opacity:.35;border-color:#475569}
.prizeSplit{display:flex;gap:8px;margin-top:14px}
.prizeSplit div{flex:1;background:rgba(255,255,255,.06);border-radius:14px;padding:12px 6px}
.prizeSplit b{display:block;color:#fff;font-size:14px}.prizeSplit span{font-size:11px;color:#94A3B8}
</style>
</head>
<body>
<div id="login" class="page active">
  <div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge">PREMIUM • V25</div></div>
  <div class="prize"><h3>THIS WEEK'S PRIZE POOL</h3><div class="big" id="prizePoolLogin">₦0</div><p>Prize = <b style="color:#fff">50% of what Taiwo earns this week</b><br>10 Points = Qualify To Win</p><div class="prizeSplit"><div><b id="p1Login">₦0</b><span>🥇 1st • 50%</span></div><div><b id="p2Login">₦0</b><span>🥈 2nd • 30%</span></div><div><b id="p3Login">₦0</b><span>🥉 3rd • 20%</span></div></div><p id="countdown" style="margin-top:12px">Ends Sunday 11:59 PM</p></div>
  <div class="loginBox"><h2 style="color:#fff">Welcome back</h2><p style="color:#94A3B8;font-size:13px;margin-top:8px">Complete tasks. Earn points. Share in the prize pool.</p>
  <input id="helperName" placeholder="Full Name">
  <input id="helperPhone" placeholder="WhatsApp Number">
  <button class="task-btn" onclick="login()">Continue →</button>
  <p style="font-size:11.5px;color:#64748B;margin-top:13px;text-align:center">1 Task = 1 Point • 1 Check-In = 1 Point • 1 Spin = 1 Point • 10 Points = Qualify</p></div>
</div>
<div id="home" class="page">
  <div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge" id="helloBadge">Helper</div></div>
  <div class="prize"><h3>PRIZE POOL THIS WEEK • 50% OF EARNINGS</h3><div class="big" id="prizePoolHome">₦0</div><p id="prizeText">You have 0 / 10 points to qualify</p><div class="progress"><i id="prizeBar"></i></div><div class="prizeSplit"><div><b id="p1Home">₦0</b><span>🥇 1st</span></div><div><b id="p2Home">₦0</b><span>🥈 2nd</span></div><div><b id="p3Home">₦0</b><span>🥉 3rd</span></div></div><p id="countdown2" style="margin-top:10px">Ends Sunday</p><p id="levelText" style="margin-top:6px;font-weight:800;color:#fff">Level: Beginner</p></div>
  <div class="hero"><p class="hero-eyebrow">TODAY'S FOCUS</p><h2 id="greeting">Good day,<br>Helper.</h2><p>Do 2 tasks today to unlock your Daily Mission bonus. Consistency wins.</p><button class="hero-btn" onclick="showPage('tasks')">View Tasks →</button></div>
  <div class="row"><div class="mini"><b id="myPoints">0</b><span>Points</span></div><div class="mini"><b id="doneCount">0</b><span>Tasks</span></div><div class="mini"><b id="streakCount">0 🔥</b><span>Streak</span></div></div>
  <div class="card"><h3>Daily Mission</h3><p id="missionText">Do 2 tasks today to earn +1 bonus.</p><div class="progress"><i id="missionBar"></i></div></div>
  <div class="card"><h3>Daily Check-In • +1 Point</h3><p>3-day streak = +2 bonus • 7-day streak = +5 bonus.</p><button class="task-btn" id="checkinBtn" onclick="checkin()">Claim +1 Point</button></div>
  <div class="spinBox"><div style="font-size:36px">🎡</div><h3 style="margin-top:8px;color:#fff">Daily Spin • +1 Point</h3><p style="color:#94A3B8;font-size:13px;margin-top:6px">One spin per day. Every spin = 1 point.</p><button class="task-btn" id="spinBtn" onclick="spin()">Spin Now +1</button><p id="spinResult" style="margin-top:10px;font-weight:800;color:#C9A227"></p></div>
  <div class="card" id="mysteryCard"><h3>Mystery Box</h3><p>Unlock after 5 tasks. Inside: +1 to +3 bonus points.</p><button class="task-btn" id="mysteryBtn" onclick="openMystery()" disabled>Locked — Complete 5 Tasks</button></div>
</div>
<div id="tasks" class="page">
  <div class="top"><div class="logo">Tasks</div><div class="badge" id="pointsBadge">0 pts</div></div>
  <div class="task"><div class="task-top"><span class="tag">PALMPAY • 1 PT</span><span>01</span></div><h4>PalmPay Referral</h4><p>Install PalmPay with Taiwo's link and register.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_PALMPAY_LINK')">Open PalmPay →</button><input id="code1" placeholder="Your PalmPay username"><button class="task-btn task-btn2" id="btn1" onclick="submitTask(1,'code1','btn1')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">OPAY • 1 PT</span><span>02</span></div><h4>OPay Referral</h4><p>Install OPay with Taiwo's link and register.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_OPAY_LINK')">Open OPay →</button><input id="code2" placeholder="Your OPay username"><button class="task-btn task-btn2" id="btn2" onclick="submitTask(2,'code2','btn2')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">OGADS • 1 PT</span><span>03</span></div><h4>App Install — OGAds</h4><p>Install and explore via OGAds link.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_OGADS_LINK')">Open Task →</button><input id="code3" placeholder="Proof code"><button class="task-btn task-btn2" id="btn3" onclick="submitTask(3,'code3','btn3')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">MYLEAD • 1 PT</span><span>04</span></div><h4>MyLead Task</h4><p>Complete MyLead offer.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_MYLEAD_LINK')">Open MyLead →</button><input id="code4" placeholder="Proof code"><button class="task-btn task-btn2" id="btn4" onclick="submitTask(4,'code4','btn4')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">ADWORK • 1 PT</span><span>05</span></div><h4>AdWork Media</h4><p>Complete AdWork offer.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_ADWORK_LINK')">Open AdWork →</button><input id="code5" placeholder="Proof code"><button class="task-btn task-btn2" id="btn5" onclick="submitTask(5,'code5','btn5')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">ADGATE • 1 PT</span><span>06</span></div><h4>Offerwall — AdGate / Lootably</h4><p>Complete survey / offer.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_ADGATE_LOOTABLY_LINK')">Open Offerwall →</button><input id="code6" placeholder="Proof code"><button class="task-btn task-btn2" id="btn6" onclick="submitTask(6,'code6','btn6')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">MONETAG • 1 PT</span><span>07</span></div><h4>Monetag SmartLink</h4><p>Open SmartLink and explore.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_MONETAG_LINK')">Open SmartLink →</button><input id="code7" placeholder="Proof code"><button class="task-btn task-btn2" id="btn7" onclick="submitTask(7,'code7','btn7')">Submit +1 Point</button></div>
  <div class="task"><div class="task-top"><span class="tag">TOROX • 1 PT</span><span>08</span></div><h4>Torox Offerwall</h4><p>Complete Torox offer.</p><button class="task-btn" onclick="openLink('PASTE_YOUR_TOROX_LINK')">Open Torox →</button><input id="code8" placeholder="Proof code"><button class="task-btn task-btn2" id="btn8" onclick="submitTask(8,'code8','btn8')">Submit +1 Point</button></div>
</div>
<div id="helpers" class="page">
  <div class="top"><div class="logo">Leaderboard</div><div class="badge">10 pts = Qualify</div></div>
  <div class="prize"><h3>TOP 3 SHARE THE POOL</h3><div class="big" id="prizePoolLead">₦0</div><div class="prizeSplit"><div><b id="p1Lead">₦0</b><span>🥇 1st • 50%</span></div><div><b id="p2Lead">₦0</b><span>🥈 2nd • 30%</span></div><div><b id="p3Lead">₦0</b><span>🥉 3rd • 20%</span></div></div></div>
  <div class="leader"><h3>Top Helpers This Week</h3><div id="leaderList"></div></div>
  <div class="card"><h3>Invite & Earn +1 Point</h3><p>Share the app. When your friend completes 1 task, you earn +1.</p><button class="task-btn" onclick="invite()">Copy Invite Link</button></div>
</div>
<div id="profile" class="page">
  <div class="top"><div class="logo">Profile</div><div class="badge">Helper</div></div>
  <div class="card"><h3>Your Record</h3><p>Name: <b style="color:#fff" id="profileName">-</b><br>Phone: <b style="color:#fff" id="profilePhone">-</b><br>Points: <b style="color:#fff" id="profilePoints">0</b> / 10<br>Level: <b style="color:#fff" id="profileLevel">Beginner</b><br>Streak: <b style="color:#fff" id="profileStreak">0 days</b><br>Status: <b style="color:#fff" id="winnerStatus">Keep Going...</b></p><div class="badgeRow" id="badgeRow"></div></div>
  <div class="card"><h3>Support</h3><p>Need help? Chat with Taiwo directly.</p><button class="task-btn task-btn2" onclick="openLink('PASTE_YOUR_WHATSAPP_LINK')">Chat on WhatsApp →</button></div>
  <div id="adminBox" class="admin"><h3>🔐 FOUNDER DASHBOARD — Only Taiwo</h3><p><b>How Prize Works:</b> You enter what you earned this week. App shows HALF as Prize Pool automatically. You keep the other half.</p><label style="font-size:12px;font-weight:800">HOW MUCH DID YOU EARN THIS WEEK? (₦)</label><input id="weeklyEarnInput" type="number" placeholder="e.g. 80000"><button class="task-btn" onclick="saveEarnings()" style="background:#92400E;color:#fff">Save Earnings → Update Prize Pool</button><p><b>Your Earnings:</b> ₦<span id="adminEarnInput">0</span><br><b>Prize Pool (50%):</b> ₦<span id="adminPrize">0</span> — 1st: ₦<span id="adminP1">0</span> • 2nd: ₦<span id="adminP2">0</span> • 3rd: ₦<span id="adminP3">0</span><br><b>You Keep (50%):</b> ₦<span id="adminKeep">0</span><br><b>Total Helpers:</b> <span id="adminHelpers">0</span> • <b>Total Points:</b> <span id="adminPoints">0</span> • <b>Total Tasks:</b> <span id="adminToday">0</span> • <b>Winners:</b> <span id="adminWinners">0</span><br><b>Top Helper:</b> <span id="adminTop">-</span><br><b>All Proofs:</b><br><span id="adminCodes">None yet</span></p><p><b>Withdraw:</b> OGAds / MyLead / AdWork → USDC → Bybit → P2P → OPay</p><button class="task-btn" onclick="exportData()" style="background:#92400E;color:#fff">Download All Data</button></div>
  <p style="text-align:center;font-size:11px;color:#475569;padding:10px">Founder: Tap any logo 5 times to unlock Dashboard</p>
</div>
<div class="bottom"><button class="active" onclick="showPage('home',this)">Home</button><button onclick="showPage('tasks',this)">Tasks</button><button onclick="showPage('helpers',this)">Leaders</button><button onclick="showPage('profile',this)">Profile</button></div>
<script>
let helper=localStorage.getItem('te_helper')||'';let phone=localStorage.getItem('te_phone')||'';
let points=parseInt(localStorage.getItem('te_points_v24')||0);let done=parseInt(localStorage.getItem('te_done')||0);let total=parseInt(localStorage.getItem('te_total')||0);
let totalPoints=parseInt(localStorage.getItem('te_totalPoints')||0);
let submitted=JSON.parse(localStorage.getItem('te_submitted')||'[]');let codes=JSON.parse(localStorage.getItem('te_codes')||'[]');let board=JSON.parse(localStorage.getItem('te_board')||'[]');
let streak=parseInt(localStorage.getItem('te_streak')||0);let todayTasks=parseInt(localStorage.getItem('te_todayTasks')||0);let todayDate=localStorage.getItem('te_todayDate')||'';let missionDone=localStorage.getItem('te_missionDone')==='1';
let weeklyEarn=parseInt(localStorage.getItem('te_weeklyEarn')||0);let taps=0;
function fmt(n){return '₦'+Number(n||0).toLocaleString();}
function prizePool(){return Math.floor(weeklyEarn*0.5);}
function levelName(){if(points>=10)return 'Champion';if(points>=5)return 'Star';return 'Beginner';}
function login(){let n=document.getElementById('helperName').value.trim();let p=document.getElementById('helperPhone').value.trim();if(!n||!p){alert('Enter name + WhatsApp');return;}helper=n;phone=p;localStorage.setItem('te_helper',n);localStorage.setItem('te_phone',p);showPage('home');updateUI();}
function saveEarnings(){let v=parseInt(document.getElementById('weeklyEarnInput').value||0);if(!v){alert('Enter amount you earned this week, e.g. 80000');return;}weeklyEarn=v;localStorage.setItem('te_weeklyEarn',v);updateUI();alert('Saved! Earnings: '+fmt(v)+' → Prize Pool: '+fmt(prizePool())+' • You keep: '+fmt(v-prizePool()));}
function addPoints(p,msg){points+=p;totalPoints+=p;localStorage.setItem('te_points_v24',points);localStorage.setItem('te_totalPoints',totalPoints);updateBoard();updateUI();if(msg)alert(msg);if(points>=10&&points-p<10){alert('You reached 10 POINTS! You qualified for the prize pool!');}}
function updateBoard(){let f=board.find(x=>x.name===helper);if(f){f.points=points;f.done=done;}else if(helper){board.push({name:helper,points:points,done:done});}board.sort((a,b)=>b.points-a.points);localStorage.setItem('te_board',JSON.stringify(board));}
function checkToday(){let t=new Date().toDateString();if(todayDate!==t){todayDate=t;todayTasks=0;missionDone=false;localStorage.setItem('te_todayDate',t);localStorage.setItem('te_todayTasks',0);localStorage.setItem('te_missionDone','0');}}
function updateUI(){checkToday();let pool=prizePool();let p1=Math.floor(pool*0.5),p2=Math.floor(pool*0.3),p3=pool-p1-p2;
 ['prizePoolLogin','prizePoolHome','prizePoolLead'].forEach(id=>{let el=document.getElementById(id);if(el)el.innerText=fmt(pool);});
 [['p1Login',p1],['p2Login',p2],['p3Login',p3],['p1Home',p1],['p2Home',p2],['p3Home',p3],['p1Lead',p1],['p2Lead',p2],['p3Lead',p3]].forEach(([id,v])=>{let el=document.getElementById(id);if(el)el.innerText=fmt(v);});
 document.getElementById('adminEarnInput').innerText=weeklyEarn.toLocaleString();document.getElementById('adminPrize').innerText=pool.toLocaleString();document.getElementById('adminP1').innerText=p1.toLocaleString();document.getElementById('adminP2').innerText=p2.toLocaleString();document.getElementById('adminP3').innerText=p3.toLocaleString();document.getElementById('adminKeep').innerText=(weeklyEarn-pool).toLocaleString();
 document.getElementById('myPoints').innerText=points;document.getElementById('doneCount').innerText=done;document.getElementById('streakCount').innerText=streak+' 🔥';
 document.getElementById('pointsBadge').innerText=points+' pts';document.getElementById('profilePoints').innerText=points;document.getElementById('profileDone').innerText=done;
 document.getElementById('profileName').innerText=helper||'-';document.getElementById('profilePhone').innerText=phone||'-';document.getElementById('profileStreak').innerText=streak+' days';
 document.getElementById('profileLevel').innerText=levelName();document.getElementById('levelText').innerText='Level: '+levelName();
 document.getElementById('prizeText').innerText='You have '+points+' / 10 points to qualify';document.getElementById('prizeBar').style.width=Math.min(points/10*100,100)+'%';
 document.getElementById('winnerStatus').innerText=points>=10?'QUALIFIED! Awaiting Verification':'Keep Going... '+(10-points)+' points to qualify';
 document.getElementById('helloBadge').innerText=helper?helper.split(' ')[0]:'Helper';
 if(helper){document.getElementById('greeting').innerHTML='Good day,<br>'+helper.split(' ')[0]+'.';}
 document.getElementById('missionText').innerText=missionDone?'Daily Mission Done! +1 Bonus Added':'Do 2 tasks today to earn +1 bonus. Today: '+todayTasks+'/2';
 document.getElementById('missionBar').style.width=Math.min(todayTasks/2*100,100)+'%';
 let badges='';badges+='<span class="badgePill '+(done>=1?'':'lock')+'">'+(done>=1?'✓':'🔒')+' First Task</span>';badges+='<span class="badgePill '+(streak>=3?'':'lock')+'">'+(streak>=3?'✓':'🔒')+' 3-Day Streak</span>';badges+='<span class="badgePill '+(points>=10?'':'lock')+'">'+(points>=10?'✓':'🔒')+' Qualified</span>';document.getElementById('badgeRow').innerHTML=badges;
 let list=document.getElementById('leaderList');list.innerHTML='';let sorted=[...board].sort((a,b)=>b.points-a.points).slice(0,10);
 if(sorted.length===0)list.innerHTML='<div class="leader-row"><span>You — Be First</span><span>0 pts</span></div>';
 sorted.forEach((u,i)=>{let cls=i===0?'rank':'rank rank2';let me=u.name===helper?' (You)':'';list.innerHTML+='<div class="leader-row"><span><span class="'+cls+'">'+(i+1)+'</span> '+u.name+me+'</span><span><b>'+u.points+' pts</b> • '+u.done+' tasks</span></div>';});
 document.getElementById('adminHelpers').innerText=board.length||1;document.getElementById('adminPoints').innerText=totalPoints;document.getElementById('adminToday').innerText=total;document.getElementById('adminWinners').innerText=board.filter(x=>x.points>=10).length;document.getElementById('adminTop').innerText=sorted.length?sorted[0].name+' - '+sorted[0].points+' pts':'-';document.getElementById('adminCodes').innerText=codes.length?codes.join(' | '):'None yet';
 submitted.forEach(n=>{let b=document.getElementById('btn'+n);if(b){b.disabled=true;b.innerText='Submitted ✓ +1 Point';}});
 let today=new Date().toDateString();document.getElementById('checkinBtn').innerText=localStorage.getItem('te_checkin')===today?'Claimed Today ✓':'Claim +1 Point';
 document.getElementById('spinBtn').innerText=localStorage.getItem('te_spin')===today?'Spun Today ✓ +1 Already':'Spin Now +1';
 document.getElementById('mysteryBtn').innerText=done>=5?(localStorage.getItem('te_mystery')===today?'Mystery Opened Today ✓':'Open Mystery Box'):'Locked — Complete 5 Tasks';document.getElementById('mysteryBtn').disabled=done<5||localStorage.getItem('te_mystery')===today;
 let now=new Date();let sun=new Date(now);sun.setDate(now.getDate()+((7-now.getDay())%7));sun.setHours(23,59,59,0);let diff=sun-now;let d=Math.floor(diff/86400000);let h=Math.floor(diff%86400000/3600000);document.getElementById('countdown').innerText='Ends Sunday 11:59 PM — '+d+'d '+h+'h left';document.getElementById('countdown2').innerText=d+' days '+h+' hours left';
}
function showPage(id,btn){document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));document.getElementById(id).classList.add('active');document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active'));if(btn)btn.classList.add('active');else{let map={home:0,tasks:1,helpers:2,profile:3};if(map[id]!==undefined)document.querySelectorAll('.bottom button')[map[id]].classList.add('active');}window.scrollTo(0,0);}
function openLink(url){if(!url||url.includes('PASTE_YOUR')){alert('Founder: Replace PASTE_YOUR_ link first.');return;}window.open(url,'_blank');}
function submitTask(n,inputId,btnId){if(submitted.includes(n)){alert('Already submitted.');return;}let v=document.getElementById(inputId).value.trim();if(!v){alert('Enter proof first.');return;}done++;total++;todayTasks++;submitted.push(n);codes.push(helper+': Task'+n+'='+v+' (1pt)');localStorage.setItem('te_done',done);localStorage.setItem('te_total',total);localStorage.setItem('te_todayTasks',todayTasks);localStorage.setItem('te_submitted',JSON.stringify(submitted));localStorage.setItem('te_codes',JSON.stringify(codes));addPoints(1,'Thank you! +1 Point. Total: '+points+' / 10');document.getElementById(inputId).value='';if(todayTasks>=2&&!missionDone){missionDone=true;localStorage.setItem('te_missionDone','1');addPoints(1,'Daily Mission Done! +1 Bonus');}updateUI();}
function checkin(){let today=new Date().toDateString();if(localStorage.getItem('te_checkin')===today){alert('Already claimed today.');return;}localStorage.setItem('te_checkin',today);let last=localStorage.getItem('te_streakDay')||'';let y=new Date();y.setDate(y.getDate()-1);if(last===y.toDateString()){streak++;}else if(last!==today){streak=1;}localStorage.setItem('te_streak',streak);localStorage.setItem('te_streakDay',today);let bonus=0;if(streak===3)bonus=2;if(streak===7)bonus=5;addPoints(1,'+1 Point Check-In! Streak: '+streak+' days');if(bonus>0)addPoints(bonus,'Streak Bonus! +'+bonus+' Points');}
function spin(){let today=new Date().toDateString();if(localStorage.getItem('te_spin')===today){alert('Already spun today.');return;}localStorage.setItem('te_spin',today);document.getElementById('spinResult').innerText='You won +1 Point!';addPoints(1,'Spin! +1 Point');}
function openMystery(){let today=new Date().toDateString();if(localStorage.getItem('te_mystery')===today){alert('Already opened today.');return;}localStorage.setItem('te_mystery',today);let win=[1,1,2,2,3][Math.floor(Math.random()*5)];addPoints(win,'Mystery Box! You won +'+win+' Points!');}
function invite(){navigator.clipboard.writeText(location.href).then(()=>{alert('Invite link copied!');});}
function exportData(){let txt='TAIWO EARN V25\\nEarnings: '+weeklyEarn+' Prize Pool: '+prizePool()+'\\nHelpers: '+JSON.stringify(board)+'\\nCodes: '+codes.join(' | ');prompt('Copy this data:',[STRIPPED]
document.querySelectorAll('.logo').forEach(logo=>{logo.addEventListener('click',()=>{taps++;if(taps>=5){document.getElementById('adminBox').style.display='block';showPage('profile');alert('Founder Dashboard Unlocked.');taps=0;}});});
if(helper){showPage('home');}updateBoard();updateUI();
</script>
</body>
</html>"""
components.html(html_code, height=900, scrolling=True)
