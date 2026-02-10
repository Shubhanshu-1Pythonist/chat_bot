import streamlit as st
from nltk.chat.util import Chat, reflections
import base64
import requests

# SET PAGE CONFIG FIRST
st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

# ----------------- Background from URL -----------------
bg_url = "https://images.openai.com/static-rsc-3/66Vv2UFuzttnW9sYz8QEDoKGdp9Y7fV1LYiPUonoij9sS0ZN1KQ3scFjp5Z9RRravzpRbgM7q-tsR8wrRqII21-LBeH5U4dJ1ySQ4A5ktw4?purpose=fullsize"

def set_bg_from_url(url):
    res = requests.get(url)
    if res.status_code == 200:
        encoded = base64.b64encode(res.content).decode()
        st.markdown(
            f"""
            <style>
            .stApp {{
                background: linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.75)),
                            url("data:image/png;base64,{encoded}");
                background-size: cover;
                background-position: center;
            }}
            .st-bx {{
                color: white !important;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )

set_bg_from_url(bg_url)

# ----------------- NLTK Chatbot Pairs -----------------
pairs = [
    [r"(.*)my name is (.*)", ["Hello %2, How are you today ?"]],
    [r"(.*)help(.*)", ["I can help you"]],
    [r"(.*) your name ?", ["My name is thecleverprogrammer, but you can call me robot."]],
    [r"how are you (.*) ?", ["I'm doing very well", "I am great!"]],
    [r"sorry (.*)", ["Its alright", "Its OK"]],
    [r"(hi|hey|hello|hola|holla)(.*)", ["Hello", "Hey there"]],
    [r"(.*)", ["Our customer service will reach you"]],
]

chatbot = Chat(pairs, reflections)

# ----------------- UI -----------------
st.title("🤖 AI Rule-Based Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for role, msg in st.session_state.messages:
    with st.chat_message(role):
        st.write(msg)

# Input
user_input = st.chat_input("Type your message...")

if user_input:
    bot_response = chatbot.respond(user_input.lower())

    # Save
    st.session_state.messages.append(("user", user_input))
    st.session_state.messages.append(("assistant", bot_response))

    # Show
    with st.chat_message("user"):
        st.write(user_input)
    with st.chat_message("assistant"):
        st.write(bot_response)
