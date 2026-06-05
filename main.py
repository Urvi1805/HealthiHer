import streamlit as st
import os
import datetime
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# API Key Setup
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model_name="mixtral-8x7b-32768", api_key=GROQ_API_KEY)

# Function to calculate BMI
def calculate_bmi(weight, height):
    try:
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        return round(bmi, 2)
    except:
        return None

# Function to get health & diet recommendations
def get_health_recommendations(user_data):
    prompt = PromptTemplate(
        input_variables=["user_details"],
        template="""
        Based on the following user health profile, provide a personalized daily routine including and also suggest some health and wellness product recommendations:
        - 🌞 Morning routine
        - 📋 Instructions for the day
        - 🍽 Diet & meal plan
        - 🏋️ Exercise suggestions
        - 😴 Sleep and relaxation tips
        - 🏥 Health & wellness recommendations
        - 🌿 Ayurvedic solutions
        - 💪 Motivational message at the end
        
        User Details:
        {user_details}
        """
    )
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(user_details=user_data)

# Streamlit UI with sidebar for form input
st.set_page_config(page_title="Health & Wellness Guide", layout="wide")

st.sidebar.title("📋 Fill Your Details")

with st.sidebar.form("health_form"):
    full_name = st.text_input("✨ Full Name")
    current_year = datetime.date.today().year
    dob = st.date_input("🎂 Date of Birth", min_value=datetime.date(1950, 1, 1), max_value=datetime.date(current_year, 12, 31))
    
    st.subheader("🩺 Health & Wellness")
    height = st.number_input("📏 Height (cm)", min_value=50, max_value=250)
    weight = st.number_input("⚖️ Weight (kg)", min_value=20, max_value=200)
    bmi = calculate_bmi(weight, height)
    if bmi:
        st.write(f"*💡 Your BMI:* {bmi}")
    
    cycle_length = st.number_input("🩸 Menstrual Cycle Length (days)", min_value=20, max_value=40)
    last_period = st.date_input("📅 Last Period Date")
    irregular_periods = st.radio("❓ Any irregularities?", ["Yes", "No"])
    pregnancy_status = st.selectbox("🤰 Pregnancy Status", ["Not Pregnant", "Trying to Conceive", "Currently Pregnant"])
    health_conditions = st.text_area("🩺 Health Conditions (PCOS, Thyroid, Diabetes, etc.)")
    allergies = st.text_area("⚠️ Allergies (if any)")
    activity_level = st.selectbox("🏃 Physical Activity Level", ["Sedentary", "Light", "Moderate", "Active"])
    
    st.subheader("🍎 Lifestyle & Preferences")
    diet = st.selectbox("🥗 Dietary Preferences", ["Vegetarian", "Vegan", "Non-Vegetarian", "Keto", "Mediterranean"])
    fitness_goal = st.selectbox("🎯 Fitness Goals", ["Weight Loss", "Muscle Gain", "Maintain Health"])
    mental_health = st.radio("🧘 Mental Health Check", ["Low Stress", "Moderate Stress", "High Stress"])
    preferred_topics = st.multiselect("📚 Preferred Healthcare Topics", ["Menstrual Health", "Pregnancy", "Mental Wellness", "Fitness", "Nutrition", "Sleep"])
    
    st.subheader("🔒 Privacy & Consent")
    agree_terms = st.checkbox("✅ I agree to Terms & Conditions")
    opt_in_updates = st.checkbox("📢 Subscribe to Daily Health Updates")
    
    submitted = st.form_submit_button("🚀 Get Personalized Plan")

st.title("🌿 Personalized Women's Health & Wellness Guide")
st.markdown("Your AI-powered health assistant for personalized daily routines! 💖")

if submitted:
    if not agree_terms:
        st.error("❗ You must agree to the Terms & Conditions to proceed.")
    else:
        user_data = f"""
        - Name: {full_name}
        - Age: {current_year - dob.year}
        - Height: {height} cm
        - Weight: {weight} kg
        - BMI: {bmi}
        - Menstrual Cycle: {cycle_length} days
        - Last Period Date: {last_period}
        - Irregularities: {irregular_periods}
        - Pregnancy Status: {pregnancy_status}
        - Health Conditions: {health_conditions}
        - Allergies: {allergies}
        - Activity Level: {activity_level}
        - Dietary Preference: {diet}
        - Fitness Goal: {fitness_goal}
        - Mental Health: {mental_health}
        - Preferred Topics: {", ".join(preferred_topics)}
        """
        
        with st.spinner("Generating your personalized health report... ⏳"):
            recommendation = get_health_recommendations(user_data)

            # Display name and date before recommendations
            st.success(f"✨ *Health & Wellness Plan for {full_name}*")
            st.write(f"📅 *Date:* {datetime.date.today().strftime('%B %d, %Y')}")
            st.write("")

            st.subheader("💡 Your Personalized Recommendations:")
            st.write(recommendation)