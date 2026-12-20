import streamlit as st
import time

st.set_page_config(
    page_title="Mission: Make Nez Forgive Me 💗",
    page_icon="🐱",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(145deg, #fff0f7 0%, #f4eaff 55%, #ffe8f1 100%);
    color: #573d61;
}
.block-container { max-width: 760px; padding-top: 2rem; }
.hero {
    text-align:center; padding: 2rem 1rem; border-radius: 28px;
    background: rgba(255,255,255,.78); border: 2px solid #f5c8df;
    box-shadow: 0 12px 35px rgba(176,110,160,.13);
}
.hero h1 { color:#a94e83; font-size:2.35rem; }
.hero p { color:#785b80; font-size:1.08rem; }
.scene {
    text-align:center; padding:1.5rem 1rem; margin:1rem 0;
    border-radius:24px; background:rgba(255,255,255,.8);
    border:1px solid #efc9e4;
}
.bigemoji { font-size:5rem; line-height:1.3; }
.cat { font-size:4rem; }
.dialogue {
    background:#fff7fb; border-left:5px solid #e9a5cb;
    padding:1rem 1.2rem; border-radius:14px; margin:1rem 0;
    font-size:1.08rem;
}
.apology {
    background:linear-gradient(135deg,#ffe0ef,#eee2ff);
    border:2px dashed #d98bb9; border-radius:24px;
    padding:1.5rem; text-align:center;
}
.apology h1 { color:#b54d85; }
.stButton > button {
    border-radius:16px; border:1px solid #e8b5d1;
    background:#fff; color:#8d4775; font-weight:700;
    min-height:3rem; width:100%;
}
.stButton > button:hover { border-color:#c66da1; color:#a23e7c; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

if "stage" not in st.session_state:
    st.session_state.stage = 0
if "hearts" not in st.session_state:
    st.session_state.hearts = 0
if "mood" not in st.session_state:
    st.session_state.mood = ""
if "ending" not in st.session_state:
    st.session_state.ending = ""

def restart():
    st.session_state.stage = 0
    st.session_state.hearts = 0
    st.session_state.mood = ""
    st.session_state.ending = ""

def go(stage):
    st.session_state.stage = stage

st.markdown("""
<div class="hero">
  <div class="bigemoji">🐱💗🚪</div>
  <h1>MISSION: MAKE NEZ FORGIVE ME</h1>
  <p>A tiny adventure. A very dramatic apology. One extremely sassy cat.</p>
</div>
""", unsafe_allow_html=True)

st.progress(min((st.session_state.stage + 1) / 6, 1.0))
st.caption(f"Adventure stage {min(st.session_state.stage + 1, 6)} of 6")

if st.session_state.stage == 0:
    st.markdown("""
    <div class="scene">
      <div class="bigemoji">🌷🚪🌷</div>
      <h2>A mysterious pink door...</h2>
      <p>A tiny kitten is waiting outside with a message for Nez.</p>
      <p><i>“Psst... someone has something to tell you.”</i></p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("START THE ADVENTURE ✨"):
        go(1); st.rerun()

elif st.session_state.stage == 1:
    st.markdown("""
    <div class="scene">
      <div class="bigemoji">🚪</div>
      <h2>Knock knock...</h2>
      <p>Someone is standing on the other side of the door.</p>
      <div class="dialogue">🥁 *knock... knock... knock...*<br>“Nezzzz? Are you there?”</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("OPEN THE DOOR 🚪"):
        go(2); st.rerun()

elif st.session_state.stage == 2:
    st.markdown("""
    <div class="scene">
      <div class="cat">🐱</div>
      <h2>The Official Anger Inspector</h2>
      <div class="dialogue">“Nez, are you still angry with this idiot?”</div>
      <p>The cat is waiting for your honest answer. No pressure. (Okay, a little pressure.)</p>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    if c1.button("Obviously 🙄"):
        st.session_state.mood = "Obviously 🙄"; go(3); st.rerun()
    if c2.button("A little 😒"):
        st.session_state.mood = "A little 😒"; go(3); st.rerun()
    if c3.button("Depends 😂"):
        st.session_state.mood = "Depends 😂"; go(3); st.rerun()

elif st.session_state.stage == 3:
    st.markdown("""
    <div class="scene">
      <div class="cat">🐾💗🐾</div>
      <h2>THE GREAT HEART HUNT</h2>
      <p>The cat says the apology is locked away.</p>
      <div class="dialogue">“Collect five hearts to unlock the very important message. And please don't steal my snacks.”</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(f"### Hearts collected: {st.session_state.hearts} / 5")
    st.progress(st.session_state.hearts / 5)
    if st.session_state.hearts < 5:
        if st.button("COLLECT A HEART 💗"):
            st.session_state.hearts += 1
            st.rerun()
    else:
        st.success("All five hearts collected! The apology is unlocked.")
        if st.button("UNLOCK THE APOLOGY 🔓"):
            go(4); st.rerun()

elif st.session_state.stage == 4:
    st.markdown("""
    <div class="apology">
      <div class="bigemoji">🥹💗🐱</div>
      <h1>SORRYYYY NEZ!!!</h1>
      <h2>KALESHI ORAT, KYA CHAHATI HAI? 😂</h2>
      <p><b>Okay, jokes aside...</b></p>
      <p>I'm genuinely sorry if I upset you. You matter to me, and I hope we can laugh about this soon.</p>
      <h2>AB TOH MAAN JAA YAAR 🥹❤️</h2>
      <p>Signed,<br>the idiot who is trying to make things right. 🫶</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div class='scene'><h3>So, Nez... what's your verdict? 👀</h3></div>", unsafe_allow_html=True)
    a, b = st.columns(2)
    if a.button("FINE, YOU'RE FORGIVEN 💗"):
        st.session_state.ending = "forgiven"; go(5); st.rerun()
    if b.button("NOPE. STILL ANGRY 😤"):
        st.session_state.ending = "angry"; go(5); st.rerun()

elif st.session_state.stage == 5:
    if st.session_state.ending == "forgiven":
        st.markdown("""
        <div class="hero">
          <div class="bigemoji">🎉🐱💞</div>
          <h1>MISSION ACCOMPLISHED!</h1>
          <h2>NEZ HAS FORGIVEN YOU!</h2>
          <p>The cat is celebrating. The hearts are dancing. Peace has been restored.</p>
          <div class="bigemoji">🥳💗✨</div>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
    else:
        st.markdown("""
        <div class="hero">
          <div class="bigemoji">😭🐱🌧️</div>
          <h1>MISSION NOT YET ACCOMPLISHED</h1>
          <h2>NEZ IS STILL ANGRY.</h2>
          <p>The cat recommends snacks, flowers, patience and another sincere apology.</p>
          <div class="bigemoji">🍫🌷🧸</div>
          <p><i>“Don't give up, human. Try again.”</i></p>
        </div>
        """, unsafe_allow_html=True)
    if st.button("PLAY AGAIN 🔁"):
        restart(); st.rerun()

st.markdown("<p style='text-align:center; opacity:.7; margin-top:2rem;'>Made with apologies, chaos and a suspicious amount of pink. 💗</p>", unsafe_allow_html=True)
