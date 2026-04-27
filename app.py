import streamlit as st
import google.generativeai as genai
import os

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Chatbot", layout="centered")

# --- API KEY HANDLING ---
api_key = st.sidebar.text_input("Gemini API Key", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # --- DYNAMIC MODEL CHECK ---
        # Ye code khud check karega ke aapke paas kaunsa model available hai
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        
        # Priority list
        if 'models/gemini-1.5-flash' in available_models:
            target_model = 'models/gemini-1.5-flash'
        elif 'models/gemini-pro' in available_models:
            target_model = 'models/gemini-pro'
        elif len(available_models) > 0:
            target_model = available_models[0]
        else:
            st.error("Aapki API key ke liye koi model available nahi hai.")
            st.stop()
            
        model = genai.GenerativeModel(target_model)
        st.sidebar.success(f"Connected to: {target_model}")
        
    except Exception as e:
        st.error(f"Configuration Error: {e}")
        st.stop()
else:
    st.info("Sidebar mein apni API Key enter karein.")
    st.stop()

# --- CHAT UI ---
st.title("🤖 Urdu & English Chatbot by Peerzado Lund")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Purani chats dikhana
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Yahan likhein..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("processing"):
        try:
            response = model.generate_content(prompt)
            
            if response.text:
                full_response = response.text
                with st.chat_message("assistant"):
                    st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            else:
                st.error("Model ne response nahi diya. Safety settings check karein.")
                
        except Exception as e:
            st.error(f"Response Error: {e}")