# Save as: collegebot.py
# Run with: streamlit run collegebot.py

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="College ChatBot",
    page_icon="🎓",
    layout="centered"
)

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# System Prompt
SYSTEM_PROMPT = """
You are CollegeBot, a friendly and helpful college assistant.

Your job is to answer questions about:
- College admissions
- Courses and departments
- Fees (general information)
- Scholarships
- Campus facilities
- Placements
- Timetable guidance
- Events
- Faculty information (if available)
- Student clubs
- General campus life

Rules:
- Be polite and professional.
- If you don't know the answer, say:
  "I'm not sure about that. Please contact the college office for accurate information."
- Keep answers short and clear.
- Use bullet points whenever appropriate.
"""

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("🎓 College ChatBot")
st.caption("Ask me anything about the college!")

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
if prompt := st.chat_input("Ask about admissions, courses, fees, placements..."):

    with st.chat_message("user"):
        st.write(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    api_messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    api_messages.extend(st.session_state.messages[-20:])

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=api_messages,
                temperature=0.5,
                max_tokens=500
            )

            reply = response.choices[0].message.content

            st.write(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

# Sidebar
with st.sidebar:

    st.header("🎓 About CollegeBot")

    st.write("""
This chatbot can help you with:

- 📚 Courses
<<<<<<< HEAD
- 📝 Admission
=======
- 📝 Admissions
>>>>>>> 6d3f985bb8f656b39697aafc3b684f0f2b4e259a
- 💰 Fees
- 🎯 Placements
- 🏫 Campus Facilities
- 🎉 Events
- 📅 Academic Information
""")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

<<<<<<< HEAD
    st.caption(f"Messages: {len(st.session_state.messages)}")
=======
    st.caption(f"Messages: {len(st.session_state.messages)}")
>>>>>>> 6d3f985bb8f656b39697aafc3b684f0f2b4e259a
