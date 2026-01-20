import streamlit as st
from essay_checker import evaluate, feedback

st.set_page_config(page_title="AI Essay Checker", layout="centered")

st.title("🧠 AI Essay & Passage Checker")
st.write("Check grammar, structure, vocabulary, and relevance instantly.")

topic = st.text_input("Enter Topic (optional):")

text = st.text_area(
    "Paste your essay / passage / sentences here:",
    height=250
)

if st.button("Evaluate Writing"):
    if len(text.strip()) < 10:
        st.warning("Please enter more text for evaluation.")
    else:
        scores, overall = evaluate(text, topic)

        st.subheader("📊 Scores")
        for k, v in scores.items():
            st.write(f"**{k}**: {v}/10")

        st.success(f"⭐ Overall Score: {overall}/10")

        st.subheader("📝 Feedback")
        for c in feedback(scores):
            st.write("- ", c)
