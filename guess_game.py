import random
import streamlit as st

st.set_page_config(page_title="Number Guessing Game", page_icon="🎲")
st.title("Number Guessing Game 🎯")

# Initialize session state
if 'number' not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = ""

# Input form
with st.form("guess_form", clear_on_submit=True):
    guess = st.number_input("Enter your guess (1-100)", min_value=1, max_value=100, step=1)
    submitted = st.form_submit_button("Submit Guess")

    if submitted:
        st.session_state.attempts += 1
        if guess < st.session_state.number:
            st.session_state.message = "Too low 📉"
        elif guess > st.session_state.number:
            st.session_state.message = "Too high 📈"
        else:
            st.session_state.message = f"Correct 🎉 You guessed it in {st.session_state.attempts} attempts!"

# Display feedback
st.subheader("Result")
st.write(st.session_state.message)

# Restart button
if st.button("Restart Game"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "Game restarted! Try again."
    st.experimental_rerun()
