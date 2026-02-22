import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
from audio.speech_to_text import listen_answer
from analysis.answer_checker import check_answer
from analysis.scoring import calculate_score

# ---------------- CONFIG ----------------
st.set_page_config("AI Interview Analyzer", layout="centered")
st.title("🎯 AI Interview Analyzer")

# ---------------- CAMERA ----------------
class VideoProcessor(VideoProcessorBase):
    def recv(self, frame):
        return frame

webrtc_streamer(
    key="cam",
    video_processor_factory=VideoProcessor,
    media_stream_constraints={"video": True, "audio": False},
)

# ---------------- QUESTIONS ----------------
ROUNDS = {
    "Technical": [
        ("What is Python?", ["language", "programming"]),
        ("Explain OOP.", ["class", "object", "inheritance"]),
    ],
    "Aptitude": [
        ("What is the next number: 2,4,8,16?", ["32"]),
        ("If A is faster than B, who is slower?", ["b"]),
    ],
    "Coding": [
        ("What is a loop?", ["repeat", "iteration"]),
        ("Explain time complexity.", ["algorithm", "time"]),
    ],
}

ROUND_ORDER = list(ROUNDS.keys())

# ---------------- SESSION STATE ----------------
if "round_index" not in st.session_state:
    st.session_state.round_index = 0
    st.session_state.q_index = 0
    st.session_state.scores = []
    st.session_state.feedback = []
    st.session_state.completed = False

# ---------------- INTERVIEW FLOW ----------------
if not st.session_state.completed:

    current_round = ROUND_ORDER[st.session_state.round_index]
    questions = ROUNDS[current_round]

    st.subheader(f"🟢 {current_round} Round")

    if st.session_state.q_index < len(questions):
        question, keywords = questions[st.session_state.q_index]
        st.info(f"❓ {question}")

        if st.button("🎙 Answer Using Mic"):
            answer = listen_answer()

            if answer:
                words = len(answer.split())
                correct = check_answer(answer, keywords)
                posture = 20  # simulated
                # -------- FIXED HERE: pass 'answer' string instead of boolean --------
                score = calculate_score(answer, keywords, posture)

                st.session_state.scores.append(score)

                if correct:
                    st.success("✅ Correct Answer")
                    st.session_state.feedback.append("Good conceptual clarity")
                else:
                    st.error("❌ Incorrect / Incomplete")
                    st.session_state.feedback.append("Needs better fundamentals")

                st.write("🗣 You said:", answer)
                st.write("📝 Word Count:", words)
                st.write("⭐ Score:", score)

    if st.button("➡ Next Question"):
        if st.session_state.q_index < len(questions) - 1:
            st.session_state.q_index += 1
        else:
            st.session_state.q_index = 0
            st.session_state.round_index += 1

            if st.session_state.round_index >= len(ROUND_ORDER):
                st.session_state.completed = True

        st.rerun()

# ---------------- FINAL REPORT ----------------
if st.session_state.completed:
    st.title("📊 Interviewer Final Report")

    # -------- FIXED HERE: prevent ZeroDivisionError --------
    if st.session_state.scores:
        avg = int(sum(st.session_state.scores) / len(st.session_state.scores))
    else:
        avg = 0

    st.metric("Overall Score", f"{avg}/100")

    if avg >= 75:
        st.success("🎉 RESULT: HIRED")
        st.write("You are suitable for this role.")
    else:
        st.error("❌ RESULT: NOT HIRED")
        st.write("You need improvement before hiring.")

    st.subheader("📌 Interviewer Feedback")
    for f in st.session_state.feedback:
        st.write("•", f)

    st.progress(avg / 100)

    # ===== INDUSTRY LEVEL ANALYSIS =====
    st.divider()
    st.subheader("📊 Industry-Level Evaluation (100 Marks)")

    conceptual = min(40, avg)
    communication = min(25, max(avg - 10, 0))
    confidence = min(15, max(avg - 20, 0))
    posture_score = min(10, max(avg - 30, 0))
    presentation = 100 - (conceptual + communication + confidence + posture_score)

    st.write(f"🧠 Conceptual Knowledge: **{conceptual}/40**")
    st.write(f"🗣 English Communication: **{communication}/25**")
    st.write(f"💪 Confidence & Fluency: **{confidence}/15**")
    st.write(f"🧍 Posture & Body Language: **{posture_score}/10**")
    st.write(f"🎯 Overall Presentation: **{presentation}/10**")

    st.subheader("🧾 Professional Remarks")

    if posture_score >= 7:
        st.success("✔ Your posture and body language were professional.")
    else:
        st.warning("⚠ Improve posture and maintain eye-level alignment.")

    if communication >= 18:
        st.success("✔ Your English communication is clear and professional.")
    else:
        st.warning("⚠ Improve English fluency and sentence framing.")

    if confidence >= 10:
        st.success("✔ You answered confidently.")
    else:
        st.warning("⚠ Reduce hesitation and improve confidence.")