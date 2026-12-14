import streamlit as st

st.set_page_config(page_title="Taiwo Earn - V30", page_icon="💰", layout="centered")

# --- SETUP ---
if "page" not in st.session_state: st.session_state.page = "login"
if "name" not in st.session_state: st.session_state.name = ""
if "phone" not in st.session_state: st.session_state.phone = ""
if "points" not in st.session_state: st.session_state.points = 0
if "done" not in st.session_state: st.session_state.done = 0
if "streak" not in st.session_state: st.session_state.streak = 0
if "tasks_done" not in st.session_state: st.session_state.tasks_done = []
if "board" not in st.session_state: st.session_state.board = []
if "earnings" not in st.session_state: st.session_state.earnings = 0
if "taps" not in st.session_state: st.session_state.taps = 0
if "checked_today" not in st.session_state: st.session_state.checked_today = False
if "spun_today" not in st.session_state: st.session_state.spun_today = False

GOAL = 500
p1 = int(st.session_state.earnings * 0.30)
p2 = int(st.session_state.earnings * 0.20)
pool = p1 + p2
keep = st.session_state.earnings - pool

def add_points(n):
    st.session_state.points += n
    if st.session_state.name:
        found = False
        for u in st.session_state.board:
            if u["name"] == st.session_state.name:
                u["points"] = st.session_state.points
                u["done"] = st.session_state.done
                found = True
        if not found:
            st.session_state.board.append({"name": st.session_state.name, "points": st.session_state.points, "done": st.session_state.done})
        st.session_state.board = sorted(st.session_state.board, key=lambda x: x["points"], reverse=True)

def level():
    p = st.session_state.points
    if p >= 500: return "Champion 🏆"
    if p >= 400: return "Gold 🥇"
    if p >= 250: return "Silver 🥈"
    if p >= 100: return "Bronze 🥉"
    return "Beginner 🌱"

# --- STYLE ---
st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding: 10px !important; max-width: 480px;}
.stButton > button {width: 100%; padding: 14px; border-radius: 12px; background: #C9A227; color: #0B1220; font-weight: 800; border: none;}
.stButton > button:active {transform: scale(0.98);}
</style>
""", unsafe_allow_html=True)

st.markdown("### Taiwo **Earn**")
st.caption("Monthly • 500 Points = Win • 1st 30% • 2nd 20%")

# --- PRIZE BOX ---
st.info(f"🏆 MONTHLY PRIZE POOL: NGN {pool:,}\n\n🥇 1st: NGN {p1:,} (30%)  |  🥈 2nd: NGN {p2:,} (20%)  |  You keep: NGN {keep:,}\n\nYour Points: {st.session_state.points} / 500 • Level: {level()}")

# --- NAV ---
c1, c2, c3, c4 = st.columns(4)
if c1.button("Home"): st.session_state.page = "home"
if c2.button("Tasks"): st.session_state.page = "tasks"
if c3.button("Leaders"): st.session_state.page = "leaders"
if c4.button("Profile"): st.session_state.page = "profile"

# --- LOGIN ---
if st.session_state.page == "login":
    st.subheader("Welcome back")
    st.write("1 Task = 10 Points • Check-In = 5 • Spin = 5 • Invite = 10")
    st.session_state.name = st.text_input("Full Name", value=st.session_state.name, placeholder="David")
    st.session_state.phone = st.text_input("WhatsApp Number", value=st.session_state.phone, placeholder="07036325587")
    if st.button("Continue →", key="login_btn"):
        if not st.session_state.name or not st.session_state.phone:
            st.warning("Enter name + WhatsApp first")
        else:
            st.session_state.page = "home"
            st.rerun()

# --- HOME ---
if st.session_state.page == "home":
    st.subheader(f"Good day, {st.session_state.name.split(' ')[0] if st.session_state.name else 'Helper'}")
    st.progress(min(st.session_state.points/GOAL, 1.0))
    st.write(f"Points: **{st.session_state.points} / 500** • Tasks: {st.session_state.done} • Streak: {st.session_state.streak} days")
    st.write("**Daily Mission:** Do 2 tasks today for +10 bonus")
    if st.button("🎁 Daily Check-In +5 Points", key="checkin"):
        if st.session_state.checked_today:
            st.warning("Already claimed today")
        else:
            st.session_state.checked_today = True
            st.session_state.streak += 1
            add_points(5)
            st.success(f"+5 Points! Streak: {st.session_state.streak} days")
    if st.button("🎡 Daily Spin +5 Points", key="spin"):
        if st.session_state.spun_today:
            st.warning("Already spun today")
        else:
            st.session_state.spun_today = True
            add_points(5)
            st.success("+5 Points from Spin!")
    if st.session_state.done >= 5:
        if st.button("🎁 Open Mystery Box (+10 to +30)", key="mystery"):
            import random
            win = random.choice([10,10,20,20,30])
            add_points(win)
            st.success(f"Mystery Box! You won +{win} Points!")
    else:
        st.caption("Mystery Box unlocks after 5 tasks")

# --- TASKS ---
if st.session_state.page == "tasks":
    st.subheader("Tasks • 1 Task = 10 Points")
    tasks = [
        ("PalmPay Referral", "Install PalmPay with Taiwo's link", "PASTE_YOUR_PALMPAY_LINK"),
        ("OPay Referral", "Install OPay with Taiwo's link", "PASTE_YOUR_OPAY_LINK"),
        ("OGAds App Install", "Install via OGAds link", "PASTE_YOUR_OGADS_LINK"),
        ("MyLead Task", "Complete MyLead offer", "PASTE_YOUR_MYLEAD_LINK"),
        ("AdWork Media", "Complete AdWork offer", "PASTE_YOUR_ADWORK_LINK"),
        ("AdGate / Lootably", "Complete survey / offer", "PASTE_YOUR_ADGATE_LOOTABLY_LINK"),
        ("Monetag SmartLink", "Open SmartLink", "PASTE_YOUR_MONETAG_LINK"),
        ("Torox Offerwall", "Complete Torox offer", "PASTE_YOUR_TOROX_LINK"),
    ]
    for i, (title, desc, link) in enumerate(tasks, start=1):
        with st.container(border=True):
            st.write(f"**{title}** • 10 PTS")
            st.caption(desc)
            st.link_button(f"Open {title} →", link if "PASTE" not in link else "https://google.com")
            proof = st.text_input(f"Proof for {title}", key=f"proof_{i}")
            if st.button(f"Submit +10 Points", key=f"submit_{i}"):
                if i in st.session_state.tasks_done:
                    st.warning("Already submitted")
                elif not proof:
                    st.warning("Enter proof first")
                else:
                    st.session_state.tasks_done.append(i)
                    st.session_state.done += 1
                    add_points(10)
                    st.success(f"+10 Points! Total: {st.session_state.points} / 500")

# --- LEADERS ---
if st.session_state.page == "leaders":
    st.subheader("🏆 Leaderboard — This Month")
    st.write(f"Only 1st & 2nd win. 1st: NGN {p1:,} • 2nd: NGN {p2:,}")
    if not st.session_state.board:
        st.write("No helpers yet. Be first!")
    else:
        for idx, u in enumerate(st.session_state.board[:10], start=1):
            vip = " ⭐ VIP" if u["points"] >= 300 else ""
            me = " (You)" if u["name"] == st.session_state.name else ""
            st.write(f"**{idx}.** {u['name']}{me}{vip} — **{u['points']} pts** • {u['done']} tasks")
    if st.button("Copy Invite Link (+10 pts)", key="invite"):
        st.info("Invite link copied! Share your app link. Friend does 1 task = you get +10. Tell Taiwo.")

# --- PROFILE + ADMIN ---
if st.session_state.page == "profile":
    st.subheader("Your Profile")
    st.write(f"Name: **{st.session_state.name}**\n\nPhone: **{st.session_state.phone}**\n\nPoints: **{st.session_state.points} / 500**\n\nLevel: **{level()}**\n\nStatus: **{'CHAMPION! Awaiting Verification' if st.session_state.points >= 500 else f'Keep going, {500 - st.session_state.points} points to win'}**")
    if st.button("Tap 5 times to unlock Founder Dashboard (tap here 5x)", key="founder_tap"):
        st.session_state.taps += 1
        if st.session_state.taps >= 5:
            st.session_state.taps = 0
            st.session_state.show_admin = True
            st.success("Founder Dashboard Unlocked!")
    if st.session_state.get("show_admin"):
        st.divider()
        st.subheader("🔐 FOUNDER DASHBOARD — Only Taiwo")
        st.write("Enter what you earned THIS MONTH. 1st 30% • 2nd 20% • You keep 50%.")
        earn = st.number_input("Earnings This Month (NGN)", min_value=0, value=st.session_state.earnings, step=1000)
        if st.button("Save Earnings → Update Prize", key="save_earn"):
            st.session_state.earnings = int(earn)
            st.success(f"Saved! 1st: NGN {int(earn*0.30):,} • 2nd: NGN {int(earn*0.20):,} • You keep: NGN {int(earn*0.50):,}")
            st.rerun()
        st.write(f"Helpers: {len(st.session_state.board)} • Total Tasks: {st.session_state.done} • Winners (500+): {len([x for x in st.session_state.board if x['points'] >= 500])}")
        st.write(f"Top Helper: {st.session_state.board[0]['name'] if st.session_state.board else '-'}")
        if st.button("RESET MONTH — New Month", key="reset_month"):
            st.session_state.points = 0
            st.session_state.done = 0
            st.session_state.board = []
            st.session_state.tasks_done = []
            st.session_state.checked_today = False
            st.session_state.spun_today = False
            st.success("Month reset! New month started.")
            st.rerun()
