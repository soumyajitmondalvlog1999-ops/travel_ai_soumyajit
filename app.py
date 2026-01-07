import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

# ==========================================
# 1. CONFIGURATION & STYLING
# ==========================================
st.set_page_config(
    page_title="Wanderlust Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Background and UI Enhancements
def add_custom_css():
    st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?q=80&w=2070&auto=format&fit=crop");
        background-attachment: fixed;
        background-size: cover;
    }
    
    /* Content Container Styling to make text readable over background */
    .block-container {
        background-color: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-top: 2rem;
    }

    /* Headings */
    h1, h2, h3 {
        color: #2c3e50;
        font-family: 'Helvetica', sans-serif;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 1.5rem;
        color: #e67e22;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #f8f9fa;
    }
    </style>
    """, unsafe_allow_html=True)

add_custom_css()

# ==========================================
# 2. MOCK DATA & LOGIC ENGINE
# ==========================================

# Mock Database of Packages
PACKAGES = {
    "Goa Beach Retreat": {"type": "Relax", "base_cost": 15000, "days": 4, "restricted": False},
    "Manali Mountains": {"type": "Adventure", "base_cost": 12000, "days": 5, "restricted": False},
    "Ladakh Expedition": {"type": "Adventure", "base_cost": 25000, "days": 8, "restricted": True},
    "Kerala Backwaters": {"type": "Nature", "base_cost": 18000, "days": 6, "restricted": False},
    "Tawang Odyssey": {"type": "Adventure", "base_cost": 22000, "days": 7, "restricted": True},
}

# Helper to calculate costs based on preferences
def calculate_daily_cost(budget_level, base_cost, persons):
    # Multipliers for budget levels
    multipliers = {"Low Budget": 0.8, "Moderate": 1.2, "Costly (Luxury)": 2.0}
    m = multipliers.get(budget_level, 1.0)
    
    # Group discount logic (Group trips are cheaper)
    group_discount = 0.90 if persons > 2 else 1.0
    
    estimated_cost = (base_cost * m * group_discount) / persons
    return round(estimated_cost)

# ==========================================
# 3. SIDEBAR INTERFACE (FILTERS)
# ==========================================
st.sidebar.header("🛠️ Configure Your Trip")

# 9. Starting Point
origin = st.sidebar.text_input("From (City):", "Delhi")

# 1. Package Selection
plan_type = st.sidebar.radio("Trip Type:", ["Pre-defined Package", "Customize My Trip"])

selected_dest = ""
if plan_type == "Pre-defined Package":
    selected_dest = st.sidebar.selectbox("Choose Package:", list(PACKAGES.keys()))
    days = PACKAGES[selected_dest]['days']
else:
    selected_dest = st.sidebar.text_input("Enter Destination:", "Jaipur")
    days = st.sidebar.slider("Duration (Days):", 2, 15, 4)

# 2. Mode of Transport
transport_mode = st.sidebar.selectbox("Mode of Transport:", 
                                      ["Public Transport (Flight/Train/Bus)", "Private Vehicle (Car/Bike)"])

# 6. Number of Persons
num_people = st.sidebar.number_input("Number of Travelers:", min_value=1, value=2)

# 5. Total Budget
total_budget = st.sidebar.number_input("Total Trip Budget (INR):", min_value=5000, value=50000, step=1000)

# 7. Preferences
preference = st.sidebar.select_slider("Travel Style (Stay/Food):", 
                                      options=["Low Budget", "Moderate", "Costly (Luxury)"])

if st.sidebar.button("🚀 Generate Itinerary", type="primary"):
    
    # ==========================================
    # 4. MAIN APPLICATION LOGIC
    # ==========================================
    
    # Header Section
    st.title(f"🌍 Trip to {selected_dest}")
    st.markdown(f"**Origin:** {origin} | **Travelers:** {num_people} | **Style:** {preference}")
    
    col1, col2, col3 = st.columns(3)
    
    # Logic for Cost Calculation
    base = PACKAGES.get(selected_dest, {"base_cost": 10000})["base_cost"] if plan_type == "Pre-defined Package" else 8000 * days
    daily_cost = calculate_daily_cost(preference, base, num_people)
    total_est_cost = daily_cost * days * num_people
    
    with col1:
        st.metric("Estimated Cost per Person", f"₹{daily_cost}/day")
    with col2:
        st.metric("Total Trip Cost", f"₹{total_est_cost}")
        if total_est_cost > total_budget:
            st.error("⚠️ Over Budget")
        else:
            st.success("✅ Within Budget")
    with col3:
        st.metric("Duration", f"{days} Days")

    st.markdown("---")

    # 10. Permit Check (Solo + Private Vehicle + Restricted Area)
    is_restricted = PACKAGES.get(selected_dest, {}).get("restricted", False)
    
    if is_restricted and num_people == 1 and "Private" in transport_mode:
        st.warning(f"""
        🚨 **PERMIT ALERT:** Since you are travelling **SOLO** to **{selected_dest}** on a personal vehicle, 
        you strictly require an Inner Line Permit (ILP) or Protected Area Permit. 
        Please arrange this at the {origin} DM office or online before departure.
        """)

    # Itinerary Layout
    st.subheader(f"📅 Your {days}-Day Itinerary")

    # 3 & 4. Transport Logic branching
    if "Public" in transport_mode:
        st.info(f"✈️ **Transport Plan:** Flight/Train suggested from {origin} to nearest airport/station.")
    else:
        st.info(f"🏍️ **Transport Plan:** Road trip route generated. Stops included for overnight rest.")

    # Generating Day-by-Day Plan
    for day in range(1, days + 1):
        with st.expander(f"Day {day}: {selected_dest} Exploration", expanded=True if day==1 else False):
            
            c1, c2 = st.columns([1, 2])
            
            with c1:
                # 8. Recommendations (Hotels/Restaurants)
                st.markdown("**🏨 Stay Recommendation:**")
                if preference == "Costly (Luxury)":
                    st.write(f"The Grand {selected_dest} Resort (5 Star)")
                elif preference == "Moderate":
                    st.write(f"Hotel {selected_dest} View (3 Star)")
                else:
                    st.write(f"Backpacker Hostel {selected_dest}")
                
                st.markdown("**🍽️ Food:**")
                st.write("Local Delicacies at City Center")

            with c2:
                st.markdown("**📍 Activity Schedule:**")
                
                # Logic for Private vs Public details in itinerary
                if "Private" in transport_mode and day == 1:
                    st.write(f"- 06:00 AM: Start Bike/Car ride from {origin}.")
                    st.write(f"- 01:00 PM: Pit stop for lunch at highway Dhaba.")
                    st.write(f"- 06:00 PM: Reach intermediate stop for overnight stay.")
                elif "Public" in transport_mode and day == 1:
                    st.write(f"- 09:00 AM: Catch Flight/Train from {origin}.")
                    st.write(f"- 02:00 PM: Airport Transfer to Hotel.")
                else:
                    # Generic activities for subsequent days
                    activities = [
                        "Visit the main viewpoint.", "Local market shopping.", 
                        "Adventure sports activity.", "Cultural museum visit.", 
                        "Relaxation by the view."
                    ]
                    st.write(f"- 10:00 AM: {random.choice(activities)}")
                    st.write(f"- 02:00 PM: Lunch at recommended cafe.")
                    st.write(f"- 05:00 PM: Sunset view and evening tea.")

    st.success("Trip generated successfully! Contact our agent to book this package.")

else:
    # Landing Page State
    st.markdown("### 👋 Welcome to Wanderlust AI Planner")
    st.markdown("Use the sidebar on the left to plan your dream vacation!")
    
    # Placeholder images for attractiveness
    row1_1, row1_2 = st.columns(2)
    with row1_1:
        st.image("https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800", caption="Beaches")
    with row1_2:
        st.image("https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800", caption="Mountains")