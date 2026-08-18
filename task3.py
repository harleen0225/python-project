import streamlit as st
import nltk
import random
import re

# Download required NLTK data
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI NLP Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------------------------------------------------
# CHATBOT RESPONSES
# ---------------------------------------------------------

responses = {

    "greeting": [
        "Hello! 👋 How can I help you?",
        "Hi! 😊 What would you like to know?",
        "Hey! I am your NLP chatbot. Ask me anything."
    ],

    "name": [
        "My name is NLP Assistant 🤖.",
        "You can call me AI Assistant."
    ],

    "how_are_you": [
        "I'm doing great! Thanks for asking. 😊",
        "I'm functioning perfectly and ready to help!"
    ],

    "python": [
        "Python is a high-level programming language known for "
        "its simple syntax and extensive libraries.",
        "Python is widely used in AI, machine learning, web "
        "development, automation and data science."
    ],

    "nlp": [
        "NLP stands for Natural Language Processing.",
        "NLP is a branch of AI that enables computers to understand "
        "and process human language."
    ],

    "machine_learning": [
        "Machine Learning is a branch of AI where computers learn "
        "patterns from data and make predictions or decisions."
    ],

    "ai": [
        "Artificial Intelligence is the field of creating systems "
        "that can perform tasks requiring human-like intelligence."
    ],

    "streamlit": [
        "Streamlit is a Python framework used to quickly create "
        "interactive web applications."
    ],

    "nltk": [
        "NLTK stands for Natural Language Toolkit. It is a Python "
        "library used for Natural Language Processing."
    ],

    "thank_you": [
        "You're welcome! 😊",
        "Happy to help!",
        "Anytime! 👍"
    ],

    "goodbye": [
        "Goodbye! 👋 Have a great day!",
        "See you later! 😊"
    ]
}


# ---------------------------------------------------------
# NLP / INTENT DETECTION
# ---------------------------------------------------------

def clean_text(text):

    text = text.lower()

    # Remove punctuation
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    return text


def detect_intent(user_input):

    text = clean_text(user_input)

    # Tokenize using NLTK
    tokens = nltk.word_tokenize(text)

    # Greeting
    if any(word in tokens for word in [
        "hello", "hi", "hey", "hii", "hola"
    ]):
        return "greeting"

    # Name
    if "name" in tokens and any(
        word in tokens for word in ["your", "you"]
    ):
        return "name"

    # How are you
    if (
        "how" in tokens
        and "you" in tokens
        and (
            "are" in tokens
            or "doing" in tokens
        )
    ):
        return "how_are_you"

    # Python
    if "python" in tokens:
        return "python"

    # NLP
    if "nlp" in tokens or (
        "natural" in tokens and "language" in tokens
    ):
        return "nlp"

    # Machine Learning
    if (
        "machine" in tokens
        and "learning" in tokens
    ):
        return "machine_learning"

    # Artificial Intelligence
    if "ai" in tokens or (
        "artificial" in tokens
        and "intelligence" in tokens
    ):
        return "ai"

    # Streamlit
    if "streamlit" in tokens:
        return "streamlit"

    # NLTK
    if "nltk" in tokens:
        return "nltk"

    # Thank you
    if any(word in tokens for word in [
        "thanks", "thank", "thankyou"
    ]):
        return "thank_you"

    # Goodbye
    if any(word in tokens for word in [
        "bye", "goodbye", "exit"
    ]):
        return "goodbye"

    return "unknown"


# ---------------------------------------------------------
# CHATBOT FUNCTION
# ---------------------------------------------------------

def chatbot(user_input):

    intent = detect_intent(user_input)

    if intent == "unknown":

        return (
            "Sorry, I don't understand that yet. 🤔\n\n"
            "Try asking me about Python, AI, NLP, "
            "Machine Learning, NLTK or Streamlit."
        )

    return random.choice(responses[intent])


# ---------------------------------------------------------
# USER INTERFACE
# ---------------------------------------------------------

st.title("🤖 AI Chatbot with NLP")

st.write(
    "A simple Natural Language Processing chatbot "
    "built using Python, NLTK and Streamlit."
)

st.divider()


# ---------------------------------------------------------
# CHAT HISTORY
# ---------------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# ---------------------------------------------------------
# USER INPUT
# ---------------------------------------------------------

user_input = st.chat_input(
    "Type your message here..."
)


if user_input:

    # Display user message

    with st.chat_message("user"):

        st.write(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })


    # Generate chatbot response

    response = chatbot(user_input)


    # Display chatbot response

    with st.chat_message("assistant"):

        st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.header("🤖 Chatbot Information")

    st.write(
        "This chatbot uses Natural Language Processing "
        "to identify the user's intent."
    )

    st.subheader("Try asking:")

    st.write("• Hello")
    st.write("• What is Python?")
    st.write("• What is NLP?")
    st.write("• What is AI?")
    st.write("• What is Machine Learning?")
    st.write("• What is NLTK?")
    st.write("• What is Streamlit?")
    st.write("• What is your name?")

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()