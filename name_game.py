import streamlit as st

st.title("Name Analysis")

name = st.text_input("Enter your full name:")

if st.button("Analyze"):

    score_text = str(len(name) * 137)

    if len(score_text) >= 4:
        score = score_text[-4:-2]
    else:
        score = score_text

    st.write("Analysis complete...")

    st.write(f"You are {score}% retarded.")

    st.write("Scientific conclusion:")
    st.write("If you can still find the Any key on your keyboard, there is hope.")