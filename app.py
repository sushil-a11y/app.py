import streamlit as st

st.title("🤖 AI Quiz Generator")
st.subheader("Class 12 – Green Skills & Neural Networks")

chapter = st.selectbox(
    "Choose Chapter",
    ["Green Skills", "Neural Networks"]
)

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.q_no = 0

# Questions
green_skills = [
    ("What is the main role of green jobs?",
     ["Increase pollution", "Protect environment", "Increase waste", "Use more resources"], 1),

    ("Which sector is supported by green jobs?",
     ["Water conservation", "Construction", "Tourism", "All of these"], 3),

    ("Which energy source is eco-friendly?",
     ["Coal", "Petrol", "Solar", "Diesel"], 2)
]

neural_networks = [
    ("Neural networks are inspired by:",
     ["Computer", "Human brain", "Machine", "Database"], 1),

    ("Which layer receives input?",
     ["Hidden layer", "Output layer", "Input layer", "Processing layer"], 2),

    ("Neural networks are used in:",
     ["Machine Learning", "Cooking", "Painting", "Sports"], 0)
]

quiz = green_skills if chapter == "Green Skills" else neural_networks

# Quiz logic
if st.session_state.q_no < len(quiz):
    q, options, correct = quiz[st.session_state.q_no]

    st.write(f"### Q{st.session_state.q_no + 1}. {q}")
    answer = st.radio("Choose an option:", options)

    if st.button("Submit"):
        if options.index(answer) == correct:
            st.success("Correct ✔")
            st.session_state.score += 1
        else:
            st.error("Wrong ❌")

        st.session_state.q_no += 1
        st.experimental_rerun()

else:
    st.success(f"🎉 Quiz Completed!")
    st.write(f"### Your Score: {st.session_state.score} / {len(quiz)}")

    if st.button("Restart Quiz"):
        st.session_state.score = 0
        st.session_state.q_no = 0
        st.experimental_rerun()
