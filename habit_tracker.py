import streamlit as st
import pandas as pd
import json
import os
from datetime import date, datetime, timedelta
import plotly.express as px

# 1. Page Configuration & Custom CSS for Background
st.set_page_config(page_title="My Habits 2026", layout="wide")

import base64
def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# --- خيار (أ): إذا كنت تريد وضع صورة من جهازك ---
# تأكد من وجود صورة باسم background.jpg في نفس المجلد
# bin_str = get_base64('background.jpg') 
# background_style = f'background-image: url("data:image/png;base64,{bin_str}");'

# --- خيار (ب): إذا كنت تريد رابط صورة من الإنترنت أو لون متدرج ---
bin_str = get_base64('background.jpg') 
background_style = f'background-image: url("data:image/png;base64,{bin_str}");'

st.markdown(f"""
    <style>
    .stApp {{
        {background_style}
        background-size: cover;
        background-attachment: fixed;
    }}
    /* التعديلات التالية لضمان وضوح النص فوق الخلفية الجديدة */
    .stMarkdown, .stTitle, h1, h2, h3, p {{
        color: white !important;
    }}
    .stCheckbox {{
        background-color: rgba(0, 0, 0, 0.3); /* خلفية شفافة للعادات */
        padding: 5px;
        border-radius: 5px;
    }}
    </style>
    """, unsafe_allow_html=True)

# 2. Data Handling
DATA_FILE = "habit_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

user_data = load_data()
today = str(date.today())

# 3. Habits List with Emojis (as seen in VideoCapture_20260512-185617_2.jpg)
HABITS = {
    "Wake up at 05:00 ⏰": "Wake up at 05:00 AM",
    "Gym 🏋️‍♂️": "Body Training (Gym)",
    "Run for 30 mins 🏃‍♂️": "Run for 30 mins",
    "Cold Shower 🚿": "Cold Shower",
    "Meditation 🧘‍♂️": "Meditation (15 mins)",
    "Deep Work 💻": "Start & Complete Work",
    "No Bad Habits 🚫": "Quit Bad Habits",
    "Reading 📚": "Read/Listen to a Book",
    "Social Detox 📱": "Reduce Social Media",
    "Goal Reached 🎯": "Reached Daily Goal?"
}
HABIT_KEYS = list(HABITS.keys())

# 4. Header Section
st.title("My Habits 2026")
st.write(f"Current Status for: **{today}**")

if today not in user_data:
    user_data[today] = {h: False for h in HABIT_KEYS}

# 5. Main Dashboard Organization
col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown('<div class="habit-header">My Habits Checklist</div>', unsafe_allow_html=True)
    completed_count = 0
    # Container for the habits list
    with st.container(border=True):
        for habit in HABIT_KEYS:
            is_done = st.checkbox(habit, value=user_data[today].get(habit, False), key=f"today_{habit}")
            user_data[today][habit] = is_done
            if is_done:
                completed_count += 1
    save_data(user_data)

with col2:
    score = (completed_count / len(HABIT_KEYS)) * 100
    st.subheader("Analysis & Progress")
    
    # Progress bar and metrics like the images
    st.progress(score / 100)
    c1, c2 = st.columns(2)
    c1.metric("Progress %", f"{score:.1f}%")
    c2.metric("Completed", f"{completed_count}/{len(HABIT_KEYS)}")

    # High-impact motivation (As seen in your images)
    if score == 100:
        st.balloons()
        st.success("🔥 ABSOLUTE BEAST! You are part of the 1%. Keep the streak alive!")
    elif score >= 70:
        st.info("⚡ ELITE PERFORMANCE. Stay focused, finish strong.")
    elif score > 0:
        st.warning("📈 MOMENTUM IS BUILDING. Don't stop now.")
    else:
        st.error("⚠️ THE CLOCK IS TICKING. 8,760 hours in a year. How will you spend this one?")

# 6. Weekly Chart Section (Visualizing the "Growth Curve" from VideoCapture_20260512-185706_2.jpg)
st.divider()
st.subheader("📈 Productivity Analysis (Last 7 Days)")

if user_data:
    dates_list = sorted(list(user_data.keys()))[-7:]
    scores_list = []
    for d in dates_list:
        day_score = (sum(user_data[d].values()) / len(HABIT_KEYS)) * 100
        scores_list.append(day_score)

    df_stats = pd.DataFrame({"Date": dates_list, "Score %": scores_list})
    # Area chart with custom styling to match the image
    fig = px.area(df_stats, x="Date", y="Score %", template="plotly_dark",
                  color_discrete_sequence=['#10b981']) # Emerald Green
    fig.update_layout(yaxis_range=[0,105], margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig, use_container_width=True)

# 7. Monthly Grid (Mimicking VideoCapture_20260512-185622_4.jpg)
st.divider()
st.subheader("🗓️ Monthly Habit Grid")

if user_data:
    current_date = date.today()
    start_of_month = current_date.replace(day=1)
    
    # Generate the grid like the Spreadsheet in the images
    all_month_days = []
    for i in range(31):
        day = start_of_month + timedelta(days=i)
        if day.month == start_of_month.month:
            day_str = str(day)
            row = {"Date": day.strftime("%a %d")}
            if day_str in user_data:
                # Add checkmarks for each habit
                for h in HABIT_KEYS:
                    row[h] = "✅" if user_data[day_str][h] else "⬜"
            else:
                for h in HABIT_KEYS: row[h] = "-"
            all_month_days.append(row)
    
    # Display the grid as a clean table
    df_month = pd.DataFrame(all_month_days)
    st.dataframe(df_month, use_container_width=True, hide_index=True)

# Footer - Time is the most valuable asset
st.markdown("---")
st.center = st.markdown("<h4 style='text-align: center;'>526,000 minutes. Make them count.</h4>", unsafe_allow_html=True)