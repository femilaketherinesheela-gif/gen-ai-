import streamlit as st
import re
import random

st.set_page_config(page_title="AI Study Buddy", page_icon="📚")
st.title("📚 AI Study Buddy")
st.write("Paste your notes, then choose a study tool.")

notes = st.text_area("Your study notes", height=220,
                     placeholder="Paste a paragraph or your class notes here...")

tool = st.selectbox(
    "Choose a tool",
    ["Answer from notes", "Summarize notes", "Create quiz questions"]
)

def sentences_from(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]

if tool == "Answer from notes":
    question = st.text_input("Ask a question about your notes")
    if st.button("Find answer"):
        if not notes.strip() or not question.strip():
            st.warning("Enter your notes and a question first.")
        else:
            words = set(re.findall(r"\w+", question.lower()))
            sentences = sentences_from(notes)
            scored = sorted(
                sentences,
                key=lambda s: sum(word in s.lower() for word in words),
                reverse=True
            )
            if scored and sum(word in scored[0].lower() for word in words) > 0:
                st.write("**Answer from your notes:**")
                st.write(scored[0])
            else:
                st.info("I couldn’t find a matching answer in these notes.")

elif tool == "Summarize notes":
    if st.button("Summarize"):
        if not notes.strip():
            st.warning("Paste your notes first.")
        else:
            sentences = sentences_from(notes)
            summary = " ".join(sentences[:3])
            st.write("**Short summary:**")
            st.write(summary)

else:
    count = st.number_input("Number of questions", min_value=1, max_value=10, value=3)
    if st.button("Create quiz"):
        if not notes.strip():
            st.warning("Paste your notes first.")
        else:
            sentences = sentences_from(notes)
            usable = [s for s in sentences if len(s.split()) >= 5]
            if not usable:
                st.info("Add a few complete sentences to make quiz questions.")
            else:
                random.shuffle(usable)
                for i, sentence in enumerate(usable[:int(count)], start=1):
                    st.write(f"**{i}.** What does this note say?")
                    st.write(sentence)
                    st.write("Answer: " + sentence)
                    st.divider()

st.caption("Prototype: results are generated using simple text matching, not a trained AI model.")
