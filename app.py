import streamlit as st
import pandas as pd
import json
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="TravelEase - Tour & Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-image: linear-gradient(rgba(255,255,255,0.9), rgba(255,255,255,0.9)), 
                          url('https://images.unsplash.com/photo-1488646953014-85cb44e25828?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80');
        background-size: cover;
        background-attachment: fixed;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.95);
        border-right: 2px solid #4CAF50;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Card styling */
    .travel-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #4CAF50;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        border-radius: 25px;
        font-weight: bold;
    }
    
    /* Price tag */
    .price-tag {
        background: #FFD700;
        color: #333;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    
    /* Itinerary step */
    .itinerary-step {
        background: #f8f9fa;
        border-left: 4px solid #007bff;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0 5px 5px 0;
    }
</style>
""", unsafe_allow_html=True)

# Sample data for packages
PRE_DEFINED_PACKAGES = {
    "Beach Paradise": {
        "description": "7 days of sun, sand, and sea",
        "destinations": ["Goa", "Gokarna", "Varkala"],
        "duration": "7 days",
        "price_range": "₹25,000 - ₹40,000",
        "image": "🏖️",
        "category": "Relaxation"
    },
    "Himalayan Adventure": {
        "description": "10 days of mountain trekking",
        "destinations": ["Manali", "Leh", "Spiti Valley"],
        "duration": "10 days",
        "price_range": "₹35,000 - ₹55,000",
        "image": "🏔️",
        "category": "Adventure"
    },
    "Cultural Heritage": {
        "description": "Explore historical sites",
        "destinations": ["Delhi", "Agra", "Jaipur", "Varanasi"],
        "duration": "12 days",
        "price_range": "₹30,000 - ₹50,000",
        "image": "🕌",
        "category": "Cultural"
    },
    "Wildlife Safari": {
        "description": "Jungle adventures",
        "destinations": ["Ranthambore", "Bandhavgarh", "Kaziranga"],
        "duration": "8 days",
        "price_range": "₹40,000 - ₹60,000",
        "image": "🐘",
        "category": "Wildlife"
    },
    "Spiritual Retreat": {
        "description": "Yoga and meditation journey",
        "destinations": ["Rishikesh", "Dharamshala", "Varanasi"],
        "duration": "9 days",
        "price_range": "₹20,000 - ₹35,000",
        "image": "🕉️",
        "category": "Spiritual"
    }
}

# Sample transport options
TRANSPORT_OPTIONS = {
    "flight": {"icon": "✈️", "cost": "High", "speed": "Fast"},
    "train": {"icon": "🚆", "cost": "Medium", "speed": "Moderate"},
    "bus": {"icon": "🚌", "cost": "Low", "speed": "Slow"},
    "car": {"icon": "🚗", "cost": "Medium", "speed": "Flexible"},
    "bike": {"icon": "🏍️", "cost": "Low", "speed": "Flexible"}
}

# Sample hotels and restaurants
ACCOMMODATIONS = {
    "costly": [
        {"name": "Taj Hotel", "type": "5-Star Hotel", "price": "₹8,000-12,000/night", "rating": "⭐⭐⭐⭐⭐"},
        {"name": "Oberoi Resort", "type": "Luxury Resort", "price": "₹10,000-15,000/night", "rating": "⭐⭐⭐⭐⭐"}
    ],
    "moderate": [
        {"name": "Ibis Hotel", "type": "3-Star Hotel", "price": "₹3,000-5,000/night", "rating": "⭐⭐⭐"},
        {"name": "Lemon Tree", "type": "Business Hotel", "price": "₹4,000-6,000/night", "rating": "⭐⭐⭐⭐"}
    ],
    "low": [
        {"name": "OYO Rooms", "type": "Budget Hotel", "price": "₹1,000-2,000/night", "rating": "⭐⭐"},
        {"name": "Zostel", "type": "Hostel", "price": "₹500-1,000/night", "rating": "⭐⭐⭐"}
    ]
}

def main():
    # Sidebar - Navigation and filters
    with st.sidebar:
        st.markdown("<h2 style='color: #4CAF50;'>🚀 TravelEase</h2>", unsafe_allow_html=True)
        st.markdown("---")
        
        # Sidebar navigation
        page = st.radio(
            "Navigation",
            ["🏠 Home", "📦 Pre-defined Packages", "🎨 Customize Trip", "📋 My Itinerary", "⚙️ Settings"],
            index=0
        )
        
        st.markdown("---")
        
        # Quick filters in sidebar
        st.markdown("### 🔍 Quick Filters")
        
        budget_filter = st.slider(
            "Budget Range (₹)",
            min_value=10000, max_value=100000, value=(20000, 50000), step=5000
        )
        
        duration_filter = st.select_slider(
            "Trip Duration",
            options=["3-5 days", "6-8 days", "9-12 days", "13+ days"]
        )
        
        travel_style = st.multiselect(
            "Travel Style",
            ["Adventure", "Relaxation", "Cultural", "Wildlife", "Spiritual", "Foodie"]
        )
        
        group_size = st.selectbox(
            "👥 Group Size",
            ["Solo", "Couple", "Family (3-4)", "Group (5-8)", "Large Group (9+)"]
        )
        
        st.markdown("---")
        
        # Preferences
        st.markdown("### ⚙️ Preferences")
        food_pref = st.selectbox(
            "🍽️ Food Preference",
            ["Any", "Vegetarian", "Non-Vegetarian", "Vegan", "Jain"]
        )
        
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: #666; font-size: 0.9em;'>
            Need help? 📞 1800-123-4567<br>
            ✉️ support@travelease.com
        </div>
        """, unsafe_allow_html=True)

    # Main content area
    if page == "🏠 Home":
        show_homepage()
    elif page == "📦 Pre-defined Packages":
        show_predefined_packages(budget_filter, duration_filter, travel_style)
    elif page == "🎨 Customize Trip":
        show_custom_trip()
    elif page == "📋 My Itinerary":
        show_itinerary()
    elif page == "⚙️ Settings":
        show_settings()

def show_homepage():
    # Header
    st.markdown("""
    <div class='main-header'>
        <h1>🌟 Welcome to TravelEase 🌟</h1>
        <h3>Your Personal Tour & Travel Planner</h3>
        <p>Plan your perfect getaway with our intelligent itinerary generator</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick start section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style='text-align: center; padding: 1rem;'>
            <div style='font-size: 3rem;'>📦</div>
            <h3>Pre-defined Packages</h3>
            <p>Choose from our curated travel packages</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Browse Packages", key="packages_btn"):
            st.session_state.page = "📦 Pre-defined Packages"
    
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 1rem;'>
            <div style='font-size: 3rem;'>🎨</div>
            <h3>Customize Your Trip</h3>
            <p>Create your own personalized itinerary</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Planning", key="custom_btn"):
            st.session_state.page = "🎨 Customize Trip"
    
    with col3:
        st.markdown("""
        <div style='text-align: center; padding: 1rem;'>
            <div style='font-size: 3rem;'>📋</div>
            <h3>View Itinerary</h3>
            <p>Check your planned trip details</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("View My Plan", key="itinerary_btn"):
            st.session_state.page = "📋 My Itinerary"
    
    st.markdown("---")
    
    # Features showcase
    st.markdown("<h2 style='text-align: center;'>✨ Key Features ✨</h2>", unsafe_allow_html=True)
    
    features = st.columns(4)
    feature_data = [
        ("🚗", "Multiple Transport Options", "Choose between public & private transport"),
        ("💰", "Budget Management", "Plan according to your budget"),
        ("🏨", "Accommodation Booking", "Hotels, homestays & more"),
        ("🍽️", "Food Recommendations", "Restaurants matching your preferences")
    ]
    
    for idx, (icon, title, desc) in enumerate(feature_data):
        with features[idx]:
            st.markdown(f"""
            <div style='text-align: center; padding: 1rem; background: white; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);'>
                <div style='font-size: 2.5rem;'>{icon}</div>
                <h4>{title}</h4>
                <p style='color: #666;'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

def show_predefined_packages(budget_filter, duration_filter, travel_style):
    st.markdown("<h1 style='color: #4CAF50;'>📦 Pre-defined Travel Packages</h1>", unsafe_allow_html=True)
    st.markdown("Choose from our handpicked travel packages or customize them")
    
    # Package filter
    col1, col2 = st.columns(2)
    with col1:
        selected_category = st.selectbox(
            "Filter by Category",
            ["All", "Adventure", "Relaxation", "Cultural", "Wildlife", "Spiritual"]
        )
    
    # Display packages
    for package_name, package_details in PRE_DEFINED_PACKAGES.items():
        if selected_category != "All" and package_details["category"] != selected_category:
            continue
        
        with st.expander(f"{package_details['image']} **{package_name}** - {package_details['duration']}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**Description:** {package_details['description']}")
                st.markdown(f"**Destinations:** {', '.join(package_details['destinations'])}")
                st.markdown(f"**Category:** {package_details['category']}")
                
                # Price range
                st.markdown(f"**Price Range:** <span class='price-tag'>{package_details['price_range']}</span>", 
                          unsafe_allow_html=True)
            
            with col2:
                if st.button(f"Select Package", key=f"select_{package_name}"):
                    st.session_state.selected_package = package_name
                    st.success(f"✅ Selected {package_name} package!")
                    
                if st.button(f"Customize", key=f"customize_{package_name}"):
                    st.session_state.page = "🎨 Customize Trip"
                    st.session_state.selected_package = package_name

def show_custom_trip():
    st.markdown("<h1 style='color: #4CAF50;'>🎨 Customize Your Trip</h1>", unsafe_allow_html=True)
    
    # Initialize session state for itinerary
    if 'itinerary' not in st.session_state:
        st.session_state.itinerary = {}
    
    # Step 1: Starting Point
    st.markdown("### Step 1: 🗺️ Starting Point")
    start_location = st.text_input("Enter your starting city/location:", placeholder="e.g., Mumbai, Delhi, Bangalore")
    
    if start_location:
        # Step 2: Package or Custom
        st.markdown("### Step 2: 📦 Choose Your Style")
        package_type = st.radio(
            "Select trip type:",
            ["Use Pre-defined Package", "Create Fully Custom Trip"],
            horizontal=True
        )
        
        # Step 3: Basic Information
        st.markdown("### Step 3: 📝 Trip Details")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            num_people = st.number_input("👥 Number of people:", min_value=1, max_value=20, value=2)
        
        with col2:
            total_budget = st.number_input("💰 Total Budget (₹):", min_value=5000, max_value=500000, value=50000, step=5000)
        
        with col3:
            trip_days = st.number_input("📅 Number of days:", min_value=1, max_value=30, value=7)
        
        # Step 4: Transportation Mode
        st.markdown("### Step 4: 🚗 Transportation Mode")
        transport_mode = st.radio(
            "Select preferred mode of transport:",
            ["Public Transport (Flight/Train/Bus)", "Private Vehicle (Car/Bike)"],
            horizontal=True
        )
        
        if transport_mode == "Public Transport (Flight/Train/Bus)":
            st.info("ℹ️ We'll provide itinerary with public transport options")
            # Show transport preferences
            transport_prefs = st.multiselect(
                "Preferred public transport types:",
                ["Flight ✈️", "Train 🚆", "Bus 🚌"],
                default=["Flight ✈️", "Train 🚆"]
            )
        else:
            st.info("ℹ️ We'll provide itinerary with overnight stay recommendations")
            vehicle_type = st.selectbox("Vehicle type:", ["Car 🚗", "Bike 🏍️", "SUV 🚙"])
            if num_people == 1:
                st.warning("⚠️ Solo traveler: Permits may be required for certain destinations")
        
        # Step 5: Preferences
        st.markdown("### Step 5: ⚙️ Travel Preferences")
        
        pref_col1, pref_col2, pref_col3 = st.columns(3)
        
        with pref_col1:
            accommodation_pref = st.select_slider(
                "🏨 Accommodation",
                options=["Low Budget", "Moderate", "Costly"]
            )
        
        with pref_col2:
            food_pref = st.select_slider(
                "🍽️ Food",
                options=["Low Budget", "Moderate", "Costly"]
            )
        
        with pref_col3:
            activities_pref = st.select_slider(
                "🎯 Activities",
                options=["Low Budget", "Moderate", "Costly"]
            )
        
        # Step 6: Destination Input
        st.markdown("### Step 6: 🎯 Destinations")
        destinations = st.text_area(
            "Enter your desired destinations (comma-separated):",
            placeholder="e.g., Goa, Mumbai, Kerala, Rajasthan"
        )
        
        # Step 7: Generate Itinerary
        st.markdown("### Step 7: 🚀 Generate Itinerary")
        
        if st.button("✨ Generate My Travel Plan", type="primary", use_container_width=True):
            if destinations:
                # Generate itinerary based on inputs
                itinerary = generate_itinerary(
                    start_location=start_location,
                    destinations=[d.strip() for d in destinations.split(',')],
                    num_people=num_people,
                    total_budget=total_budget,
                    trip_days=trip_days,
                    transport_mode=transport_mode,
                    accommodation_pref=accommodation_pref,
                    food_pref=food_pref,
                    activities_pref=activities_pref
                )
                
                st.session_state.itinerary = itinerary
                st.success("🎉 Your itinerary has been generated successfully!")
                st.balloons()
                
                # Show preview
                with st.expander("📋 Preview Itinerary", expanded=True):
                    display_itinerary_preview(itinerary)
                
                # Option to save itinerary
                if st.button("💾 Save Itinerary"):
                    save_itinerary(itinerary)
            else:
                st.error("Please enter at least one destination")

def generate_itinerary(**kwargs):
    """Generate a sample itinerary based on user inputs"""
    destinations = kwargs.get('destinations', [])
    num_days = kwargs.get('trip_days', 7)
    
    # Calculate per day budget
    per_day_budget = kwargs.get('total_budget', 50000) / num_days
    
    # Generate day-by-day plan
    itinerary_days = []
    for day in range(1, num_days + 1):
        if day <= len(destinations):
            location = destinations[min(day-1, len(destinations)-1)]
        else:
            location = destinations[-1]  # Repeat last destination
        
        day_plan = {
            "day": day,
            "location": location,
            "activities": [
                f"Morning: Explore {location} attractions",
                f"Afternoon: Local cuisine experience",
                f"Evening: Cultural activities"
            ],
            "accommodation": random.choice(ACCOMMODATIONS[kwargs.get('accommodation_pref', 'moderate').lower().split()[0]])["name"],
            "food_recommendation": f"{kwargs.get('food_pref', 'Moderate')} budget restaurants",
            "estimated_cost": f"₹{int(per_day_budget * 0.7)}-₹{int(per_day_budget * 1.3)}"
        }
        itinerary_days.append(day_plan)
    
    itinerary = {
        "basic_info": kwargs,
        "days": itinerary_days,
        "total_estimated_cost": f"₹{int(kwargs.get('total_budget', 50000) * 0.8)}-₹{int(kwargs.get('total_budget', 50000) * 1.2)}",
        "recommendations": {
            "hotels": random.sample(ACCOMMODATIONS[kwargs.get('accommodation_pref', 'moderate').lower().split()[0]], 2),
            "transport_tips": get_transport_tips(kwargs.get('transport_mode')),
            "permits_required": ["Inner Line Permit"] if kwargs.get('num_people', 2) == 1 and kwargs.get('transport_mode', '').find('Private') != -1 else []
        },
        "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    return itinerary

def get_transport_tips(transport_mode):
    """Get transport-specific tips"""
    if "Public" in transport_mode:
        return [
            "Book flights/trains in advance for best prices",
            "Consider overnight trains to save accommodation costs",
            "Use local buses for short distances"
        ]
    else:
        return [
            "Plan fuel stops every 300km",
            "Carry vehicle documents and insurance",
            "Check road conditions before travel"
        ]

def display_itinerary_preview(itinerary):
    """Display itinerary in a nice format"""
    basic_info = itinerary['basic_info']
    
    st.markdown(f"""
    <div class='travel-card'>
        <h3>📊 Trip Summary</h3>
        <p><strong>Starting Point:</strong> {basic_info.get('start_location', 'Unknown')}</p>
        <p><strong>Duration:</strong> {basic_info.get('trip_days', 7)} days</p>
        <p><strong>Group Size:</strong> {basic_info.get('num_people', 2)} people</p>
        <p><strong>Budget:</strong> ₹{basic_info.get('total_budget', 50000):,}</p>
        <p><strong>Transport:</strong> {basic_info.get('transport_mode', 'Not specified')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📅 Day-by-Day Plan")
    for day_plan in itinerary['days']:
        with st.expander(f"Day {day_plan['day']}: {day_plan['location']} - Estimated: {day_plan['estimated_cost']}"):
            st.markdown("**Activities:**")
            for activity in day_plan['activities']:
                st.markdown(f"- {activity}")
            
            st.markdown(f"**🏨 Accommodation:** {day_plan['accommodation']}")
            st.markdown(f"**🍽️ Food:** {day_plan['food_recommendation']}")
    
    # Recommendations
    st.markdown("### 💡 Recommendations")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Recommended Hotels:**")
        for hotel in itinerary['recommendations']['hotels']:
            st.markdown(f"- {hotel['name']} ({hotel['rating']}) - {hotel['price']}")
    
    with col2:
        st.markdown("**Transport Tips:**")
        for tip in itinerary['recommendations']['transport_tips']:
            st.markdown(f"- {tip}")
    
    # Permits information
    if itinerary['recommendations']['permits_required']:
        st.warning("**⚠️ Permits Required:**")
        for permit in itinerary['recommendations']['permits_required']:
            st.markdown(f"- {permit}")

def save_itinerary(itinerary):
    """Save itinerary to session state and show success message"""
    st.session_state.saved_itineraries = st.session_state.get('saved_itineraries', [])
    st.session_state.saved_itineraries.append(itinerary)
    st.success("✅ Itinerary saved successfully!")
    
    # Option to download as JSON
    itinerary_json = json.dumps(itinerary, indent=2)
    st.download_button(
        label="📥 Download Itinerary (JSON)",
        data=itinerary_json,
        file_name=f"itinerary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

def show_itinerary():
    st.markdown("<h1 style='color: #4CAF50;'>📋 My Travel Itinerary</h1>", unsafe_allow_html=True)
    
    if 'itinerary' in st.session_state and st.session_state.itinerary:
        display_itinerary_preview(st.session_state.itinerary)
        
        # Additional actions
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🖨️ Print Itinerary"):
                st.info("Print functionality would be implemented in production")
        
        with col2:
            if st.button("📧 Email Itinerary"):
                st.info("Email functionality would be implemented in production")
        
        with col3:
            if st.button("🔄 Generate New"):
                st.session_state.itinerary = {}
                st.rerun()
    else:
        st.info("No itinerary generated yet. Please create one in the 'Customize Trip' section.")
        if st.button("🎨 Create New Itinerary"):
            st.session_state.page = "🎨 Customize Trip"
            st.rerun()

def show_settings():
    st.markdown("<h1 style='color: #4CAF50;'>⚙️ Settings</h1>", unsafe_allow_html=True)
    
    st.markdown("### 👤 User Preferences")
    
    # Theme settings
    theme = st.selectbox(
        "Application Theme",
        ["Light Mode", "Dark Mode", "Auto"]
    )
    
    # Notification preferences
    st.markdown("### 🔔 Notifications")
    email_notifications = st.checkbox("Email notifications", value=True)
    sms_notifications = st.checkbox("SMS alerts", value=False)
    push_notifications = st.checkbox("Push notifications", value=True)
    
    # Currency settings
    st.markdown("### 💱 Currency")
    currency = st.selectbox(
        "Preferred Currency",
        ["Indian Rupee (₹)", "US Dollar ($)", "Euro (€)", "Pound Sterling (£)"]
    )
    
    # Language settings
    language = st.selectbox(
        "Language",
        ["English", "Hindi", "Spanish", "French", "German"]
    )
    
    # Save settings
    if st.button("💾 Save Settings", type="primary"):
        st.success("Settings saved successfully!")
    
    st.markdown("---")
    st.markdown("### 🗑️ Data Management")
    
    if st.button("Clear All Data", type="secondary"):
        st.session_state.clear()
        st.success("All data cleared!")

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = "🏠 Home"

if __name__ == "__main__":
    main()
