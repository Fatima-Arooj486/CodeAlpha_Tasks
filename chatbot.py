import streamlit as st
from translate import Translator
from difflib import SequenceMatcher

# ----------------------------
# Streamlit Page Config
# ----------------------------
st.set_page_config(page_title="Adventure Chatbot", layout="wide", page_icon="🤖")
st.markdown("""

    <style> 
    body {background: linear-gradient(to right, #e0c3fc, #8ec5fc);}
    .card {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        margin-bottom: 15px;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
    }
    .stButton>button {
        background-color:#6a11cb; 
        color:white; 
        font-size:16px; 
        border-radius:12px; 
        padding:10px 25px; 
        transition:0.3s;
    }
    .stButton>button:hover { background-color:#2575fc; }
    input[type=text] { padding:10px; font-size:16px; border-radius:10px; width:100%; }
    </style>
    """, unsafe_allow_html=True
)

# ----------------------------
# Adventure Chatbot Title
# ----------------------------
st.markdown("""
<div class="card" style="text-align:center;">
    <h1>Adventure Chatbot</h1>
    <p>Ask anything about AI, Python, ML, Data Science & more! English & Urdu supported</p>
</div>
""", unsafe_allow_html=True)

# ----------------------------
# Knowledge Base
# ----------------------------
qa_pairs = [
    {"q": "what is ai", "a": "AI means Artificial Intelligence. It allows machines to think and learn like humans."},
    {"q": "define ai", "a": "Artificial Intelligence enables computers to perform tasks that typically require human intelligence."},
    {"q": "ai kya hai", "a": "AI ka matlab Artificial Intelligence hai. Ye machines ko insano ki tarah sochne aur seekhne deta hai."},
    {"q": "what is machine learning", "a": "Machine Learning is a subset of AI that enables systems to learn and improve from experience automatically."},
    {"q": "what is deep learning", "a": "Deep Learning is a branch of Machine Learning that uses neural networks to model complex patterns."},
    {"q": "what is python", "a": "Python is a versatile programming language used for AI, web development, and data science."},
    {"q": "tell me about python", "a": "Python is easy to learn and widely used for software development, AI, and automation."},
    {"q": "how does ai help humans", "a": "AI helps humans by automating tasks, analyzing big data, and making smart predictions."},
    {"q": "ai ke faide kya hain", "a": "AI humans ki madad karta hai tasks automate kar ke, data analyze kar ke aur smart decisions le ke."},
    {"q": "what is natural language processing", "a": "NLP is a field of AI that focuses on the interaction between computers and human languages."},
    {"q": "what is chatbot", "a": "A chatbot is a computer program that can simulate a conversation with human users."},
    {"q": "what is data science", "a": "Data Science involves analyzing data to extract knowledge and insights to solve real-world problems."},
    {"q": "how to learn ai", "a": "To learn AI, start with Python, understand Machine Learning basics, and practice building projects."},
    {"q": "ai ke future mein kya hai", "a": "AI ka future bright hai. Ye healthcare, finance, education, aur robotics jaise fields mein revolution la raha hai."}
]

# ----------------------------
# Helper Functions
# ----------------------------
def find_best_match(user_input):
    user_input = user_input.lower()
    best_score = 0
    best_answer = "Sorry, I don't understand that. Try asking something else."

    for pair in qa_pairs:
        score = SequenceMatcher(None, user_input, pair["q"]).ratio()
        if score > best_score:
            best_score = score
            best_answer = pair["a"]

    if best_score < 0.4:  # threshold
        best_answer = "Sorry, I don't understand that. Try asking something else."
    return best_answer

# ----------------------------
# User Input Section
# ----------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
user_text = st.text_input("Type your question here...")
target_lang = st.selectbox("Answer Language:", ["English", "Urdu"])
st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# Respond Button
# ----------------------------
if st.button("Send"):
    if user_text.strip() != "":
        answer = find_best_match(user_text)

        # Translate if Urdu selected
        if target_lang.lower() == "urdu" and "AI" not in answer:
            translator = Translator(to_lang="ur")
            try:
                answer = translator.translate(answer)
            except:
                pass

        # Display answer
        st.markdown(f"<div class='card'><p>{answer}</p></div>", unsafe_allow_html=True)
    else:
        st.warning("Please type something!")

# ----------------------------
# Footer
# ----------------------------
st.markdown("""
<div class="card" style="text-align:center;">
<p>Tip: Ask about AI, Python, ML, Data Science & more! Chatbot supports English & Urdu and has adventure-style interface!</p>
</div>
""", unsafe_allow_html=True)