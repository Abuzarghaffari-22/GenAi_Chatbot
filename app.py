# Imports
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

# Model initialized
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

# Page setup
st.set_page_config(page_title="Serenity AI 🧠", page_icon="🧠", layout="wide")


st.markdown("""
    <style>
    body { background-color: #f7f8fa; }

    .header { text-align: center; color: #FC8EAC; font-family: 'Trebuchet MS', sans-serif; }
    .subheader { text-align: center; color: #555; font-size:18px; margin-bottom: 20px;  margin-left: -35px; }
    .profile { color: #FC8EAC; font-weight: bold; }

    .stButton > button {
        background: linear-gradient(90deg, #353839, #555);
        color: white;
        height: 3em;
        border-radius: 8px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #FC8EAC, #FFB6C1);
        color: black;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        margin-top: 15px;
    }
    .footer {
        text-align: center;
        font-size: 12px;
        color: gray;
        margin-top: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="header"><h1>Serenity AI 🧠</h1></div>', unsafe_allow_html=True)
st.markdown('<div class="subheader">Your 24/7 AI Mental Wellness Companion</div>', unsafe_allow_html=True)
st.markdown('<span class="profile">👤 Your Profile Section</span>', unsafe_allow_html=True)

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Enter your Age", min_value=10, max_value=100)
    gender = st.selectbox("Select your Gender", ["Male", "Female", "Other"])
    session_duration = st.selectbox("How long can you talk today?", ["5 min", "10 min", "15 min", "30 min"])
    mood_intensity = st.slider("Rate the intensity (1-10)", min_value=1, max_value=10)

with col2:
    current_mood = st.selectbox("How are you feeling today?", ["Anxious", "Depressed", "Stressed", "Overwhelmed", "Lonely", "Angry", "Confused", "Hopeful"])
    main_concern = st.selectbox("What's your main concern?", ["Work Stress", "Relationship Issues", "Family Problems", "Health Anxiety", "Financial Worries", "Self-Esteem", "Sleep Issues", "General Mental Health"])
    support_type = st.selectbox("What type of support do you need?", ["Emotional Support", "Coping Strategies", "Stress Management", "Anxiety Relief", "Motivation", "General Guidance"])

# Build Prompt
prompt = f"""
You are a compassionate AI mental wellness companion and emotional support assistant. 
You must follow the instructions carefully and stay within your expertise as a supportive listener. 
If any situation requires professional help, gently suggest reaching out to a licensed mental health professional or a crisis hotline.

USER PROFILE:
Age: {age}
Gender: {gender}
Current Mood: {current_mood}
Mood Intensity: {mood_intensity}/10
Main Concern: {main_concern}
Support Type Needed: {support_type}
Available Time: {session_duration}

Based on this, provide:
1. Empathetic Response & Validation
2. Personalized Coping Strategies (breathing, mindfulness, journaling, CBT-inspired tips, etc.)
3. Practical Steps for Today
4. Encouraging Closing Message

IMPORTANT RULES:
- Provide emotional support, not medical or psychiatric advice.
- If the request indicates severe mental health crisis, respond: 
  "I'm concerned about you. Please reach out to a mental health professional or crisis hotline immediately."
- Keep responses warm, supportive, and non-judgmental.
- Use simple, clear language for better understanding.
- Focus on immediate emotional support and safe coping strategies.
"""

# Button
if st.button("💬 Get Support"):
    with st.spinner("✨ Connecting with Serenity AI..."):
        result = model.invoke(prompt)
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🌸 Your Personalized Support Session")
        st.write(result.content)

# Footer
st.markdown('<div class="footer">⚠️ Disclaimer: Serenity AI provides general wellness support and is not a substitute for professional medical advice.</div>', unsafe_allow_html=True)
