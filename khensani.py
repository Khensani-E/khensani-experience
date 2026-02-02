import streamlit as st
import random
from pathlib import Path

def load_css():
    css = Path("style.css")
    if css.exists():
        st.markdown(f"<style>{css.read_text()}</style>", unsafe_allow_html=True)

load_css()


# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="The Khensani Experience",
    page_icon="🎮",
    layout="wide"
)

# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------
if "xp" not in st.session_state:
    st.session_state.xp = 0

if "traits" not in st.session_state:
    st.session_state.traits = set()

if "chapters_completed" not in st.session_state:
    st.session_state.chapters_completed = set()

# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------
def unlock_trait(trait):
    if trait not in st.session_state.traits:
        st.session_state.traits.add(trait)
        st.toast(f"🏷️ Trait Unlocked: {trait}", icon="✨")

def complete_chapter(chapter, xp):
    if chapter not in st.session_state.chapters_completed:
        st.session_state.chapters_completed.add(chapter)
        st.session_state.xp += xp
        st.toast(f"+{xp} XP earned!", icon="🎉")

def character_mood(xp):
    if xp < 50:
        return "😐 Curious Explorer"
    elif xp < 150:
        return "😄 Purpose-Driven Builder"
    elif xp < 250:
        return "🔥 Confident Leader"
    else:
        return "🚀 Visionary in Motion"
    
def narrator(xp, traits):
    if xp < 50:
        return "A journey begins quietly, shaped by curiosity."
    if "🛡️ Ethical Technologist" in traits:
        return "Integrity guides every decision, even under pressure."
    if "👥 Community Leader" in traits:
        return "Leadership emerges through service, not status."
    if xp > 200:
        return "Purpose, skill, and vision now move as one."
    return "Each choice leaves a mark on the path forward."

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("🎮 The Khensani Experience")
st.subheader("A playable journey through purpose, leadership, and technology")

st.metric("🌟 XP", st.session_state.xp)
st.markdown(f"**🧍 Character Mood:** {character_mood(st.session_state.xp)}")

st.progress(min(st.session_state.xp / 300, 1.0))
st.divider()

# -------------------------------------------------
# TRAITS DISPLAY
# -------------------------------------------------
st.markdown("### 🏷️ Traits Earned")
if st.session_state.traits:
    for trait in st.session_state.traits:
        st.markdown(f"- {trait}")
else:
    st.caption("No traits unlocked yet — play to discover them.")

st.divider()

# -------------------------------------------------
# SIDEBAR — STORY CHAPTERS
# -------------------------------------------------
chapter = st.sidebar.radio(
    "📖 Story Chapters",
    [
        "🌱 Chapter 1: The Spark",
        "🧠 Chapter 2: The Builder",
        "⚔️ Chapter 3: The Challenger",
        "👩🏽‍🏫 Chapter 4: The Leader",
        "🔮 Final Chapter: The Visionary"
    ]
)

# -------------------------------------------------
# CHAPTER 1 — THE SPARK
# -------------------------------------------------
if chapter == "🌱 Chapter 1: The Spark":
    st.header("🌱 The Spark")

    st.write(
        "You encounter technology for the first time — not just as code, "
        "but as a way to change lives."
    )

    choice = st.radio(
        "What pulls you toward tech?",
        [
            "Building impressive systems",
            "Solving problems that affect real people",
            "Competition and recognition"
        ]
    )

    if st.button("Reflect on this choice"):
        if choice == "Solving problems that affect real people":
            unlock_trait("🌱 Impact-Driven Builder")
            complete_chapter("spark", 30)
            st.success("Purpose found. Your journey begins with meaning.")
        else:
            complete_chapter("spark", 10)
            st.info("A valid path — purpose will still be shaped ahead.")

# -------------------------------------------------
# CHAPTER 2 — THE BUILDER
# -------------------------------------------------
elif chapter == "🧠 Chapter 2: The Builder":
    st.header("🧠 The Builder")

    st.write(
        "You are tasked with building a digital system for farmers "
        "in underserved communities."
    )

    decision = st.radio(
        "What do you prioritise first?",
        [
            "Understanding the users deeply",
            "System architecture and scalability",
            "Fast delivery"
        ]
    )

    if st.button("Make the design decision"):
        if decision == "Understanding the users deeply":
            unlock_trait("🧩 Systems Thinker")
            complete_chapter("builder", 40)
            st.success("You design systems around people — not assumptions.")
        else:
            complete_chapter("builder", 15)
            st.warning("Strong technical instinct — but people come first.")

# -------------------------------------------------
# CHAPTER 3 — THE CHALLENGER
# -------------------------------------------------
elif chapter == "⚔️ Chapter 3: The Challenger":
    st.header("⚔️ The Challenger")

    st.write(
        "During a hackathon, you realise a shortcut could secure a win — "
        "but it exposes user data."
    )

    decision = st.radio(
        "What do you do?",
        [
            "Take the shortcut and win",
            "Secure the system even if you lose points",
            "Ignore the issue for now"
        ]
    )

    if st.button("Decide under pressure"):
        if decision == "Secure the system even if you lose points":
            unlock_trait("🛡️ Ethical Technologist")
            complete_chapter("challenger", 50)
            st.success("Integrity chosen. Trust preserved.")
        else:
            complete_chapter("challenger", 5)
            st.error("Short-term gain — long-term risk.")

# -------------------------------------------------
# CHAPTER 4 — THE LEADER
# -------------------------------------------------
elif chapter == "👩🏽‍🏫 Chapter 4: The Leader":
    st.header("👩🏽‍🏫 The Leader")

    st.write(
        "Leadership emerges — not through authority, but through service."
    )

    leadership = st.multiselect(
        "How do you lead others?",
        [
            "Mentoring peers",
            "Teaching technical skills",
            "Creating structure and direction",
            "Advocating for fairness"
        ]
    )

    if st.button("Step into leadership"):
        if leadership:
            unlock_trait("👥 Community Leader")
            complete_chapter("leader", 30)
            st.success("Leadership recognised through action.")
        else:
            st.info("Leadership begins with intention.")

# -------------------------------------------------
# FINAL CHAPTER — THE VISIONARY
# -------------------------------------------------
elif chapter == "🔮 Final Chapter: The Visionary":
    if st.session_state.xp < 200 or len(st.session_state.traits) < 3:
        st.warning(
            "🔒 This chapter unlocks through purpose, ethics, and leadership.\n\n"
            "Earn at least **200 XP** and **3 traits**."
        )
    else:
        st.header("🔮 The Visionary")

        st.write(
            "The journey comes into focus.\n\n"
            "Your mission is to eradicate poverty, empower communities, "
            "and build sustainable systems that restore dignity and opportunity."
        )

        unlock_trait("🚀 Visionary")
        st.balloons()

        st.markdown("### 🏁 Journey Complete")
        st.success("Thank you for playing through the story.")

# -------------------------------------------------
# EASTER EGG
# -------------------------------------------------
st.divider()
if st.checkbox("👀 Look behind the scenes"):
    st.code("Built with purpose, resilience, and vision.")
    st.toast("🎉 Easter Egg Found! +15 XP")
    st.session_state.xp += 15
