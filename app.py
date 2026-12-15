import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Taiwo Earn", page_icon="💰", layout="centered")
st.markdown("<style>#MainMenu,footer,header{visibility:hidden}.block-container{padding:0!important;max-width:480px}</style>", unsafe_allow_html=True)
H = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{margin:0;padding:0;box-sizing:border-box;font-family:system-ui}
body{background:#070B18;color:#E2E8F0;padding-bottom:20px}
.top{padding:18px 16px;display:flex;justify-content:space-between}
.logo{font-size:24px;font-weight:900;color:#fff}.logo span{color:#C9A227}
.badge{background:#C9A227;color:#000;padding:7px 12px;border-radius:100px;font-size:11px;font-weight:800}
.prize{margin:12px 16px;background:linear-gradient(135deg,#151F36,#1E2A1A);border:1px solid #C9A227;padding:20px;border-radius:22px;text-align:center}
.prize .big{font-size:32px;font-weight:900;color:#fff}
.prize p{font-size:13px;color:#94A3B8;line-height:1.6}
.split{display:flex;gap:8px;margin-top:10px}.split div{flex:1;background:rgba(255,255,255,.07);border-radius:12px;padding:10px}.split b{color:#fff}
.card{margin:12px 16px;background:#121C30;padding:18px;border-radius:20px}
.card h3{color:#fff}.card p{color:#94A3B8;font-size:13px;margin-top:6px;line-height:1.6}
.bar{height:10px;background:#000;border-radius:100px;margin-top:10px;overflow:hidden}.bar i{display:block;height:100%;background:#C9A227;width:0%}
.row{display:flex;gap:10px;margin:0 16px}.mini{flex:1;background:#121C30;padding:14px;border-radius:16px;text-align:center}.mini b{font-size:20px;color:#fff}
.task{margin:0 16px 12px;background:#121C30;padding:18px;border-radius:20px}
.task h4{color:#fff;margin-top:8px}.task p{color:#94A3B8;font-size:13px}
.btn{margin-top:10px;width:100%;padding:14px;border-radius:12px;border:none;background:linear-gradient(90deg,#C9A227,#F5D76E);color:#000;font-weight:900;cursor:pointer}
.btn2{background:#000;color:#fff;border:1px solid #444}
input,select{width:100%;padding:13px;border-radius:12px;border:1px solid #444;background:#000;color:#fff;margin-top:10px}
.lrow{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid #222;font-size:13px}
.admin{margin:12px 16px;background:#FFFBEB;color:#000;padding:16px;border-radius:18px;display:none}
.bottom{position:sticky;bottom:0;background:#070B18;display:flex;padding:10px;gap:6px}
.bottom button{flex:1;padding:13px;border:none;border-radius:12px;background:transparent;color:#94A3B8;font-weight:800}.bottom button.active{background:#fff;color:#000}
.page{display:none}.page.active{display:block}
</style></head><body>
<div id="login" class="page active"><div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge">OGADS ONLY</div></div>
<div class="prize"><div style="color:#C9A227;font-size:11px;letter-spacing:1px">MONTHLY PRIZE POOL</div><div class="big" id="pL">NGN 0</div><p>1st <b style="color:#fff">30%</b> • 2nd <b style="color:#fff">20%</b><br><b style="color:#fff">500 Points = Win</b></p><div class="split"><div><b id="aL">NGN 0</b><br><span>1st 30%</span></div><div><b id="bL">NGN 0</b><br><span>2nd 20%</span></div></div><p id="cd1" style="margin-top:8px"></p></div>
<div class="card"><h2 style="color:#fff">Welcome back 👋</h2><p>OGADS ONLY • Task=10pts • Check-In=5 • Spin=5</p><input id="n" placeholder="Full Name"><input id="ph" placeholder="WhatsApp Number"><button class="btn" onclick="login()">Continue →</button></div></div>
<div id="home" class="page"><div class="top"><div class="logo">Taiwo <span>Earn</span></div><div class="badge" id="hi">Helper</div></div>
<div class="prize"><div style="color:#C9A227;font-size:11px">MONTHLY PRIZE</div><div class="big" id="pH">NGN 0</div><p id="pt">0 / 500 points</p><div class="bar"><i id="bar"></i></div><div class="split"><div><b id="aH">NGN 0</b><br><span>1st 30%</span></div><div><b id="bH">NGN 0</b><br><span>2nd 20%</span></div></div><p id="cd2" style="margin-top:8px"></p><p id="lv" style="color:#fff;font-weight:800">Level: Beginner</p></div>
<div class="card"><h3>🔔 Reminder</h3><p id="rem">Claim check-in today</p><p style="color:#F5D76E">⏰ <span id="remT">8:00 AM</span> - Set phone alarm</p></div>
<div class="card"><h3>🎯 Daily Mission</h3><p id="mt">Do 2 OGADS tasks for +10 bonus</p><div class="bar"><i id="mb"></i></div></div>
<div class="row"><div class="mini"><b id="myP">0</b><br><span style="color:#94A3B8;font-size:11px">Points</span></div><div class="mini"><b id="myD">0</b><br><span style="color:#94A3B8;font-size:11px">Tasks</span></div><div class="mini"><b id="myS">0</b><br><span style="color:#94A3B8;font-size:11px">Streak</span></div></div>
<div class="card"><h3>Daily Check-In +5</h3><button class="btn" id="cb" onclick="chk()">Claim +5 Points</button></div>
<div class="card" style="text-align:center"><div style="font-size:34px">🎡</div><h3>Daily Spin +5</h3><button class="btn" id="sb" onclick="spn()">Spin Now +5</button></div>
<div class="card"><h3>🎁 Mystery Box</h3><button class="btn" id="myb" onclick="mys()" disabled>Locked - Do 5 Tasks</button></div>
<div class="card"><h3>⚡ Live Activity</h3><p id="feed">No activity yet</p></div></div>
<div id="tasks" class="page"><div class="top"><div class="logo">OGADS Tasks</div><div class="badge" id="pb">0 pts</div></div>
<div class="card" style="text-align:center"><h3>🔒 OGADS ONLY</h3><p>Install, open 2 mins, submit proof. Fake = Ban.</p></div>
<div class="task"><b style="color:#F5D76E;font-size:11px">OGADS • 10 PTS • APP</b><h4>📱 OGADS App Install 1</h4><p>Install via OGADS, open 2 mins.</p><button class="btn" onclick="op('PASTE_YOUR_OGADS_LINK_1')">Open Task 1 →</button><input id="c1" placeholder="Proof code"><button class="btn btn2" id="b1" onclick="sub(1,'c1','b1')">Submit +10</button></div>
<div class="task"><b style="color:#F5D76E;font-size:11px">OGADS • 10 PTS • GAME</b><h4>🎮 OGADS Game Install</h4><p>Install game, play 2 mins.</p><button class="btn" onclick="op('PASTE_YOUR_OGADS_LINK_2')">Open Game →</button><input id="c2" placeholder="Proof / Username"><button class="btn btn2" id="b2" onclick="sub(2,'c2','b2')">Submit +10</button></div>
<div class="task"><b style="color:#F5D76E;font-size:11px">OGADS • 10 PTS • SURVEY</b><h4>📝 OGADS Survey</h4><p>Complete survey honestly.</p><button class="btn" onclick="op('PASTE_YOUR_OGADS_LINK_3')">Open Survey →</button><input id="c3" placeholder="Proof code"><button class="btn btn2" id="b3" onclick="sub(3,'c3','b3')">Submit +10</button></div>
<div class="task"><b style="color:#F5D76E;font-size:11px">OGADS • 10 PTS • OFFERWALL</b><h4>🎁 OGADS Offerwall</h4><p>Complete any offer.</p><button class="btn" onclick="op('PASTE_YOUR_OGADS_LINK_4')">Open Offerwall →</button><input id="c4" placeholder="Proof code"><button class="btn btn2" id="b4" onclick="sub(4,'c4','b4')">Submit +10</button></div></div>
<div id="leaders" class="page"><div class="top"><div class="logo">Leaderboard</div><div class="badge">500 = Win</div></div>
<div class="prize"><div class="big" id="pD">NGN 0</div><div class="split"><div><b id="aD">NGN 0</b><br><span>1st 30%</span></div><div><b id="bD">NGN 0</b><br><span>2nd 20%</span></div></div></div>
<div class="card"><h3>🏆 Top This Month</h3><div id="ll"></div></div>
<div class="card"><h3>Invite +10</h3><p>Friend does 1 OGADS task = you get +10</p><button class="btn" onclick="inv()">Copy Invite Link</button></div></div>
<div id="profile" class="page"><div class="top"><div class="logo">Profile</div><div class="badge">Helper</div></div>
<div class="card"><h3>Your Record</h3><p>Name: <b style="color:#fff" id="pn">-</b><br>Points: <b style="color:#fff" id="pp">0</b> / 500<br>Level: <b style="color:#fff" id="pl">Beginner</b><br>Status: <b style="color:#fff" id="ps">Keep Going</b></p></div>
<div class="card"><h3>🔔 Reminder Time</h3><select id="rs" onchange="setR(this.value)"><option>7:00 AM</option><option selected>8:00 AM</option><option>9:00 AM</option><option>12:00 PM</option><option>6:00 PM</option><option>8:00 PM</option></select></div>
<div class="card"><h3>Support</h3><button class="btn btn2" onclick="op('PASTE_YOUR_WHATSAPP_LINK')">Chat on WhatsApp →</button></div>
<div id="adminBox" class="admin"><h3>FOUNDER - Taiwo Only</h3><input id="ei" type="number" placeholder="OGADS Earnings This Month e.g. 120000"><button class="btn" onclick="saveE()" style="background:#92400E;color:#fff">Save Earnings</button><p><b>Earnings:</b> NGN <span id="aE">0</span><br><b>1st 30%:</b> NGN <span id="a1">0</span><br><b>2nd 20%:</b> NGN <span id="a2">0</span><br><b>You Keep 50%:</b> NGN <span id="aK">0</span><br><b>Proofs:</b> <span id="aC">None</span></p><button class="btn" onclick="resetM()" style="background:#DC2626;color:#fff">RESET MONTH</button></div>
<p style="text-align:center;font-size:11px;color:#475569;padding:10px">Founder: Tap logo 5 times for Dashboard</p></div>
<div class="bottom"><button class="active" onclick="show('home',this)">Home</button><button onclick="show('tasks',this)">OGADS</button><button onclick="show('leaders',this)">Leaders</button><button onclick="show('profile',this)">Profile</button></div>
<script>
let nm=localStorage.getItem('h')||'',ph=localStorage.getItem('ph')||'';
let pts=+localStorage.getItem('pts')||0,dn=+localStorage.getItem('dn')||0,tt=+localStorage.getItem('tt')||0,stk=+localStorage.getItem('stk')||0;
let subd=JSON.parse(localStorage.getItem('sub')||'[]'),codes=JSON.parse(localStorage.getItem('codes')||'[]'),board=JSON.parse(localStorage.getItem('board')||'[]');
let earn=+localStorage.getItem('earn')||0,taps=0,rem=localStorage.getItem('rem')||'8:00 AM',miss=localStorage.getItem('miss')==='1',tdate=localStorage.getItem('td')||'';
let F=n=>'NGN '+Number(n||0).toLocaleString(),P1=()=>Math.floor(earn*.3),P2=()=>Math.floor(earn*.2),PL=()=>Math.floor(earn*.5);
let LV=()=>pts>=500?'Champion':pts>=400?'Gold':pts>=250?'Silver':pts>=100?'Bronze':'Beginner';
function login(){let n=document.getElementById('n').value.trim(),p=document.getElementById('ph').value.trim();if(!n||!p){alert('Enter name + WhatsApp');return}nm=n;ph=p;localStorage.setItem('h',n);localStorage.setItem('ph',p);show('home');ui()}
function setR(v){rem=v;localStorage.setItem('rem',v);ui();alert('Reminder '+v+' - also set phone alarm!')}
function saveE(){let v=+document.getElementById('ei').value||0;if(!v){alert('Enter amount');return}earn=v;localStorage.setItem('earn',v);ui();alert('Saved! 1st '+F(P1())+' 2nd '+F(P2()))}
function resetM(){if(!confirm('Reset month?'))return;pts=0;dn=0;board=[];subd=[];codes=[];localStorage.setItem('pts',0);localStorage.setItem('dn',0);localStorage.setItem('board','[]');localStorage.setItem('sub','[]');localStorage.setItem('codes','[]');ui();alert('Month reset!')}
function add(p,m){pts+=p;localStorage.setItem('pts',pts);let f=board.find(x=>x.name===nm);if(f){f.points=pts;f.done=dn}else if(nm)board.push({name:nm,points:pts,done:dn});board.sort((a,b)=>b.points-a.points);localStorage.setItem('board',JSON.stringify(board));ui();if(m)alert(m)}
function ui(){let t=new Date().toDateString();if(tdate!==t){tdate=t;tt=0;miss=false;localStorage.setItem('td',t);localStorage.setItem('tt',0);localStorage.setItem('miss','0')}
let E=(id,v)=>{let e=document.getElementById(id);if(e)e.innerText=v};
['pL','pH','pD'].forEach(id=>E(id,F(PL())));[['aL',P1()],['bL',P2()],['aH',P1()],['bH',P2()],['aD',P1()],['bD',P2()]].forEach(([id,v])=>E(id,F(v)));
E('aE',earn.toLocaleString());E('a1',P1().toLocaleString());E('a2',P2().toLocaleString());E('aK',(earn-P1()-P2()).toLocaleString());E('aC',codes.length?codes.join(' | '):'None');
E('myP',pts);E('myD',dn);E('myS',stk);E('pb',pts+' pts');E('pp',pts);E('pn',nm||'-');E('pl',LV());E('lv','Level: '+LV());E('pt','You have '+pts+' / 500 points');E('ps',pts>=500?'CHAMPION!':'Keep Going... '+(500-pts)+' to WIN');E('hi',nm?nm.split(' ')[0]:'Helper');E('remT',rem);
let bar=document.getElementById('bar');if(bar)bar.style.width=Math.min(pts/500*100,100)+'%';
let h=new Date().getHours(),g=h<12?'Good morning':h<17?'Good afternoon':'Good evening';
E('rem',localStorage.getItem('chk')!==t?g+' '+(nm?nm.split(' ')[0]:'Helper')+' - Claim +5 Check-In now!':tt===0?'No OGADS task today - do 1 now!':tt===1?'1 more task = +10 bonus!':'Mission done! Come back tomorrow at '+rem);
E('mt',miss?'Mission Done! +10 Added':'Do 2 OGADS tasks for +10. Today: '+tt+'/2');let mb=document.getElementById('mb');if(mb)mb.style.width=Math.min(tt/2*100,100)+'%';
let L=document.getElementById('ll');if(L){L.innerHTML='';let s=[...board].sort((a,b)=>b.points-a.points).slice(0,10);if(!s.length)L.innerHTML='<div class="lrow"><span>You - Be First</span><span>0 pts</span></div>';s.forEach((u,i)=>{L.innerHTML+='<div class="lrow"><span>'+(i+1)+'. '+u.name+(u.name===nm?' (You)':'')+(u.points>=300?' ⭐ VIP':'')+'</span><span><b>'+u.points+' pts</b></span></div>'})}
let fd=document.getElementById('feed');if(fd)fd.innerHTML=codes.length?codes.slice(-3).reverse().map(c=>'⚡ '+c).join('<br>'):'No activity yet';
subd.forEach(n=>{let b=document.getElementById('b'+n);if(b){b.disabled=true;b.innerText='Submitted ✓ +10'}});
E('cb',localStorage.getItem('chk')===t?'Claimed ✓':'Claim +5 Points');E('sb',localStorage.getItem('spn')===t?'Spun ✓':'Spin Now +5');
let mb2=document.getElementById('myb');if(mb2){mb2.innerText=dn>=5?(localStorage.getItem('mys')===t?'Opened Today ✓':'Open Mystery Box'):'Locked - Do 5 Tasks';mb2.disabled=dn<5||localStorage.getItem('mys')===t}
let now=new Date(),last=new Date(now.getFullYear(),now.getMonth()+1,0),df=last-now,d=Math.floor(df/86400000),hh=Math.floor(df%86400000/3600000);E('cd1','Ends '+last.toDateString()+' - '+d+'d '+hh+'h left');E('cd2',d+' days '+hh+'h left');
let sel=document.getElementById('rs');if(sel)sel.value=rem}
function show(id,b){document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));document.getElementById(id).classList.add('active');document.querySelectorAll('.bottom button').forEach(x=>x.classList.remove('active'));if(b)b.classList.add('active');window.scrollTo(0,0)}
function op(u){if(!u||u.includes('PASTE_YOUR')){alert('Founder: Replace PASTE_YOUR link. OGADS approval pending.');return}window.open(u,'_blank')}
function sub(n,iid,bid){if(subd.includes(n)){alert('Already submitted');return}let v=document.getElementById(iid).value.trim();if(!v){alert('Enter proof');return}dn++;tt++;subd.push(n);codes.push(nm+': OGADS '+n+'='+v);localStorage.setItem('dn',dn);localStorage.setItem('tt',tt);localStorage.setItem('sub',JSON.stringify(subd));localStorage.setItem('codes',JSON.stringify(codes));add(10,'+10 Points! Total: '+pts+' / 500');document.getElementById(iid).value='';if(tt>=2&&!miss){miss=true;localStorage.setItem('miss','1');add(10,'Mission Done! +10 Bonus')}ui()}
function chk(){let t=new Date().toDateString();if(localStorage.getItem('chk')===t){alert('Already claimed');return}localStorage.setItem('chk',t);let y=new Date();y.setDate(y.getDate()-1);if(localStorage.getItem('sd')===y.toDateString())stk++;else stk=1;localStorage.setItem('stk',stk);localStorage.setItem('sd',t);let b=stk===3?10:stk===7?25:0;add(5,'+5 Check-In! Streak: '+stk);if(b)add(b,'Streak Bonus +'+b)}
function spn(){let t=new Date().toDateString();if(localStorage.getItem('spn')===t){alert('Already spun');return}localStorage.setItem('spn',t);add(5,'Spin! +5 Points')}
function mys(){let t=new Date().toDateString();if(localStorage.getItem('mys')===t){alert('Already opened');return}localStorage.setItem('mys',t);let w=[10,10,20,20,30][Math.floor(Math.random()*5)];add(w,'Mystery! +'+w)}
function inv(){try{navigator.clipboard.writeText(location.href).then(()=>alert('Invite copied!'))}catch(e){alert(location.href)}}
document.querySelectorAll('.logo').forEach(l=>l.addEventListener('click',()=>{taps++;if(taps>=5){document.getElementById('adminBox').style.display='block';show('profile');alert('Founder Dashboard Unlocked');taps=0}}));
if(nm)show('home');ui();
</script></body></html>"""
components.html(H, height=1100, scrolling=True)
