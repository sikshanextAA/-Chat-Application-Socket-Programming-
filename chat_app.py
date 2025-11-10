# chat_app.py (IMPROVED AND SMARTER VERSION)

import streamlit as st
import random
import time

# --- Page Configuration ---
st.set_page_config(page_title="Simple Chat Application", page_icon="💬")

# --- The Bot's "Brain" ---
def get_bot_response(user_input):
    """
    Generates a response based on the user's input using simple rules.
    """
    # Convert user input to lowercase to make matching easier
    lowered_input = user_input.lower()
    
    # --- Rules for the bot ---
    if "hello" in lowered_input or "hi" in lowered_input:
        return "Hello there! How can I help you today?"
        
    elif "fruit" in lowered_input:
        return "Some of my favorite fruits are Apples, Bananas, and Cherries! 🍎🍌🍒"
        
    elif "how are you" in lowered_input:
        return "I'm a bot, so I'm doing great! Thanks for asking."
        
    elif "your name" in lowered_input:
        return "I am a simple Chat Bot, created to help you."
        
    elif "time" in lowered_input:
        current_time = time.strftime("%I:%M %p")
        return f"The current time is {current_time}."
        
    elif "bye" in lowered_input or "goodbye" in lowered_input:
        return "Goodbye! Have a great day!"
        
    # If no specific rule matches, give a default response
    else:
        return "I see. Can you tell me more? I am still learning."

# --- App Initialization ---
st.title("💬 Simple Chat Application")
st.write("This is a simple chat interface. You are talking to a friendly (and now smarter) bot!")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]

# --- Display Chat History ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- User Input ---
# The 'if prompt :=' syntax assigns the user input to 'prompt' and checks if it's not empty
if prompt := st.chat_input("What is up?"):
    
    # 1. Add user's message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user's message in the chat
    with st.chat_message("user"):
        st.markdown(prompt)
        
    # 2. Get the bot's response
    bot_response = get_bot_response(prompt)
    
    # 3. Add bot's response to chat history
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    # Display bot's response in the chat
    with st.chat_message("assistant"):
        st.markdown(bot_response)