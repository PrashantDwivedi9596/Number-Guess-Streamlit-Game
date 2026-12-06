
import streamlit as st
from game.logic import NumberDetective


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Number Detective",
    page_icon="🕵️",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. SESSION STATE
# ==========================================

if "game" not in st.session_state:
    st.session_state.game = NumberDetective("Easy")

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"


game = st.session_state.game


# ==========================================
# 3. DIFFICULTY CALLBACK
# ==========================================

def change_difficulty():

    game = st.session_state.game

    game.reset(st.session_state.difficulty)

    st.session_state.last_result = None

    for key in ["guess_1", "guess_2", "guess_3"]:
        if key in st.session_state:
            del st.session_state[key]


# ==========================================
# 4. CUSTOM ARCADE CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            #312e81 0%,
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #0f172a,
            #17152e,
            #111827
        );

    color: #f8fafc;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 800 !important;
}

.arcade-header {
    text-align: center;
    padding: 25px 10px;
}

.arcade-title {
    font-size: clamp(30px, 6vw, 48px);
    font-weight: 900;
    letter-spacing: 2px;
    color: #facc15;
    text-shadow: 0 0 15px #eab308;
}

.arcade-subtitle {
    color: #cbd5e1;
    font-size: 16px;
}

.mascot {
    font-size: 65px;
    animation: float 2s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-9px); }
}

.game-card {
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid #475569;
    border-radius: 20px;
    padding: 24px;
    text-align: center;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.mystery-number {
    font-size: 54px;
    font-weight: 900;
    color: #facc15;
    text-shadow: 0 0 15px rgba(250,204,21,0.4);
    margin: 8px 0;
}

.section-label {
    color: #a5b4fc;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.feedback-card {
    background: rgba(30, 41, 59, 0.95);
    border: 1px solid #6366f1;
    border-radius: 16px;
    padding: 20px;
    margin: 15px 0;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #f59e0b, #facc15);
    color: #111827;
    border: none;
    border-radius: 12px;
    font-weight: 800;
    min-height: 45px;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #fde047;
    color: #111827;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px rgba(250,204,21,0.3);
}

.stTextInput input,
.stNumberInput input {
    background: #1e293b;
    color: white;
}

div[data-testid="stMetric"] {
    background: rgba(30,41,59,0.8);
    padding: 14px;
    border-radius: 14px;
    border: 1px solid #475569;
}

hr {
    border-color: #475569;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. HEADER
# ==========================================

st.markdown(
    f"""
    <div class="mascot">🕵️</div>

    <div class="arcade-title">
        NUMBER DETECTIVE
    </div>

    <p class="arcade-subtitle">
        A mystery is waiting to be solved!
        Are you clever enough to crack the code?
    </p>

    <p class="section-label">
        THE SECRET NUMBER IS BETWEEN
    </p>

    <div class="mystery-number">
        1 - {game.max_number}
    </div>

    <p style="color:#cbd5e1">
        You get three guesses in every round!
    </p>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 6. DIFFICULTY SELECTOR
# ==========================================

st.markdown(
    '<p class="section-label">Choose your challenge</p>',
    unsafe_allow_html=True
)

st.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"],
    key="difficulty",
    on_change=change_difficulty,
    label_visibility="collapsed"
)


# ==========================================
# 7. MYSTERY NUMBER CARD
# ==========================================

st.markdown(
    f"""
    <div class="mystery-card">
      <p class="section-label">
          THE SECRET NUMBER IS BETWEEN
      </p>

      <div class="mystery-number">
            1 - {game.max_number}
      </div>

      <p style="color:#cbd5e1">
          You get three guesses in every round!
      </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 8. GAME STATISTICS
# ==========================================

st.write("")

col1, col2 = st.columns(2)

col1.metric("🎮 Rounds Played", game.rounds)

col2.metric("🎯 Difficulty", game.difficulty)


# ==========================================
# 9. INPUT SECTION
# ==========================================

if not game.game_over:

    st.write("")

    st.markdown(
        '<p class="section-label">Enter your three guesses</p>',
        unsafe_allow_html=True
    )

    with st.form("guess_form", clear_on_submit=True):

        col1, col2, col3 = st.columns(3)

        with col1:
            guess_1 = st.number_input(
                "Guess 1",
                min_value=1,
                max_value=game.max_number,
                step=1,
                key="guess_1"
            )

        with col2:
            guess_2 = st.number_input(
                "Guess 2",
                min_value=1,
                max_value=game.max_number,
                step=1,
                key="guess_2"
            )

        with col3:
            guess_3 = st.number_input(
                "Guess 3",
                min_value=1,
                max_value=game.max_number,
                step=1,
                key="guess_3"
            )

        submitted = st.form_submit_button(
            "🚀 SUBMIT GUESSES",
            use_container_width=True
        )

    if submitted:

        guesses = [guess_1, guess_2, guess_3]

        try:

            result = game.submit_guesses(guesses)

            st.session_state.last_result = result

            if result["won"]:
                st.balloons()

            st.rerun()

        except ValueError as error:
            st.error(str(error))


# ==========================================
# 10. DETECTIVE REPORT
# ==========================================

result = st.session_state.last_result

if result:

    st.divider()

    st.markdown(
        '<p class="section-label">Your detective report</p>',
        unsafe_allow_html=True
    )

    if result["won"]:

        st.balloons()

        st.markdown("""
        <div class="game-card">

          <div style="font-size:65px">🏆</div>

          <h1 style="color:#4ade80 !important">
              CASE SOLVED!
          </h1>

          <p style="color:#cbd5e1">
              Amazing detective work!
              You found the mystery number!
          </p>

        </div>
        """, unsafe_allow_html=True)

        st.success(
            f"You solved it in {game.rounds} rounds!"
        )

        st.write(
            f"Secret number: **{game.secret_number}**"
        )

    else:

        temperature = result["temperature"]

        icons = {
            "burning": "🔥",
            "hot": "🌡️",
            "warm": "☀️",
            "cold": "❄️"
        }

        colors = {
            "burning": "#fb7185",
            "hot": "#f97316",
            "warm": "#facc15",
            "cold": "#60a5fa"
        }

        level = temperature["level"]

        st.markdown(
            f"""
            <div class="feedback-card">

              <div style="font-size:45px">
                    {icons[level]}
              </div>

              <h2 style="color:{colors[level]} !important">
                  {temperature["label"]}
              </h2>

              <p style="color:#cbd5e1">
                Your closest guess was
                <b>{result["closest_guess"]}</b>
              </p>


            </div>
            """,
            unsafe_allow_html=True
        )

        if result["direction"] == "too_low":
            st.info("⬆️ Your closest guess is TOO LOW!")

        else:
            st.info("⬇️ Your closest guess is TOO HIGH!")


# ==========================================
# 11. INVESTIGATION HISTORY
# ==========================================

if game.history:

    st.divider()

    st.subheader("📜 Investigation History")

    for record in reversed(game.history):

        status = "🏆 Solved" if record["won"] else "❌ Missed"

        with st.expander(
            f"Round {record['round']} — {status}"
        ):

            st.write("**Your guesses:**", record["guesses"])

            st.write(
                "**Closest guess:**",
                record["closest_guess"]
            )

            st.write(
                "**Feedback:**",
                record["temperature"]["label"]
            )


# ==========================================
# 12. RESTART GAME
# ==========================================

if game.game_over:

    if st.button(
        "🔄 PLAY AGAIN",
        use_container_width=True
    ):

        game.reset()

        st.session_state.last_result = None

        st.rerun()


# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <p style="
        text-align:center;
        color:#94a3b8;
        font-size:13px;
    ">
        🕵️ NUMBER DETECTIVE
        <br>
        THINK SMART. GUESS SMART. WIN BIG!
    </p>
    """,
    unsafe_allow_html=True
)
