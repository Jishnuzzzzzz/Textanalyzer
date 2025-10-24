# Save this as text_analyzer_app.py

import streamlit as st
from collections import Counter

def analyze_text(text):
    lines = text.strip().split('\n')
    words = text.split()
    characters = len(text)
    word_freq = Counter(word.strip(".,!?;:\"'").lower() for word in words)

    result = f"**Total Lines:** {len(lines)}  \n"
    result += f"**Total Words:** {len(words)}  \n"
    result += f"**Total Characters:** {characters}  \n\n"
    result += "**Word Frequency:**\n"
    for word, freq in word_freq.items():
        result += f"- {word}: {freq}\n"
    return result

# Streamlit UI
st.title("📝 Text Analyzer")
st.write("Paste your text below and click 'Analyze Text'.")

input_text = st.text_area("Enter your paragraph here:", height=200)

if st.button("Analyze Text"):
    if input_text.strip() == "":
        st.warning("Please enter some text to analyze.")
    else:
        result = analyze_text(input_text)
        st.markdown(result)
