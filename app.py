import streamlit as st
st.set_page_config(page_title="Taiwo Earn - V29 Monthly 500", page_icon="💰", layout="centered")
st.markdown("<style>#MainMenu, footer, header {visibility: hidden;} .block-container{padding:0 !important; max-width:480px; margin:0 auto;} button{ touch-action: manipulation; }</style>", unsafe_allow_html=True)

html_code = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:Inter,system-ui,sans-serif}
body{background:#0B1220;color:#E2E8F0;padding-bottom:20px}
.top{padding:20px 16px 8px;display:flex;justify-content:space-between;align-items:center}
.logo{font-size:22px;font-weight:900;color:#fff;cursor:pointer}.logo span{color:#C9A227}
.badge{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);padding:7px 12px;border-radius:100px;font-size:11px;color:#CBD5E1}
.hero{margin:14px 16px;background:#111E3A;border:1px solid rgba(201,162,39,.4);padding:22px;border-radius:20px}
.hero h2{font-size:24px;color:#fff}.hero p{font-size:13px;color:#94A3B8;margin-top:9px;line-height:1.6}
.hero-btn{margin-top:16px;background:#C9A227;color:#0B1220;border:none;padding:14px;border-radius:12px;font-weight:800;width:100%;cursor:pointer}
.card{margin:12px 16px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:18px;border-radius:18px}
.card h3{font-size:15px;color:#fff}.card p{font-size:13px;color:#94A3B8;margin-top:7px;line-height:1.6}
.progress{height:8px;background:#0B1220;border-radius:100px;margin-top:12px;overflow:hidden;border:1px solid rgba(255,255,255,.1)}
.progress i{display:block;height:100%;background:#C9A227;width:0%}
.row{display:flex;gap:10px;margin:0 16px}
.mini{flex:1;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:14px 8px;border-radius:16px;text-align:center}
.mini b{font-size:20px;display:block;color:#fff}.mini span{font-size:11px;color:#94A3B8}
.task{background:#121C30;border:1px solid rgba(255,255,255,.08);margin:0 16px 12px;padding:18px;border-radius:18px}
.tag{font-size:11px;padding:6px 10px;border-radius:100px;background:#0B1220;border:1px solid rgba(255,255,255,.12);color:#C9A227;font-weight:700}
.task h4{font-size:15px;margin-top:10px;color:#fff}.task p{font-size:13px;color:#94A3B8;margin-top:6px;line-height:1.6}
.task-btn{margin-top:12px;width:100%;padding:14px;border-radius:12px;border:none;background:#C9A227;color:#0B1220;font-weight:800;cursor:pointer}
.task-btn2{background:#0B1220;color:#fff;border:1px solid rgba(255,255,255,.15)}
.task-btn:active{transform:scale(.98)} .task-btn:disabled{opacity:.5}
input{width:100%;padding:14px;border-radius:12px;border:1px solid rgba(255,255,255,.15);background:#0B1220;color:#fff;margin-top:11px;outline:none;font-size:15px}
input:focus{border-color:#C9A227}
.leader{margin:12px 16px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:18px;border-radius:18px}
.leader-row{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.07);font-size:13px}
.rank{width:28px;height:28px;border-radius:100px;background:#C9A227;color:#0B1220;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:12px}
.rank2{background:#334155;color:#fff}
.admin{margin:12px 16px;background:#FFFBEB;color:#0B1220;padding:18px;border-radius:18px;display:none}
.bottom{position:sticky;bottom:0;background:#0B1220;border-top:1px solid rgba(255,255,255,.1);display:flex;padding:12px;gap:6px;margin-top:16px}
.bottom button{flex:1;padding:13px;border:none;border-radius:12px;background:transparent;color:#94A3B8;font-weight:700;cursor:pointer}
.bottom button.active{background:#fff;color:#0B1220}
.page{display:none}.page.active{display:block}
.prize{margin:12px 16px;background:#151F36;border:1px solid rgba(201,162,39,.4);padding:20px;border-radius:20px;text-align:center}
.prize h3{font-size:12px;letter-spacing:1px;color:#C9A227}.prize .big{font-size:30px;font-weight:900;color:#fff;margin:8px 0}.prize p{font-size:13px;color:#94A3B8;line-height:1.6}
.prizeSplit{display:flex;gap:8px;margin-top:12px}.prizeSplit div{flex:1;background:rgba(255,255,255,.06);border-radius:12px;padding:10px 4px}.prizeSplit b{color:#fff;font-size:13px}.prizeSplit span{font-size:11px;color:#94A3B8}
.loginBox{margin:12px 16px;background:#121C30;border:1px solid rgba(255,255,255,.08);padding:20px;border-radius:20px}
.spinBox{margin:12px 16px;background:#121C30;border:1px dashed rgba(201,162,39,.6);padding:18px;border-radius:18px;text-align:center}
.mile{display:flex;gap:6px;margin-top:10px}.mile div{flex:1;background:rgba(255,255,255,.06);border-radius:10px;padding:8px 2px;font-size:11px}.mile b{display:block;color:#fff;font-size:12px}
</style></head><body>
<div id="login" class="page active">
<div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge">MONTHLY • V29</div></div>
<div class="prize"><h3>MONTHLY PRIZE POOL</h3><div class="big" id="prizePoolLogin">NGN 0</div><p>1st gets <b style="color:#fff">30%</b> • 2nd gets <b style="color:#fff">20%</b> of Taiwo's monthly earnings<br><b style="color:#fff">500 Points in 1 Month = Win</b></p><div class="prizeSplit"><div><b id="p1Login">NGN 0</b><br><span>1st • 30%</span></div><div><b id="p2Login">NGN 0</b><br><span>2nd • 20%</span></div></div><p id="countdown" style="margin-top:10px">Ends End of Month</p><div class="mile"><div><b>100</b>Bronze</div><div><b>250</b>Silver</div><div><b>400</b>Gold</div><div><b>500</b>Champion</div></div></div>
<div class="loginBox"><h2 style="color:#fff">Welcome back</h2><p style="color:#94A3B8;font-size:13px;margin-top:8px">1 Task = 10 Points • Check-In = 5 • Spin = 5 • Invite = 10</p><input id="helperName" placeholder="Full Name"><input id="helperPhone" placeholder="WhatsApp Number"><button class="task-btn" type="button" onclick="login()">Continue &rarr;</button><p style="font-size:11px;color:#64748B;margin-top:12px;text-align:center">500 Points in 1 Month = Qualify</p></div>
</div>
<div id="home" class="page">
<div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge" id="helloBadge">Helper</div></div>
<div class="prize"><h3>MONTHLY PRIZE • 1ST 30% • 2ND 20%</h3><div class="big" id="prizePoolHome">NGN 0</div><p id="prizeText">You have 0 / 500 points</p><div class="progress"><i id="prizeBar"></i></div><div class="prizeSplit"><div><b id="p1Home">NGN 0</b><br><span>1st 30%</span></div><div><b id="p2Home">NGN 0</b><br><span>2nd 20%</span></div></div><p id="countdown2" style="margin-top:10px">Ends End of Month</p><p id="levelText" style="margin-top:6px;font-weight:800;color:#fff">Level: Beginner</p><div class="mile"><div><b>100</b>Bronze</div><div><b>250</b>Silver</div><div><b>400</b>Gold</div><div><b>500</b>Champion</div></div></div>
<div class="hero"><p style="font-size:11px;letter-spacing:1px;color:#C9A227;font-weight:800">THIS MONTH'S FOCUS</p><h2 id="greeting">Good day,<br>Helper.</h2><p>Do tasks daily. 500 points in 1 month = you win monthly prize.</p><button class="hero-btn" type="button" onclick="showPage('tasks')">View Tasks &rarr;</button></div>
<div class="row"><div class="mini"><b id="myPoints">0</b><span>Points / 500</span></div><div class="mini"><b id="doneCount">0</b><span>Tasks</span></div><div class="mini"><b id="streakCount">0</b><span>Streak</span></div></div>
<div class="card"><h3>Daily Mission</h3><p id="missionText">Do 2 tasks today for +10 bonus.</p><div class="progress"><i id="missionBar"></i></div></div>
<div class="card"><h3>Daily Check-In • +5 Points</h3><p>3-day streak = +10 bonus • 7-day = +25 bonus.</p><button class="task-btn" type="button" id="checkinBtn" onclick="checkin()">Claim +5 Points</button></div>
<div class="spinBox"><div style="font-size:36px">🎡</div><h3 style="color:#fff;margin-top:6px">Daily Spin • +5 Points</h3><button class="task-btn" type="button" id="spinBtn" onclick="spin()">Spin Now +5</button><p id="spinResult" style="margin-top:10px;font-weight:800;color:#C9A227"></p></div>
<div class="card"><h3>Mystery Box</h3><p>Unlock after 5 tasks. Inside: +10 to +30 bonus.</p><button class="task-btn" type="button" id="mysteryBtn" onclick="openMystery()" disabled>Locked - Do 5 Tasks</button></div>
</div>
<div id="tasks" class="page">
<div class="top"><div class="logo">Tasks</div><div class="badge" id="pointsBadge">0 pts</div></div>
<div class="task"><span class="tag">PALMPAY • 10 PTS</span><h4>PalmPay Referral</h4><p>Install PalmPay with Taiwo's link and register.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_PALMPAY_LINK')">Open PalmPay &rarr;</button><input id="code1" placeholder="Your PalmPay username"><button class="task-btn task-btn2" type="button" id="btn1" onclick="submitTask(1,'code1','btn1')">Submit +10 Points</button></div>
<div class="task"><span class="tag">OPAY • 10 PTS</span><h4>OPay Referral</h4><p>Install OPay with Taiwo's link and register.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_OPAY_LINK')">Open OPay &rarr;</button><input id="code2" placeholder="Your OPay username"><button class="task-btn task-btn2" type="button" id="btn2" onclick="submitTask(2,'code2','btn2')">Submit +10 Points</button></div>
<div class="task"><span class="tag">OGADS • 10 PTS</span><h4>App Install - OGAds</h4><p>Install and explore via OGAds link.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_OGADS_LINK')">Open Task &rarr;</button><input id="code3" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn3" onclick="submitTask(3,'code3','btn3')">Submit +10 Points</button></div>
<div class="task"><span class="tag">MYLEAD • 10 PTS</span><h4>MyLead Task</h4><p>Complete MyLead offer.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_MYLEAD_LINK')">Open MyLead &rarr;</button><input id="code4" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn4" onclick="submitTask(4,'code4','btn4')">Submit +10 Points</button></div>
<div class="task"><span class="tag">ADWORK • 10 PTS</span><h4>AdWork Media</h4><p>Complete AdWork offer.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_ADWORK_LINK')">Open AdWork &rarr;</button><input id="code5" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn5" onclick="submitTask(5,'code5','btn5')">Submit +10 Points</button></div>
<div class="task"><span class="tag">ADGATE • 10 PTS</span><h4>Offerwall - AdGate / Lootably</h4><p>Complete survey / offer.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_ADGATE_LOOTABLY_LINK')">Open Offerwall &rarr;</button><input id="code6" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn6" onclick="submitTask(6,'code6','btn6')">Submit +10 Points</button></div>
<div class="task"><span class="tag">MONETAG • 10 PTS</span><h4>Monetag SmartLink</h4><p>Open SmartLink and explore.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_MONETAG_LINK')">Open SmartLink &rarr;</button><input id="code7" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn7" onclick="submitTask(7,'code7','btn7')">Submit +10 Points</button></div>
<div class="task"><span class="tag">TOROX • 10 PTS</span><h4>Torox Offerwall</h4><p>Complete Torox offer.</p><button class="task-btn" type="button" onclick="openLink('PASTE_YOUR_TOROX_LINK')">Open Torox &rarr;</button><input id="code8" placeholder="Proof code"><button class="task-btn task-btn2" type="button" id="btn8" onclick="submitTask(8,'code8','btn8')">Submit +10 Points</button></div>
</div>
<div id="helpers" class="page">
<div class="top"><div class="logo">Leaderboard</div><div class="badge">500 pts = Win</div></div>
<div class="prize"><h3>ONLY 1ST & 2ND WIN MONTHLY</h3><div class="big" id="prizePoolLead">NGN 0</div><div class="prizeSplit"><div><b id="p1Lead">NGN 0</b><br><span>1st 30%</span></div><div><b id="p2Lead">NGN 0</b><br><span>2nd 20%</span></div></div></div>
<div class="leader"><h3>Top Helpers This Month</h3><div id="leaderList"></div></div>
<div class="card"><h3>Invite & Earn +10 Points</h3><p>Share the app. Friend does 1 task = you get +10.</p><button class="task-btn" type="button" onclick="invite()">Copy Invite Link</button></div>
</div>
<div id="profile" class="page">
<div class="top"><div class="logo">Profile</div><div class="badge">Helper</div></div>
<div class="card"><h3>Your Record</h3><p>Name: <b style="color:#fff" id="profileName">-</b><br>Phone: <b style="color:#fff" id="profilePhone">-</b><br>Points: <b style="color:#fff" id="profilePoints">0</b> / 500<br>Level: <b style="color:#fff" id="profileLevel">Beginner</b><br>Streak: <b style="color:#fff" id="profileStreak">0 days</b><br>Status: <b style="color:#fff" id="winnerStatus">Keep Going...</b></p></div>
<div class="card"><h3>Support</h3><p>Need help? Chat with Taiwo.</p><button class="task-btn task-btn2" type="button" onclick="openLink('PASTE_YOUR_WHATSAPP_LINK')">Chat on WhatsApp &rarr;</button></div>
<div id="adminBox" class="admin"><h3>FOUNDER DASHBOARD - Only Taiwo</h3><p>Enter what you earned THIS MONTH. 1st 30% • 2nd 20% • You keep 50%.</p><label style="font-size:12px;font-weight:800">EARNINGS THIS MONTH (NGN)</label><input id="weeklyEarnInput" type="number" placeholder="e.g. 120000"><button class="task-btn" type="button" onclick="saveEarnings()" style="background:#92400E;color:#fff">Save Earnings &rarr; Update Prize</button><p><b>Earnings:</b> NGN <span id="adminEarnInput">0</span><br><b>1st Prize (30%):</b> NGN <span id="adminP1">0</span><br><b>2nd Prize (20%):</b> NGN <span id="adminP2">0</span><br><b>Prize Pool (50%):</b> NGN <span id="adminPrize">0</span><br><b>You Keep (50%):</b> NGN <span id="adminKeep">0</span><br><b>Helpers:</b> <span id="adminHelpers">0</span> • <b>Points:</b> <span id="adminPoints">0</span> • <b>Tasks:</b> <span id="adminToday">0</span> • <b>Winners:</b> <span id="adminWinners">0</span><br><b>Top:</b> <span id="adminTop">-</span><br><b>Proofs:</b> <span id="adminCodes">None yet</span></p><button class="task-btn" type="button" onclick="resetMonth()" style="background:#DC2626;color:#fff">RESET MONTH - New Month Start</button><button class="task-btn" type="button" onclick="exportData()" style="background:#92400E;color:#fff">Download All Data</button></div>
<p style="text-align:center;font-size:11px;color:#475569;padding:10px">Founder: Tap any logo 5 times to unlock Dashboard</p>
</div>
<div class="bottom"><button class="active" type="button" onclick="showPage('home',this)">Home</button><button type="button" onclick="showPage('tasks',this)">Tasks</button><button type="button" onclick="showPage('helpers',this)">Leaders</button><button type="button" onclick="showPage('profile',this)">Profile</button></div>
<script>
let helper=localStorage.getItem('te_helper')||'';let phone=localStorage.getItem('te_phone')||'';
let points=parseInt(localStorage.getItem('te_points_v29')||0);let done=parseInt(localStorage.getItem('te_done')||0);let total=parseInt(localStorage.getItem('te_total')||0);
let totalPoints=parseInt(localStorage.getItem('te_totalPoints')||0);
let submitted=JSON.parse(localStorage.getItem('te_submitted')||'[]');let codes=JSON.parse(localStorage.getItem('te_codes')||'[]');let board=JSON.parse(localStorage.getItem('te_board')||'[]');
let streak=parseInt(localStorage.getItem('te_streak')||0);let todayTasks=parseInt(localStorage.getItem('te_todayTasks')||0);let todayDate=localStorage.getItem('te_todayDate')||'';let missionDone=localStorage.getItem('te_missionDone')==='1';
let weeklyEarn=parseInt(localStorage.getItem('te_weeklyEarn')||0);let taps=0;
function fmt(n){return 'NGN '+Number(n||0).toLocaleString();}
function prizePool(){return Math.floor(weeklyEarn*0.5);}
function prize1(){return Math.floor(weeklyEarn*0.30);}
function prize2(){return Math.floor(weeklyEarn*0.20);}
function levelName(){if(points>=500)return 'Champion';if(points>=400)return 'Gold';if(points>=250)return 'Silver';if(points>=100)return 'Bronze';return 'Beginner';}
function login(){let n=document.getElementById('helperName').value.trim();let p=document.getElementById('helperPhone').value.trim();if(!n||!p){alert('Enter name + WhatsApp');return;}helper=n;phone=p;localStorage.setItem('te_helper',n);localStorage.setItem('te_phone',p);showPage('home');updateUI();}
function saveEarnings(){let v=parseInt(document.getElementById('weeklyEarnInput').value||0);if(!v){alert('Enter amount e.g. 120000');return;}weeklyEarn=v;localStorage.setItem('te_weeklyEarn',v);updateUI();alert('Saved! 1st: '+fmt(prize1())+' • 2nd: '+fmt(prize2())+' • You keep: '+fmt(weeklyEarn-prize1()-prize2()));}
function resetMonth(){if(!confirm('Reset month? This clears points for new month. Copy data first!'))return;points=0;done=0;totalPoints=0;board=[];submitted=[];codes=[];localStorage.setItem('te_points_v29',0);localStorage.setItem('te_done',0);localStorage.setItem('te_totalPoints',0);localStorage.setItem('te_board',JSON.stringify([]));localStorage.setItem('te_submitted',JSON.stringify([]));localStorage.setItem('te_codes',JSON.stringify([]));updateUI();alert('Month reset! New month started.');}
function addPoints(p,msg){points+=p;totalPoints+=p;localStorage.setItem('te_points_v29',points);localStorage.setItem('te_totalPoints',totalPoints);updateBoard();updateUI();if(msg)alert(msg);}
function updateBoard(){let f=board.find(x=>x.name===helper);if(f){f.points=points;f.done=done;}else if(helper){board.push({name:helper,points:points,done:done});}board.sort((a,b)=>b.points-a.points);localStorage.setItem('te_board',JSON.stringify(board));}
function checkToday(){let t=new Date().toDateString();if(todayDate!==t){todayDate=t;todayTasks=0;missionDone=false;localStorage.setItem('te_todayDate',t);localStorage.setItem('te_todayTasks',0);localStorage.setItem('te_missionDone','0');}}
function updateUI(){checkToday();let pool=prizePool();let p1=prize1(),p2=prize2();
['prizePoolLogin','prizePoolHome','prizePoolLead'].forEach(id=>{let el=document.getElementById(id);if(el)el.innerText=fmt(pool);});
[['p1Login',p1],['p2Login',p2],['p1Home',p1],['p2Home',p2],['p1Lead',p1],['p2Lead',p2]].forEach(([id,v])=>{let el=document.getElementById(id);if(el)el.innerText=fmt(v);});
let ae=document.getElementById('adminEarnInput');if(ae)ae.innerText=weeklyEarn.toLocaleString();let ap=document.getElementById('adminPrize');if(ap)ap.innerText=pool.toLocaleString();let ap1=document.getElementById('adminP1');if(ap1)ap1.innerText=p1.toLocaleString();let ap2=document.getElementById('adminP2');if(ap2)ap2.innerText=p2.toLocaleString();let ak=document.getElementById('adminKeep');if(ak)ak.innerText=(weeklyEarn-p1-p2).toLocaleString();
let e=(id,v)=>{let el=document.getElementById(id);if(el)el.innerText=v;};
e('myPoints',points);e('doneCount',done);e('streakCount',streak);e('pointsBadge',points+' pts');e('profilePoints',points);e('profileDone',done);e('profileName',helper||'-');e('profilePhone',phone||'-');e('profileStreak',streak+' days');e('profileLevel',levelName());e('levelText','Level: '+levelName());e('prizeText','You have '+points+' / 500 points');let pb=document.getElementById('prizeBar');if(pb)pb.style.width=Math.min(points/500*100,100)+'%';e('winnerStatus',points>=500?'CHAMPION! Awaiting Verification':'Keep Going... '+(500-points)+' points to WIN');e('helloBadge',helper?helper.split(' ')[0]:'Helper');if(helper){let g=document.getElementById('greeting');if(g)g.innerHTML='Good day,<br>'+helper.split(' ')[0]+'.';}
e('missionText',missionDone?'Daily Mission Done! +10 Bonus Added':'Do 2 tasks today for +10 bonus. Today: '+todayTasks+'/2');let mb=document.getElementById('missionBar');if(mb)mb.style.width=Math.min(todayTasks/2*100,100)+'%';
let list=document.getElementById('leaderList');if(list){list.innerHTML='';let sorted=[...board].sort((a,b)=>b.points-a.points).slice(0,10);if(sorted.length===0)list.innerHTML='<div class="leader-row"><span>You - Be First</span><span>0 pts</span></div>';sorted.forEach((u,i)=>{let cls=i===0?'rank':'rank rank2';let vip=u.points>=300?' ⭐ VIP':'';let me=u.name===helper?' (You)':'';list.innerHTML+='<div class="leader-row"><span><span class="'+cls+'">'+(i+1)+'</span> '+u.name+me+vip+'</span><span><b>'+u.points+' pts</b></span></div>';});e('adminTop',sorted.length?sorted[0].name+' - '+sorted[0].points+' pts':'-');}
e('adminHelpers',board.length||1);e('adminPoints',totalPoints);e('adminToday',total);e('adminWinners',board.filter(x=>x.points>=500).length);e('adminCodes',codes.length?codes.join(' | '):'None yet');
submitted.forEach(n=>{let b=document.getElementById('btn'+n);if(b){b.disabled=true;b.innerText='Submitted ✓ +10 Points';}});
let today=new Date().toDateString();e('checkinBtn',localStorage.getItem('te_checkin')===today?'Claimed Today ✓':'Claim +5 Points');e('spinBtn',localStorage.getItem('te_spin')===today?'Spun Today ✓ +5 Already':'Spin Now +5');let mb2=document.getElementById('mysteryBtn');if(mb2){mb2.innerText=done>=5?(localStorage.getItem('te_mystery')===today?'Mystery Opened Today ✓':'Open Mystery Box'):'Locked - Do 5 Tasks';mb2.disabled=done<5||localStorage.getItem('te_mystery')===today;}
let now=new Date();let last=new Date(now.getFullYear(),now.getMonth()+1,0);let diff=last-now;let d=Math.floor(diff/86400000);let h=Math.floor(diff%86400000/3600000);e('countdown','Ends '+last.toDateString()+' - '+d+'d '+h+'h left');e('countdown2',d+' days '+h+' hours left this month');
}
function showPage(id,btn){document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));let pg=document.getElementById(id);if(pg)pg.classList.add('active');document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active'));if(btn)btn.classList.add('active');window.scrollTo(0,0);}
function openLink(url){if(!url||url.includes('PASTE_YOUR')){alert('Founder: Replace PASTE_YOUR_ link first.');return;}window.open(url,'_blank');}
function submitTask(n,inputId,btnId){if(submitted.includes(n)){alert('Already submitted.');return;}let v=document.getElementById(inputId).value.trim();if(!v){alert('Enter proof first.');return;}done++;total++;todayTasks++;submitted.push(n);codes.push(helper+': Task'+n+'='+v+' (10pts)');localStorage.setItem('te_done',done);localStorage.setItem('te_total',total);localStorage.setItem('te_todayTasks',todayTasks);localStorage.setItem('te_submitted',JSON.stringify(submitted));localStorage.setItem('te_codes',JSON.stringify(codes));addPoints(10,'Thank you! +10 Points. Total: '+points+' / 500');document.getElementById(inputId).value='';if(todayTasks>=2&&!missionDone){missionDone=true;localStorage.setItem('te_missionDone','1');addPoints(10,'Daily Mission Done! +10 Bonus');}updateUI();}
function checkin(){let today=new Date().toDateString();if(localStorage.getItem('te_checkin')===today){alert('Already claimed today.');return;}localStorage.setItem('te_checkin',today);let last=localStorage.getItem('te_streakDay')||'';let y=new Date();y.setDate(y.getDate()-1);if(last===y.toDateString()){streak++;}else if(last!==today){streak=1;}localStorage.setItem('te_streak',streak);localStorage.setItem('te_streakDay',today);let bonus=0;if(streak===3)bonus=10;if(streak===7)bonus=25;addPoints(5,'+5 Points Check-In! Streak: '+streak+' days');if(bonus>0)addPoints(bonus,'Streak Bonus! +'+bonus+' Points');}
function spin(){let today=new Date().toDateString();if(localStorage.getItem('te_spin')===today){alert('Already spun today.');return;}localStorage.setItem('te_spin',today);document.getElementById('spinResult').innerText='You won +5 Points!';addPoints(5,'Spin! +5 Points');}
function openMystery(){let today=new Date().toDateString();if(localStorage.getItem('te_mystery')===today){alert('Already opened today.');return;}localStorage.setItem('te_mystery',today);let win=[10,10,20,20,30][Math.floor(Math.random()*5)];addPoints(win,'Mystery Box! You won +'+win+' Points!');}
function invite(){try{navigator.clipboard.writeText(location.href).then(()=>alert('Invite link copied! Friend does 1 task = you get +10 pts. Tell Taiwo.'));}catch(e){alert('Copy link: '+location.href);}}
function exportData(){let txt='TAIWO EARN V29 MONTHLY Earnings: '+weeklyEarn+' 1st: '+prize1()+' 2nd: '+prize2()+' Helpers: '+JSON.stringify(board)+' Codes: '+codes.join(' | ');try{navigator.clipboard.writeText(txt).then(()=>alert('Data copied!')); }catch(e){prompt('Copy:',[STRIPPED]
document.querySelectorAll('.logo').forEach(logo=>{logo.addEventListener('click',()=>{taps++;if(taps>=5){document.getElementById('adminBox').style.display='block';showPage('profile');alert('Founder Dashboard Unlocked.');taps=0;}});});
if(helper){showPage('home');}updateBoard();updateUI();
</script></body></html>"""
st.markdown(html_code, unsafe_allow_html=True)
