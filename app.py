import streamlit as st
import random

# =========================================================
# ตั้งค่าหน้าเว็บ
# =========================================================

st.set_page_config(
    page_title="สวนสนุกคณิตศาสตร์",
    page_icon="🧮",
    layout="centered"
)

# =========================================================
# CSS ตกแต่ง
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Kanit:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Kanit', sans-serif;
}

/* พื้นหลัง */
.stApp {
    background:
        radial-gradient(circle at 10% 10%, #fff5a8 0%, transparent 25%),
        radial-gradient(circle at 90% 10%, #ffd4e5 0%, transparent 25%),
        radial-gradient(circle at 20% 90%, #c9f7ff 0%, transparent 25%),
        linear-gradient(135deg, #fffdf5, #f8f1ff);
}

/* ซ่อนเมนู */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* หัวเว็บ */
.game-header {
    text-align: center;
    padding: 10px 0 5px 0;
}

.game-icon {
    font-size: 70px;
    line-height: 1;
    margin-bottom: 5px;
}

.game-title {
    font-size: 45px;
    font-weight: 700;
    background: linear-gradient(
        90deg,
        #2674ff,
        #8b45d9,
        #ef3f8f,
        #ff7a22
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}

.game-subtitle {
    color: #b23868;
    font-size: 21px;
    font-weight: 600;
    margin-top: 5px;
}

/* กล่องชื่อ */
.name-box {
    background: white;
    border-radius: 25px;
    padding: 20px;
    box-shadow: 0 8px 25px rgba(100,70,150,0.12);
    margin-top: 15px;
}

/* กล่องสถานะ */
.status-row {
    display: flex;
    gap: 12px;
    margin: 15px 0;
}

.status-card {
    flex: 1;
    background: white;
    border-radius: 20px;
    padding: 12px;
    text-align: center;
    box-shadow: 0 6px 18px rgba(80,60,130,0.12);
}

.status-number {
    font-size: 24px;
    font-weight: 700;
    color: #7047c7;
}

.status-label {
    font-size: 14px;
    color: #777;
}

/* ระดับ */
.level-easy {
    background: linear-gradient(135deg, #ff69b4, #ff4e8d);
}

.level-medium {
    background: linear-gradient(135deg, #ffc400, #ff9d00);
}

.level-hard {
    background: linear-gradient(135deg, #25b5e8, #1685e8);
}

.level-extreme {
    background: linear-gradient(135deg, #8455e8, #5b32b9);
}

.level-box {
    color: white;
    border-radius: 18px;
    padding: 10px;
    text-align: center;
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 15px;
}

/* กล่องโจทย์ */
.question-card {
    background: white;
    border-radius: 35px;
    padding: 28px 15px 35px 15px;
    text-align: center;
    box-shadow: 0 12px 35px rgba(90,70,140,0.18);
    border: 5px solid #f1e8ff;
}

.question-icon {
    font-size: 70px;
    margin-bottom: 5px;
}

.question-text {
    font-size: 55px;
    font-weight: 700;
    color: #50319a;
    letter-spacing: 2px;
}

.question-hint {
    font-size: 18px;
    color: #888;
    margin-top: 5px;
}

/* กล่องตอบ */
.answer-title {
    text-align: center;
    font-size: 23px;
    font-weight: 600;
    color: #633ab0;
    margin-top: 20px;
}

/* input */
div[data-testid="stTextInput"] input {
    text-align: center !important;
    font-size: 35px !important;
    font-weight: 700 !important;
    border-radius: 22px !important;
    border: 4px solid #d9c7ff !important;
    height: 70px !important;
    background: white !important;
}

/* ปุ่ม */
.stButton > button {
    width: 100%;
    border: none !important;
    border-radius: 22px !important;
    padding: 15px !important;
    font-size: 22px !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #ff5ca8, #ff397e) !important;
    color: white !important;
    box-shadow: 0 7px 0 #d52c68 !important;
    transition: 0.15s;
}

.stButton > button:hover {
    transform: translateY(-2px);
}

.stButton > button:active {
    transform: translateY(4px);
    box-shadow: 0 3px 0 #d52c68 !important;
}

/* ปุ่มเริ่ม */
.start-button {
    margin-top: 10px;
}

/* ถูก */
.correct-box {
    background: linear-gradient(135deg, #d9ffd9, #b8f5c0);
    border: 4px solid #65ce77;
    border-radius: 25px;
    padding: 20px;
    text-align: center;
    font-size: 26px;
    font-weight: 700;
    color: #23843b;
    margin: 15px 0;
}

/* ผิด */
.wrong-box {
    background: linear-gradient(135deg, #ffe0e0, #ffcaca);
    border: 4px solid #ff7777;
    border-radius: 25px;
    padding: 20px;
    text-align: center;
    font-size: 24px;
    font-weight: 700;
    color: #c83b3b;
    margin: 15px 0;
}

/* คะแนนจบเกม */
.result-card {
    background: white;
    border-radius: 35px;
    padding: 30px;
    text-align: center;
    box-shadow: 0 12px 35px rgba(90,70,140,0.18);
}

.result-star {
    font-size: 85px;
}

.result-score {
    font-size: 60px;
    font-weight: 700;
    color: #7047c7;
}

.small-note {
    text-align: center;
    color: #888;
    font-size: 14px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# ตัวแปรเริ่มต้น
# =========================================================

if "started" not in st.session_state:
    st.session_state.started = False

if "score" not in st.session_state:
    st.session_state.score = 0

if "question_number" not in st.session_state:
    st.session_state.question_number = 0

if "correct_answer" not in st.session_state:
    st.session_state.correct_answer = 0

if "n1" not in st.session_state:
    st.session_state.n1 = 0

if "n2" not in st.session_state:
    st.session_state.n2 = 0

if "level" not in st.session_state:
    st.session_state.level = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "player_name" not in st.session_state:
    st.session_state.player_name = ""

if "answer_input" not in st.session_state:
    st.session_state.answer_input = ""

if "game_finished" not in st.session_state:
    st.session_state.game_finished = False


# =========================================================
# สร้างโจทย์
# =========================================================

def next_question():

    q = st.session_state.question_number + 1

    if q <= 3:

        n1 = random.randint(1, 9)
        n2 = random.randint(1, 9)
        level = "🌸 ระดับง่าย"
        level_class = "level-easy"

    elif q <= 6:

        n1 = random.randint(10, 99)
        n2 = random.randint(10, 99)
        level = "⭐ ระดับปานกลาง"
        level_class = "level-medium"

    elif q <= 9:

        n1 = random.randint(100, 999)
        n2 = random.randint(100, 999)
        level = "💎 ระดับยาก"
        level_class = "level-hard"

    else:

        n1 = random.randint(1000, 9999)
        n2 = random.randint(1000, 9999)
        level = "🚀 ระดับยากสุดๆ"
        level_class = "level-extreme"

    st.session_state.question_number = q
    st.session_state.n1 = n1
    st.session_state.n2 = n2
    st.session_state.level = level
    st.session_state.level_class = level_class
    st.session_state.correct_answer = n1 + n2
    st.session_state.result = None
    st.session_state.answer_input = ""


# =========================================================
# เริ่มเกม
# =========================================================

def start_game():

    name = st.session_state.player_name.strip()

    if name == "":
        st.warning("🌷 กรุณาใส่ชื่อก่อนเริ่มเกม")
        return

    st.session_state.started = True
    st.session_state.score = 0
    st.session_state.question_number = 0
    st.session_state.game_finished = False

    next_question()


# =========================================================
# ตรวจคำตอบ
# =========================================================

def check_answer():

    user_answer = st.session_state.answer_input.strip()

    if user_answer == "":
        st.warning("✏️ กรุณาพิมพ์คำตอบก่อนนะ")
        return

    try:
        user_answer = int(user_answer)
    except:
        st.error("กรุณากรอกเป็นตัวเลขเท่านั้น")
        return

    correct = st.session_state.correct_answer

    if user_answer == correct:

        st.session_state.score += 1

        st.session_state.result = (
            "correct",
            "🎉 เก่งมาก! ตอบถูกแล้ว!"
        )

    else:

        st.session_state.result = (
            "wrong",
            f"ยังไม่ถูกนะ 😊 คำตอบคือ {correct}"
        )


# =========================================================
# จบเกม
# =========================================================

def finish_game():

    name = st.session_state.player_name
    score = st.session_state.score

    try:
        with open("scores.txt", "a", encoding="utf-8") as file:
            file.write(f"{name} : {score}/10\n")
    except:
        pass

    st.session_state.game_finished = True
    st.session_state.started = False


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="game-header">

<div class="game-icon">🎡</div>

<div class="game-title">
สวนสนุกคณิตศาสตร์
</div>

<div class="game-subtitle">
ฝึกนับเพิ่มทีละเท่าไหร่ดีนะ? 🧮✨
</div>

</div>
""", unsafe_allow_html=True)


# =========================================================
# หน้าเริ่มเกม
# =========================================================

if not st.session_state.started and not st.session_state.game_finished:

    st.markdown("""
    <div class="name-box">

    <div style="
        text-align:center;
        font-size:25px;
        color:#673ab7;
        font-weight:700;
        margin-bottom:10px;
    ">
    🌼 ยินดีต้อนรับนักคณิตศาสตร์ตัวน้อย 🌼
    </div>

    <div style="
        text-align:center;
        font-size:18px;
        color:#888;
    ">
    ใส่ชื่อของหนูแล้วไปสนุกกับโจทย์กันเลย!
    </div>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.text_input(
        "ชื่อผู้เล่น",
        placeholder="✏️ พิมพ์ชื่อของหนูที่นี่",
        key="player_name"
    )

    st.write("")

    if st.button("🎮 เริ่มเล่นเลย!", use_container_width=True):

        start_game()

        if st.session_state.started:
            st.rerun()

    st.markdown("""
    <div style="
        text-align:center;
        font-size:55px;
        margin-top:25px;
    ">
    🌸 🦋 ⭐ 🧸 🎈 🧮
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="small-note">
    เกมฝึกบวกเลขสำหรับเด็กประถม 🌈
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# หน้าเกม
# =========================================================

elif st.session_state.started:

    q = st.session_state.question_number

    # ----------------------------
    # สถานะด้านบน
    # ----------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(f"""
        <div class="status-card">

        <div class="status-number">
        📝 {q} / 10
        </div>

        <div class="status-label">
        ข้อที่กำลังทำ
        </div>

        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="status-card">

        <div class="status-number">
        ⭐ {st.session_state.score}
        </div>

        <div class="status-label">
        คะแนน
        </div>

        </div>
        """, unsafe_allow_html=True)

    # ----------------------------
    # ระดับ
    # ----------------------------

    st.markdown(
        f"""
        <div class="{st.session_state.level_class} level-box">
        {st.session_state.level}
        </div>
        """,
        unsafe_allow_html=True
    )

    # ----------------------------
    # โจทย์
    # ----------------------------

    st.markdown(
        f"""
        <div class="question-card">

        <div class="question-icon">
        🧮
        </div>

        <div class="question-text">
        {st.session_state.n1}
        +
        {st.session_state.n2}
        = ?
        </div>

        <div class="question-hint">
        ลองคิดแล้วพิมพ์คำตอบด้วยตัวเองนะ ✏️
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    # ----------------------------
    # ถ้ายังไม่ตอบ
    # ----------------------------

    if st.session_state.result is None:

        st.markdown(
            '<div class="answer-title">✏️ คำตอบของหนูคือ...</div>',
            unsafe_allow_html=True
        )

        st.text_input(
            "คำตอบ",
            key="answer_input",
            label_visibility="collapsed",
            placeholder="พิมพ์ตัวเลขที่นี่"
        )

        if st.button(
            "💗 ตรวจคำตอบ",
            use_container_width=True
        ):

            check_answer()
            st.rerun()

    # ----------------------------
    # แสดงผล
    # ----------------------------

    else:

        result_type, result_text = st.session_state.result

        if result_type == "correct":

            st.markdown(
                f"""
                <div class="correct-box">
                {result_text}<br>
                ⭐ ได้ 1 คะแนน ⭐
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"""
                <div class="wrong-box">
                {result_text}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        if q < 10:

            if st.button(
                "🌈 ไปข้อต่อไป!",
                use_container_width=True
            ):

                next_question()
                st.rerun()

        else:

            if st.button(
                "🏆 ดูคะแนนของฉัน",
                use_container_width=True
            ):

                finish_game()
                st.rerun()


# =========================================================
# หน้าคะแนน
# =========================================================

elif st.session_state.game_finished:

    score = st.session_state.score
    name = st.session_state.player_name

    if score == 10:
        emoji = "🏆"
        message = "สุดยอดมาก!"
    elif score >= 7:
        emoji = "🌟"
        message = "เก่งมาก!"
    elif score >= 5:
        emoji = "😊"
        message = "ทำได้ดีมาก!"
    else:
        emoji = "💪"
        message = "พยายามอีกนิดนะ!"

    st.markdown(
        f"""
        <div class="result-card">

        <div class="result-star">
        {emoji}
        </div>

        <div style="
            font-size:28px;
            color:#673ab7;
            font-weight:700;
        ">
        เยี่ยมเลย {name}! 🎉
        </div>

        <div style="
            font-size:22px;
            color:#777;
            margin-top:10px;
        ">
        {message}
        </div>

        <div class="result-score">
        {score} / 10
        </div>

        <div style="
            font-size:20px;
            color:#888;
        ">
        คะแนนของหนู
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("""
    <div style="
        text-align:center;
        font-size:50px;
        margin:20px 0;
    ">
    🌸 ⭐ 🦋 🎈 🧸 🌈
    </div>
    """, unsafe_allow_html=True)

    if st.button(
        "🎮 เล่นอีกครั้ง",
        use_container_width=True
    ):

        st.session_state.started = False
        st.session_state.game_finished = False
        st.session_state.score = 0
        st.session_state.question_number = 0
        st.session_state.result = None
        st.session_state.answer_input = ""

        st.rerun()

    st.markdown("""
    <div class="small-note">
    💡 ฝึกบวกทุกวัน คณิตศาสตร์ก็สนุกได้!
    </div>
    """, unsafe_allow_html=True)