import streamlit as st
from datetime import datetime, date
import random

st.set_page_config(page_title="Taiwo Earn - Premium", page_icon="💰", layout="centered")

# --- STATE ---
for k, v in {
    "page": "home", "name": "David", "phone": "07036325587",
    "points": 0, "done": 0, "streak": 0, "tasks_done": [],
    "board": [], "earnings": 0, "taps": 0,
    "checked_date": "", "spun_date": "", "today_tasks": 0, "today_date": "",
    "mission_done": False, "reminder_time": "8:00 AM"
}.items():
    if k not in st.session_state: st.session_state[k] = v

GOAL = 500
p1 = int(st.session_state.earnings * 0.30)
p2 = int(st.session_state.earnings * 0.20)
pool = p1 + p2
keep = st.session_state.earnings - pool
today_str = date.today().isoformat()

# Reset daily
if st.session_state.today_date != today_str:
    st.session_state.today_date = today_str
    st.session_state.today_tasks = 0
    st.session_state.mission_done = False

def level():
    p = st.session_state.points
    if p >= 500: return "Champion 🏆"
    if p >= 400: return "Gold 🥇"
    if p >= 250: return "Silver 🥈"
    if p >= 100: return "Bronze 🥉"
    return "Beginner 🌱"

def add_points(n):
    st.session_state.points += n
    if st.session_state.name:
        f = next((u for u in st.session_state.board if u["name"] == st.session_state.name), None)
        if f: f["points"] = st.session_state.points; f["done"] = st.session_state.done
        else: st.session_state.board.append({"name": st.session_state.name, "points": st.session_state.points, "done": st.session_state.done})
        st.session_state.board = sorted(st.session_state.board, key=lambda x: x["points"], reverse=True)

# --- BEAUTIFUL CSS (only styling, buttons stay native) ---
st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding: 8px 12px 30px !important; max-width: 480px; background: #0B1220;}
html, body, [data-testid="stAppViewContainer"] {background: #0B1220; color: #E2E8F0;}
.stButton > button {width: 100%; padding: 14px; border-radius: 14px; background: linear-gradient(90deg,#C9A227,#F5D76E); color: #0B1220; font-weight: 800; border: none; font-size: 14px; box-shadow: 0 6px 18px rgba(201,162,39,.35);}
.stButton > button:hover {transform: translateY(-1px);}
.stTextInput input {background: #121C30 !important; color: white !important; border-radius: 12px !important; border: 1px solid rgba(255,255,255,.15) !important; padding: 13px !important;}
.stNumberInput input {background: #121C30 !important; color: white !important;}
.stSelectbox div[data-baseweb="select"] {background: #121C30 !important; border-radius: 12px !important;}
div[data-testid="stAlert"] {border-radius: 16px; border: none;}
</style>
""", unsafe_allow_html=True)

# --- TOP BAR ---
st.markdown(f"""
<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 2px;">
  <div style="font-size:24px;font-weight:900;color:white;">Taiwo <span style="color:#C9A227;">Earn</span></div>
  <div style="background:rgba(255,255,255,.08);padding:7px 12px;border-radius:100px;font-size:11px;color:#CBD5E1;">PREMIUM • MONTHLY</div>
</div>
""", unsafe_allow_html=True)

# --- PRIZE CARD ---
st.markdown(f"""
<div style="background:linear-gradient(135deg,#151F36,#1E2A1A);border:1px solid rgba(201,162,39,.45);padding:20px;border-radius:22px;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.35);">
  <div style="font-size:11px;letter-spacing:1.5px;color:#C9A227;font-weight:800;">MONTHLY PRIZE POOL</div>
  <div style="font-size:32px;font-weight:900;color:white;margin:8px 0;">NGN {pool:,}</div>
  <div style="font-size:13px;color:#94A3B8;">🥇 1st: <b style="color:white;">NGN {p1:,} (30%)</b> &nbsp; 🥈 2nd: <b style="color:white;">NGN {p2:,} (20%)</b></div>
  <div style="font-size:13px;color:#94A3B8;margin-top:8px;">Your Points: <b style="color:white;">{st.session_state.points} / 500</b> • Level: <b style="color:white;">{level()}</b></div>
  <div style="height:8px;background:#0B1220;border-radius:100px;margin-top:12px;overflow:hidden;"><div style="height:100%;width:{min(st.session_state.points/500*100,100)}%;background:#C9A227;"></div></div>
</div>
""", unsafe_allow_html=True)

# --- 🔔 USER-FRIENDLY REMINDERS (like big apps) ---
hour = datetime.now().hour
greet = "Good morning" if hour < 12 else "Good afternoon" if hour < 17 else "Good evening"
reminders = []
if st.session_state.checked_date != today_str:
    reminders.append(f"🔔 {greet} {st.session_state.name.split(' ')[0] if st.session_state.name else 'Helper'} — You have not claimed your Daily Check-In today. Claim +5 Points now!")
if st.session_state.today_tasks == 0:
    reminders.append("📋 Reminder: You have not done any task today. Do 1 task now to keep your streak alive.")
elif st.session_state.today_tasks == 1 and not st.session_state.mission_done:
    reminders.append("🎯 Almost there! Do 1 more task today to unlock +10 Daily Mission bonus.")
if st.session_state.points >= 400 and st.session_state.points < 500:
    reminders.append(f"🔥 You are close! Only {500 - st.session_state.points} points left to become Champion!")
elif st.session_state.points >= 500:
    reminders.append("🏆 You qualified! Taiwo will verify your proofs at month end.")
# Days left
last_day = datetime(datetime.now().year, datetime.now().month + 1, 1) if datetime.now().month < 12 else datetime(datetime.now().year+1, 1, 1)
days_left = (last_day.date() - date.today()).days
reminders.append(f"📅 {days_left} days left this month. Set your reminder to {st.session_state.reminder_time} so you never miss a day.")

for r in reminders[:3]:
    st.warning(r)

# --- NAV ---
c1, c2, c3, c4 = st.columns(4)
if c1.button("🏠 Home"): st.session_state.page = "home"; st.rerun()
if c2.button("📋 Tasks"): st.session_state.page = "tasks"; st.rerun()
if c3.button("🏆 Leaders"): st.session_state.page = "leaders"; st.rerun()
if c4.button("👤 Profile"): st.session_state.page = "profile"; st.rerun()

# --- HOME ---
if st.session_state.page == "home":
    st.markdown(f"### {greet}, {st.session_state.name.split(' ')[0] if st.session_state.name else 'Helper'} 👋")
    st.caption("Do tasks daily. 500 points in 1 month = you win monthly prize.")
    col1, col2, col3 = st.columns(3)
    col1.metric("Points", st.session_state.points)
    col2.metric("Tasks", st.session_state.done)
    col3.metric("Streak 🔥", f"{st.session_state.streak} days")

    st.markdown("**🎯 Daily Mission**")
    st.progress(min(st.session_state.today_tasks/2, 1.0))
    st.caption(f"Today: {st.session_state.today_tasks}/2 tasks • {'✅ Done! +10 added' if st.session_state.mission_done else 'Do 2 tasks for +10 bonus'}")

    st.markdown("**🎁 Daily Check-In • +5 Points**")
    if st.button("Claim +5 Points", key="checkin"):
        if st.session_state.checked_date == today_str: st.warning("Already claimed today. Come back tomorrow.")
        else:
            st.session_state.checked_date = today_str
            st.session_state.streak += 1
            bonus = 10 if st.session_state.streak == 3 else 25 if st.session_state.streak == 7 else 0
            add_points(5); 
            if bonus: add_points(bonus); st.success(f"+5 + {bonus} Streak Bonus! Streak: {st.session_state.streak} days")
            else: st.success(f"+5 Points! Streak: {st.session_state.streak} days")
            st.rerun()

    st.markdown("**🎡 Daily Spin • +5 Points**")
    if st.button("Spin Now +5", key="spin"):
        if st.session_state.spun_date == today_str: st.warning("Already spun today.")
        else:
            st.session_state.spun_date = today_str; add_points(5); st.success("+5 Points from Spin!"); st.rerun()

    st.markdown("**🎁 Mystery Box**")
    if st.session_state.done >= 5:
        if st.button("Open Mystery Box (+10 to +30)", key="mystery"):
            win = random.choice([10,10,20,20,30]); add_points(win); st.success(f"Mystery Box! +{win} Points!"); st.rerun()
    else:
        st.caption(f"Locked — Do {5 - st.session_state.done} more tasks to unlock.")

    st.markdown("**🔔 My Reminder**")
    st.session_state.reminder_time = st.selectbox("Remind me every day at:", ["7:00 AM", "8:00 AM", "9:00 AM", "12:00 PM", "6:00 PM", "8:00 PM"], index=["7:00 AM","8:00 AM","9:00 AM","12:00 PM","6:00 PM","8:00 PM"].index(st.session_state.reminder_time))
    st.caption(f"✅ Reminder set for {st.session_state.reminder_time}. We will remind you in the app every day at that time. Also set a phone alarm for {st.session_state.reminder_time} — that is how big apps do it.")

# --- TASKS ---
if st.session_state.page == "tasks":
    st.subheader("Tasks • 1 Task = 10 Points")
    tasks = [
        ("💳 PalmPay Referral", "Install PalmPay with Taiwo's link", "PASTE_YOUR_PALMPAY_LINK"),
        ("💙 OPay Referral", "Install OPay with Taiwo's link", "PASTE_YOUR_OPAY_LINK"),
        ("📱 OGAds App Install", "Install via OGAds link", "PASTE_YOUR_OGADS_LINK"),
        ("🎯 MyLead Task", "Complete MyLead offer", "PASTE_YOUR_MYLEAD_LINK"),
        ("🔒 AdWork Media", "Complete AdWork offer", "PASTE_YOUR_ADWORK_LINK"),
        ("🧩 AdGate / Lootably", "Complete survey / offer", "PASTE_YOUR_ADGATE_LOOTABLY_LINK"),
        ("🔗 Monetag SmartLink", "Open SmartLink", "PASTE_YOUR_MONETAG_LINK"),
        ("🎁 Torox Offerwall", "Complete Torox offer", "PASTE_YOUR_TOROX_LINK"),
    ]
    for i, (title, desc, link) in enumerate(tasks, start=1):
        with st.container(border=True):
            st.markdown(f"**{title}** &nbsp; <span style='color:#C9A227;font-size:11px;'>• 10 PTS</span>", unsafe_allow_html=True)
            st.caption(desc)
            st.link_button(f"Open {title} →", link if "PASTE" not in link else "https://google.com")
            proof = st.text_input(f"Proof for {title}", key=f"proof_{i}", placeholder="Enter username / proof code")
            if st.button(f"Submit +10 Points", key=f"submit_{i}"):
                if i in st.session_state.tasks_done: st.warning("Already submitted")
                elif not proof: st.warning("Enter proof first")
                else:
                    st.session_state.tasks_done.append(i); st.session_state.done += 1; st.session_state.today_tasks += 1
                    add_points(10); st.success(f"+10 Points! Total: {st.session_state.points} / 500")
                    if st.session_state.today_tasks >= 2 and not st.session_state.mission_done:
                        st.session_state.mission_done = True; add_points(10); st.success("🎯 Daily Mission Done! +10 Bonus")
                    st.rerun()

# --- LEADERS ---
if st.session_state.page == "leaders":
    st.subheader("🏆 Leaderboard — This Month")
    st.caption(f"Only 1st & 2nd win. 1st: NGN {p1:,} • 2nd: NGN {p2:,}")
    if not st.session_state.board: st.write("No helpers yet. Be first!")
    else:
        for idx, u in enumerate(st.session_state.board[:10], start=1):
            vip = " ⭐ VIP" if u["points"] >= 300 else ""
            me = " (You)" if u["name"] == st.session_state.name else ""
            st.markdown(f"**{idx}.** {u['name']}{me}{vip} — **{u['points']} pts** • {u['done']} tasks")
    if st.button("Copy Invite Link (+10 pts)", key="invite"):
        st.info("Share your app link. Friend does 1 task = you get +10. Tell Taiwo to add it.")

# --- PROFILE + ADMIN ---
if st.session_state.page == "profile":
    st.subheader("Your Profile")
    st.markdown(f"**Name:** {st.session_state.name}  \n**Phone:** {st.session_state.phone}  \n**Points:** {st.session_state.points} / 500  \n**Level:** {level()}  \n**Streak:** {st.session_state.streak} days  \n**Reminder:** Every day at {st.session_state.reminder_time}  \n**Status:** {'🏆 CHAMPION! Awaiting Verification' if st.session_state.points >= 500 else f'Keep going, {500 - st.session_state.points} points to win'}")
    st.session_state.name = st.text_input("Edit Name", value=st.session_state.name)
    st.session_state.phone = st.text_input("Edit WhatsApp", value=st.session_state.phone)
    if st.button("Tap 5 times to unlock Founder Dashboard", key="tap"):
        st.session_state.taps += 1
        if st.session_state.taps >= 5:
            st.session_state.taps = 0; st.session_state.show_admin = True; st.success("Founder Dashboard Unlocked!")
    if st.session_state.get("show_admin"):
        st.divider()
        st.subheader("🔐 FOUNDER DASHBOARD — Only Taiwo")
        earn = st.number_input("Earnings This Month (NGN)", min_value=0, value=st.session_state.earnings, step=1000)
        if st.button("Save Earnings → Update Prize", key="save_earn"):
            st.session_state.earnings = int(earn); st.success(f"Saved! 1st: NGN {int(earn*0.30):,} • 2nd: NGN {int(earn*0.20):,} • You keep: NGN {int(earn*0.50):,}"); st.rerun()
        st.write(f"Helpers: {len(st.session_state.board)} • Tasks: {st.session_state.done} • Winners (500+): {len([x for x in st.session_state.board if x['points'] >= 500])}")
        if st.button("RESET MONTH — New Month", key="reset_month"):
            st.session_state.points = 0; st.session_state.done = 0; st.session_state.board = []; st.session_state.tasks_done = []
            st.success("Month reset!"); st.rerun()
