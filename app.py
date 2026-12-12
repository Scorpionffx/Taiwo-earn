<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Taiwo Earn</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:'Inter',-apple-system,Segoe UI,Roboto,sans-serif}
body{background:#0F172A;color:#F1F5F9;min-height:100vh}
.top{padding:20px 18px 10px;display:flex;justify-content:space-between;align-items:center}
.logo{font-size:24px;font-weight:900;letter-spacing:-0.5px}
.logo span{color:#38BDF8}
.badge{background:#1E293B;padding:7px 12px;border-radius:100px;font-size:12px;color:#94A3B8}
.hero{margin:14px 18px;background:linear-gradient(135deg,#0EA5E9,#7C3AED);padding:22px;border-radius:20px}
.hero h2{font-size:22px;line-height:1.2}
.hero p{font-size:13px;opacity:.9;margin-top:8px;line-height:1.5}
.hero-btn{margin-top:16px;background:white;color:#0F172A;border:none;padding:12px 18px;border-radius:12px;font-weight:800;width:100%;cursor:pointer}
.card{margin:12px 18px;background:#1E293B;border:1px solid #334155;padding:16px;border-radius:18px}
.card h3{font-size:15px}
.card p{font-size:12.5px;color:#94A3B8;margin-top:6px;line-height:1.5}
.progress{height:8px;background:#0F172A;border-radius:100px;margin-top:12px;overflow:hidden}
.progress i{display:block;height:100%;background:#38BDF8;width:33%}
.row{display:flex;gap:10px;margin:0 18px}
.mini{flex:1;background:#1E293B;border:1px solid #334155;padding:14px;border-radius:16px;text-align:center}
.mini b{font-size:20px;display:block}
.mini span{font-size:11px;color:#94A3B8}
.tabs{display:flex;gap:8px;margin:16px 18px;overflow:auto}
.tab{white-space:nowrap;padding:10px 16px;border-radius:100px;border:1px solid #334155;background:#1E293B;font-size:13px;cursor:pointer}
.tab.active{background:white;color:#0F172A;font-weight:700}
.task{background:#1E293B;border:1px solid #334155;margin:0 18px 12px;padding:16px;border-radius:18px}
.task-top{display:flex;justify-content:space-between;align-items:center}
.tag{font-size:11px;padding:5px 9px;border-radius:100px;background:#0F172A;border:1px solid #334155;color:#38BDF8}
.task h4{font-size:15px;margin-top:10px}
.task p{font-size:12.5px;color:#94A3B8;margin-top:6px;line-height:1.5}
.task-btn{margin-top:12px;width:100%;padding:12px;border-radius:12px;border:none;background:#38BDF8;color:#0F172A;font-weight:800;cursor:pointer}
.task-btn2{background:#1E293B;color:white;border:1px solid #334155}
.feed{margin:12px 18px;background:#1E293B;border:1px solid #334155;padding:16px;border-radius:18px}
.feed-item{display:flex;gap:10px;margin-top:12px;padding-top:12px;border-top:1px solid #334155}
.avatar{width:36px;height:36px;border-radius:100px;background:#38BDF8;display:flex;align-items:center;justify-content:center;font-weight:800;color:#0F172A;flex-shrink:0}
.feed-item b{font-size:13px}
.feed-item p{font-size:12.5px;color:#94A3B8;margin-top:2px}
input{width:100%;padding:13px;border-radius:12px;border:1px solid #334155;background:#0F172A;color:white;margin-top:10px;outline:none}
.leader{margin:12px 18px;background:#1E293B;border:1px solid #334155;padding:16px;border-radius:18px}
.leader-row{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid #334155;font-size:13px}
.leader-row:last-child{border:none}
.rank{width:28px;height:28px;border-radius:100px;background:#F59E0B;color:#0F172A;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:12px}
.admin{margin:12px 18px;background:#FEF3C7;color:#0F172A;padding:16px;border-radius:18px;display:none}
.admin h3{color:#92400E}
.admin p{font-size:12.5px;margin-top:6px;line-height:1.5;color:#78350F}
.bottom{position:fixed;bottom:0;left:0;right:0;background:#0F172A;border-top:1px solid #334155;display:flex;padding:10px 10px 18px;gap:6px}
.bottom button{flex:1;padding:12px;border:none;border-radius:12px;background:transparent;color:#94A3B8;font-weight:700;cursor:pointer}
.bottom button.active{background:white;color:#0F172A}
.page{display:none;padding-bottom:90px}
.page.active{display:block}
.motivate{margin:12px 18px;background:#111827;border:1px solid #38BDF8;padding:14px;border-radius:16px;font-size:13px;line-height:1.6;color:#E0F2FE}
.support{margin:12px 18px;text-align:center;font-size:12px;color:#64748B;padding-bottom:10px}
</style>
</head>
<body>

<!-- HOME -->
<div id="home" class="page active">
  <div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge" id="streakBadge">🔥 1 Day Streak</div></div>

  <div class="hero">
    <h2 id="greeting">Good morning,<br>Welcome back.</h2>
    <p id="motivateText">You are doing great. Complete today's mission and keep your streak alive. Your consistency inspires others.</p>
    <button class="hero-btn" onclick="showPage('tasks')">Start Today's Tasks →</button>
  </div>

  <div class="row">
    <div class="mini"><b id="doneCount">0</b><span>Tasks Done</span></div>
    <div class="mini"><b id="missionCount">0 / 3</b><span>Today's Mission</span></div>
    <div class="mini"><b id="rankCount">#--</b><span>Your Rank</span></div>
  </div>

  <div class="card">
    <h3>Today's Mission Progress</h3>
    <p>Complete 3 tasks to finish today's mission and unlock tomorrow's tasks.</p>
    <div class="progress"><i id="progressBar"></i></div>
    <p style="margin-top:10px" id="progressText">0 of 3 completed</p>
  </div>

  <div class="motivate">💬 <b>Message from Taiwo Earn:</b><br><span id="dailyMsg">New tasks are live. Who will be first to complete today? We believe in you.</span></div>

  <div class="card">
    <h3>How It Works</h3>
    <p>1. Choose a task below<br>2. Complete it carefully<br>3. Enter the code you receive<br>4. Your contribution is recorded</p>
  </div>

  <div class="support">Need help? Tap Support below.</div>
</div>

<!-- TASKS -->
<div id="tasks" class="page">
  <div class="top"><div class="logo">Tasks</div><div class="badge">3 Available</div></div>
  <div class="tabs"><div class="tab active">All Tasks</div><div class="tab">App Task</div><div class="tab">Email Task</div><div class="tab">Referral Task</div></div>

  <div class="task">
    <div class="task-top"><span class="tag">APP TASK • INSTANT</span><span style="font-size:12px;color:#94A3B8">Task 1</span></div>
    <h4>Install & Explore App</h4>
    <p>Open the task, follow instructions carefully, install and explore. When you finish, you will receive a code. Enter it below.</p>
    <button class="task-btn" onclick="openLink('PASTE_YOUR_OGADS_LINK')">Open Task →</button>
    <input placeholder="Enter code from task page" id="code1">
    <button class="task-btn task-btn2" onclick="submitTask(1,'code1')">Submit Proof</button>
  </div>

  <div class="task">
    <div class="task-top"><span class="tag">EMAIL TASK • EASY</span><span style="font-size:12px;color:#94A3B8">Task 2</span></div>
    <h4>Quick Email Task</h4>
    <p>Open task, enter your email and complete the simple step. Copy the code shown and paste it here.</p>
    <button class="task-btn" onclick="openLink('PASTE_YOUR_CPALEAD_LINK')">Open Task →</button>
    <input placeholder="Enter code from task page" id="code2">
    <button class="task-btn task-btn2" onclick="submitTask(2,'code2')">Submit Proof</button>
  </div>

  <div class="task">
    <div class="task-top"><span class="tag">REFERRAL TASK • FAST</span><span style="font-size:12px;color:#94A3B8">Task 3</span></div>
    <h4>PalmPay Referral Task</h4>
    <p>Install PalmPay with our link, register and explore. Enter your PalmPay username as proof.</p>
    <button class="task-btn" onclick="openLink('PASTE_YOUR_PALMPAY_LINK')">Open PalmPay Task →</button>
    <input placeholder="Enter your PalmPay username" id="code3">
    <button class="task-btn task-btn2" onclick="submitTask(3,'code3')">Submit Proof</button>
  </div>

  <div class="task">
    <div class="task-top"><span class="tag">REFERRAL TASK • FAST</span><span style="font-size:12px;color:#94A3B8">Task 4</span></div>
    <h4>OPay Referral Task</h4>
    <p>Install OPay with our link, register and explore. Enter your OPay username as proof.</p>
    <button class="task-btn" onclick="openLink('PASTE_YOUR_OPAY_LINK')">Open OPay Task →</button>
    <input placeholder="Enter your OPay username" id="code4">
    <button class="task-btn task-btn2" onclick="submitTask(4,'code4')">Submit Proof</button>
  </div>

  <div class="motivate">💡 <b>Tip:</b> Do tasks slowly and honestly. Rushing or faking will cause your contribution to be rejected. Quality matters more than speed.</div>
</div>

<!-- COMMUNITY -->
<div id="community" class="page">
  <div class="top"><div class="logo">Community</div><div class="badge">Live</div></div>
  <div class="card"><h3>📣 Announcements</h3><p id="announceText">Good morning everyone. New tasks are live today. Thank you for your continued support. Let's make today count.</p></div>
  <div class="feed">
    <h3>Recent Activity</h3>
    <div id="feedList">
      <div class="feed-item"><div class="avatar">A</div><div><b>Helper A</b><p>Completed 3 tasks today • Well done!</p></div></div>
      <div class="feed-item"><div class="avatar" style="background:#A78BFA">B</div><div><b>Helper B</b><p>Completed 2 tasks • Keep going!</p></div></div>
      <div class="feed-item"><div class="avatar" style="background:#F59E0B">C</div><div><b>Helper C</b><p>7 days streak! Amazing consistency.</p></div></div>
    </div>
  </div>
  <div class="leader">
    <h3>🏆 Top Helpers This Week</h3>
    <div class="leader-row"><span style="display:flex;gap:10px;align-items:center"><span class="rank">1</span>Helper A</span><span>24 Tasks</span></div>
    <div class="leader-row"><span style="display:flex;gap:10px;align-items:center"><span class="rank" style="background:#94A3B8">2</span>Helper B</span><span>19 Tasks</span></div>
    <div class="leader-row"><span style="display:flex;gap:10px;align-items:center"><span class="rank" style="background:#B45309">3</span>Helper C</span><span>15 Tasks</span></div>
    <div class="leader-row"><span style="display:flex;gap:10px;align-items:center"><span class="rank" style="background:#1E293B;color:white;border:1px solid #334155">4</span>You</span><span id="yourTasks">0 Tasks</span></div>
  </div>
  <div class="motivate">💬 <b>Encouragement:</b><br>You don't need to be perfect. You just need to be consistent. One task today is better than zero.</div>
</div>

<!-- PROFILE / FOUNDER -->
<div id="profile" class="page">
  <div class="top"><div class="logo">My Profile</div><div class="badge">Member</div></div>
  <div class="card"><h3>Your Progress</h3><p>Tasks Completed: <b id="profileDone">0</b><br>Streak: <b>1 Day</b><br>Rank: <b>Top Helper</b></p></div>
  <div class="card"><h3>Invite Friends</h3><p>Share Taiwo Earn with friends and family. When they join and complete tasks, your community grows stronger.</p><button class="task-btn" onclick="invite()">Copy Invite Link</button></div>
  <div class="card"><h3>Support</h3><p>Have a question about a task? Our team is here to help.</p><button class="task-btn task-btn2" onclick="openLink('PASTE_YOUR_WHATSAPP_LINK')">Chat With Support →</button></div>

  <!-- FOUNDER ONLY - Hidden by default, tap 5 times on logo to show -->
  <div id="adminBox" class="admin">
    <h3>🔐 Founder Dashboard - Only You See This</h3>
    <p><b>Total Helpers:</b> <span id="adminHelpers">1</span><br><b>Tasks Today:</b> <span id="adminToday">0</span><br><b>Pending Approvals:</b> <span id="adminPending">0</span><br><b>Pending Codes:</b> <span id="adminCodes">None yet</span></p>
    <p><b>Withdraw Guide - Bybit:</b><br>1. OGAds / CPAlead pay USDT to your Bybit<br>2. Open Bybit → P2P → Sell USDT → NGN<br>3. Buyer sends Naira to your OPay<br>4. Confirm in OPay first, then click Release in Bybit. Never release before you see money.</p>
    <p><b>Reminder:</b> Approve only real proofs. Reject fake codes. Quality keeps your accounts safe.</p>
  </div>
  <p style="text-align:center;font-size:11px;color:#475569;padding:10px">Tap the logo 5 times to unlock Founder Dashboard</p>
</div>

<div class="bottom">
  <button class="active" onclick="showPage('home',this)">Home</button>
  <button onclick="showPage('tasks',this)">Tasks</button>
  <button onclick="showPage('community',this)">Community</button>
  <button onclick="showPage('profile',this)">Profile</button>
</div>

<script>
let done=parseInt(localStorage.getItem('te_done')||0);
let taps=0;
const messages=[
"New tasks are live. Who will be first to complete today? We believe in you.",
"You are doing great. One task today is better than zero. Keep going.",
"Consistency beats speed. Thank you for showing up again today.",
"Your support means a lot. The community is growing because of you.",
"Don't give up. You are closer than you think. Complete today's mission."
];
function updateUI(){
 document.getElementById('doneCount').innerText=done;
 document.getElementById('profileDone').innerText=done;
 document.getElementById('yourTasks').innerText=done+' Tasks';
 let mission=Math.min(done,3);
 document.getElementById('missionCount').innerText=mission+' / 3';
 document.getElementById('progressBar').style.width=(mission/3*100)+'%';
 document.getElementById('progressText').innerText=mission+' of 3 completed';
 document.getElementById('dailyMsg').innerText=messages[done%messages.length];
 document.getElementById('adminToday').innerText=done;
 document.getElementById('adminPending').innerText=done;
}
function showPage(id,btn){
 document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
 document.getElementById(id).classList.add('active');
 document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active'));
 if(btn) btn.classList.add('active');
 window.scrollTo(0,0);
}
function openLink(url){
 if(url.includes('PASTE_YOUR')){
   alert('Founder: Please replace PASTE_YOUR_ link in the code with your real link first. This task will be live after you paste it.');
   return;
 }
 window.open(url,'_blank');
}
function submitTask(n,inputId){
 let v=document.getElementById(inputId).value.trim();
 if(!v){alert('Please enter the code from the task page first.');return;}
 done++; localStorage.setItem('te_done',done); updateUI();
 let msgs=["Well done! Task submitted. You are one step closer to today's goal. Keep going.","Amazing! Your proof is received. Thank you for your support.","Excellent! You are consistent. The community appreciates you."];
 alert(msgs[done%3]);
 if(done>=3){alert('🎉 Mission Complete! You completed all tasks today. You are a Top Helper. Thank you!');}
 document.getElementById(inputId).value='';
}
function invite(){
 let link=location.href;
 navigator.clipboard.writeText(link).then(()=>alert('Invite link copied! Share it on WhatsApp.'));
}
document.querySelector('.logo').addEventListener('click',()=>{
 taps++; if(taps>=5){document.getElementById('adminBox').style.display='block'; alert('Founder Dashboard Unlocked. Only you see this.'); taps=0;}
});
let h=new Date().getHours();
document.getElementById('greeting').innerHTML=(h<12?'Good morning,':h<18?'Good afternoon,':'Good evening,')+'<br>Welcome back.';
updateUI();
</script>
</body>
</html>
