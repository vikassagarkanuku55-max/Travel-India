
import streamlit as st
import database
import pandas as pd
import re
from datetime import date

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Travel India | Explore Incredible India",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# DESTINATION DATABASE
# --------------------------------------------------

DESTINATIONS = [
    {
        "name": "Araku Valley", "state": "Andhra Pradesh",
        "category": "Hill Station", "region": "South India",
        "price": 5500, "emoji": "🌄",
        "image": "https://www.trawell.in/admin/images/upload/386776226Araku-Coffee-Plantations.jpg",
        "description": "Explore green valleys, coffee plantations and beautiful waterfalls.",
        "places": ["Borra Caves", "Katiki Waterfalls", "Tribal Museum", "Coffee Museum"]
    },
    {
        "name": "Tirupati", "state": "Andhra Pradesh",
        "category": "Spiritual", "region": "South India",
        "price": 4500, "emoji": "🙏",
        "image": "https://upload.wikimedia.org/wikipedia/commons/d/d9/Tirumala_Venkateswara_temple_entrance_09062015.JPG",
        "description": "Experience one of India's most important pilgrimage destinations.",
        "places": ["Tirumala Temple", "Sri Kapileswara Temple", "Padmavathi Temple", "Chandragiri Fort"]
    },
    {
        "name": "Visakhapatnam", "state": "Andhra Pradesh",
        "category": "Beach", "region": "South India",
        "price": 5000, "emoji": "🏖️",
        "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=900&q=85",
        "description": "Discover scenic beaches, hills and coastal attractions.",
        "places": ["RK Beach", "Kailasagiri", "Yarada Beach", "Submarine Museum"]
    },
    {
        "name": "Hampi", "state": "Karnataka",
        "category": "Historical", "region": "South India",
        "price": 7000, "emoji": "🏛️",
        "image": "https://media.openthemagazine.com/openthemagazine/2026-01-22/r4n4bki4/Desolation.jpg?auto=format%2Ccompress%26dpr=1.0%26fit=cover%26format=webp%26h=675%26q=90%26w=1200",
        "description": "Explore the magnificent ruins of the Vijayanagara Empire.",
        "places": ["Stone Chariot", "Virupaksha Temple", "Lotus Mahal", "Vittala Temple"]
    },
    {
        "name": "Coorg", "state": "Karnataka",
        "category": "Nature", "region": "South India",
        "price": 8000, "emoji": "🌿",
        "image": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=900&q=85",
        "description": "Relax among coffee plantations, forests and misty mountains.",
        "places": ["Abbey Falls", "Raja's Seat", "Dubare Elephant Camp", "Talakaveri"]
    },
    {
        "name": "Mysuru", "state": "Karnataka",
        "category": "Royal Heritage", "region": "South India",
        "price": 6000, "emoji": "👑",
        "image": "https://www.visittnt.com/blog/wp-content/uploads/2019/10/mysore.jpg",
        "description": "Experience royal palaces, gardens and cultural heritage.",
        "places": ["Mysore Palace", "Chamundi Hills", "Brindavan Gardens", "St. Philomena's Church"]
    },
    {
        "name": "Gokarna", "state": "Karnataka",
        "category": "Beach", "region": "South India",
        "price": 7500, "emoji": "🌊",
        "image": "https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=900&q=85",
        "description": "Enjoy peaceful beaches and beautiful coastal scenery.",
        "places": ["Om Beach", "Kudle Beach", "Half Moon Beach", "Mahabaleshwar Temple"]
    },
    {
        "name": "Madurai", "state": "Tamil Nadu",
        "category": "Spiritual", "region": "South India",
        "price": 5500, "emoji": "🛕",
        "image": "https://images.trvl-media.com/place/6104746/9408fbf0-e48c-49bf-afb7-f48b2e66075a.jpg",
        "description": "Discover ancient temples and Tamil cultural heritage.",
        "places": ["Meenakshi Amman Temple", "Thirumalai Nayakkar Palace", "Gandhi Memorial Museum"]
    },
    {
        "name": "Kodaikanal", "state": "Tamil Nadu",
        "category": "Hill Station", "region": "South India",
        "price": 7000, "emoji": "⛰️",
        "image": "https://images.unsplash.com/photo-1472396961693-142e6e269027?auto=format&fit=crop&w=900&q=85",
        "description": "Enjoy cool weather, lakes, valleys and scenic viewpoints.",
        "places": ["Kodaikanal Lake", "Coaker's Walk", "Pillar Rocks", "Silver Cascade Falls"]
    },
    {
        "name": "Rameswaram", "state": "Tamil Nadu",
        "category": "Spiritual", "region": "South India",
        "price": 6500, "emoji": "🙏",
        "image": "https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=900&q=85",
        "description": "Visit sacred temples and beautiful coastal landmarks.",
        "places": ["Ramanathaswamy Temple", "Pamban Bridge", "Dhanushkodi", "APJ Abdul Kalam Memorial"]
    },
    {
        "name": "Munnar", "state": "Kerala",
        "category": "Nature", "region": "South India",
        "price": 8500, "emoji": "🍃",
        "image": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=900&q=85",
        "description": "Experience tea gardens, mountain views and refreshing nature.",
        "places": ["Eravikulam National Park", "Mattupetty Dam", "Tea Museum", "Top Station"]
    },
    {
        "name": "Wayanad", "state": "Kerala",
        "category": "Adventure", "region": "South India",
        "price": 7500, "emoji": "🌳",
        "image": "https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=900&q=85",
        "description": "Explore forests, waterfalls, lakes and mountain trails.",
        "places": ["Edakkal Caves", "Banasura Sagar Dam", "Pookode Lake", "Soochipara Falls"]
    },
    {
        "name": "Ooty", "state": "Tamil Nadu",
        "category": "Hill Station", "region": "South India",
        "price": 6500, "emoji": "🚂",
        "image": "https://c.ndtvimg.com/2025-08/dpgcl4v4_train_625x300_01_August_25.jpg",
        "description": "Discover the Nilgiri hills, gardens and mountain railway.",
        "places": ["Ooty Lake", "Botanical Garden", "Doddabetta Peak", "Nilgiri Mountain Railway"]
    },
    {
        "name": "Alleppey", "state": "Kerala",
        "category": "Backwaters", "region": "South India",
        "price": 8000, "emoji": "🚤",
        "image": "https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?auto=format&fit=crop&w=900&q=85",
        "description": "Enjoy Kerala backwaters and traditional houseboat experiences.",
        "places": ["Houseboat Cruises", "Marari Beach", "Alappuzha Lighthouse", "Pathiramanal Island"]
    },
    {
        "name": "Goa", "state": "Goa",
        "category": "Beach", "region": "West India",
        "price": 8000, "emoji": "🏝️",
        "image": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?auto=format&fit=crop&w=900&q=85",
        "description": "Enjoy golden beaches, coastal scenery and vibrant culture.",
        "places": ["Baga Beach", "Calangute Beach", "Fort Aguada", "Dudhsagar Falls"]
    },
    {
        "name": "Jaipur", "state": "Rajasthan",
        "category": "Historical", "region": "North India",
        "price": 7000, "emoji": "🏰",
        "image": "https://static.toiimg.com/img/110183308/Master.jpg",
        "description": "Discover royal architecture, colourful markets and forts.",
        "places": ["Hawa Mahal", "Amber Fort", "City Palace", "Jantar Mantar"]
    },
    {
        "name": "Manali", "state": "Himachal Pradesh",
        "category": "Adventure", "region": "North India",
        "price": 9000, "emoji": "🏔️",
        "image": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?auto=format&fit=crop&w=900&q=85",
        "description": "Experience Himalayan landscapes and mountain adventures.",
        "places": ["Solang Valley", "Rohtang Pass", "Hadimba Temple", "Atal Tunnel"]
    },
    {
        "name": "Ladakh", "state": "Ladakh",
        "category": "Adventure", "region": "North India",
        "price": 15000, "emoji": "🏞️",
        "image": "https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=900&q=85",
        "description": "Explore dramatic mountains, lakes and monasteries.",
        "places": ["Pangong Lake", "Nubra Valley", "Magnetic Hill", "Thiksey Monastery"]
    },
    {
        "name": "Agra", "state": "Uttar Pradesh",
        "category": "Historical", "region": "North India",
        "price": 5500, "emoji": "🕌",
        "image": "https://content.skyscnr.com/m/0b378d040685ebb0/original/india-taj-mahal-159371791.jpg?crop=1048px%3A699px&quality=100",
        "description": "Visit iconic Mughal monuments and historic landmarks.",
        "places": ["Taj Mahal", "Agra Fort", "Fatehpur Sikri", "Mehtab Bagh"]
    },
    {
        "name": "Udaipur", "state": "Rajasthan",
        "category": "Royal Heritage", "region": "West India",
        "price": 8500, "emoji": "👑",
        "image": "https://ca-times.brightspotcdn.com/dims4/default/425a7dd/2147483647/strip/true/crop/1200x900%2B0%2B0/resize/1200x900%21/quality/75/?url=https%3A%2F%2Fcalifornia-times-brightspot.s3.amazonaws.com%2F01%2Fc3%2F9607d3f74accbaf710700caea225%2Ftaj-lake-palace.jpg",
        "description": "Enjoy romantic lakes, royal palaces and heritage streets.",
        "places": ["City Palace", "Lake Pichola", "Jag Mandir", "Sajjangarh Palace"]
    },
    {
        "name": "Rishikesh", "state": "Uttarakhand",
        "category": "Adventure", "region": "North India",
        "price": 7500, "emoji": "🧗",
        "image": "https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=900&q=85",
        "description": "Discover river adventures, yoga and Himalayan foothills.",
        "places": ["Lakshman Jhula area", "Triveni Ghat", "Beatles Ashram", "Neer Garh Waterfall"]
    },
    {
        "name": "Andaman", "state": "Andaman and Nicobar Islands",
        "category": "Island", "region": "Islands",
        "price": 18000, "emoji": "🐠",
        "image": "https://taj-exotica-resort-spa-andamans-havelock-island.o-hotel.in/data/Photos/OriginalPhoto/15570/1557098/1557098401/Taj-Exotica-Resort-Spa-Andamans-Radhanagar-beach-Beach.JPEG",
        "description": "Experience tropical islands, beaches and marine adventures.",
        "places": ["Radhanagar Beach", "Cellular Jail", "Ross Island", "Elephant Beach"]
    },
    {
        "name": "Varanasi", "state": "Uttar Pradesh",
        "category": "Cultural", "region": "North India",
        "price": 6000, "emoji": "🪔",
        "image": "https://cdn.getyourguide.com/image/format%3Dauto%2Cfit%3Dcrop%2Cgravity%3Dauto%2Cquality%3D60%2Cwidth%3D400%2Cheight%3D265%2Cdpr%3D2/tour_img/68ce7208c3392a2be6c7b7b9b1bd97c16dafebbccfe83cd2c477f0ff21dc7104.jpg",
        "description": "Experience India's ancient spiritual and cultural traditions.",
        "places": ["Dashashwamedh Ghat", "Kashi Vishwanath Temple", "Sarnath", "Assi Ghat"]
    },
    {
        "name": "Mumbai", "state": "Maharashtra",
        "category": "City Experience", "region": "West India",
        "price": 7500, "emoji": "🌆",
        "image": "https://images.unsplash.com/photo-1570168007204-dfb528c6958f?auto=format&fit=crop&w=900&q=85",
        "description": "Explore India's energetic city, coastline and famous landmarks.",
        "places": ["Gateway of India", "Marine Drive", "Elephanta Caves", "Juhu Beach"]
    }
]

# Extra attractions for future expansion
EXTRA_DESTINATIONS = [
    ("Horsley Hills", "Andhra Pradesh"),
    ("Lepakshi", "Andhra Pradesh"),
    ("Srisailam", "Andhra Pradesh"),
    ("Pondicherry", "Puducherry"),
    ("Chikmagalur", "Karnataka"),
    ("Kanyakumari", "Tamil Nadu"),
    ("Thekkady", "Kerala"),
    ("Shillong", "Meghalaya")
]

# --------------------------------------------------
# PREMIUM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #080F1D;
    color: #F5F1E8;
}

header[data-testid="stHeader"] {
    background: rgba(8,15,29,0.95);
}

.block-container {
    padding-top: 1.3rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #F6EBD1 !important;
}

p, label, span, div {
    color: inherit;
}

.gold-text {
    color: #D8B46A;
}

.eyebrow {
    color: #D8B46A;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-size: 12px;
    font-weight: 700;
}

.hero {
    min-height: 440px;
    padding: 65px 55px;
    border-radius: 22px;
    background:
      linear-gradient(90deg, rgba(5,12,25,0.96), rgba(5,12,25,0.60), rgba(5,12,25,0.15)),
      url('https://cdn.getyourguide.com/image/format%3Dauto%2Cfit%3Dcrop%2Cgravity%3Dauto%2Cquality%3D60%2Cwidth%3D400%2Cheight%3D265%2Cdpr%3D2/tour_img/68ce7208c3392a2be6c7b7b9b1bd97c16dafebbccfe83cd2c477f0ff21dc7104.jpg');
    background-position: center;
    background-size: cover;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border: 1px solid rgba(216,180,106,0.3);
}

.hero h1 {
    font-size: clamp(38px, 5vw, 65px) !important;
    line-height: 1.1;
    max-width: 700px;
    margin: 12px 0;
}

.hero p {
    color: #E5E0D7;
    font-size: 17px;
    max-width: 570px;
}

.destination-card {
    background: #111C2E;
    border: 1px solid rgba(216,180,106,0.18);
    border-radius: 15px;
    padding: 12px;
    height: 100%;
}

.destination-card img {
    width: 100%;
    height: 190px;
    object-fit: cover;
    border-radius: 10px;
}

.destination-card h3 {
    font-size: 21px;
    margin: 12px 0 4px;
}

.destination-card p {
    color: #B7C0CE;
    font-size: 13px;
}

.price {
    color: #E0BD77;
    font-weight: 700;
    font-size: 17px;
}

.info-panel {
    background: #111C2E;
    border: 1px solid rgba(216,180,106,0.25);
    border-radius: 15px;
    padding: 22px;
}

.metric {
    background: #111C2E;
    border: 1px solid rgba(216,180,106,0.2);
    border-radius: 14px;
    padding: 20px;
    text-align: center;
}

.metric strong {
    display: block;
    color: #E0BD77;
    font-size: 28px;
}

.metric span {
    color: #B7C0CE;
    font-size: 13px;
}

.section-label {
    color: #D8B46A;
    font-size: 12px;
    letter-spacing: 2px;
    text-transform: uppercase;
    font-weight: 700;
}

div.stButton > button {
    background: #D8B46A;
    color: #101827;
    border: 1px solid #D8B46A;
    border-radius: 8px;
    font-weight: 700;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #F0D394;
    color: #101827;
    border-color: #F0D394;
}

div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
div[data-testid="stDateInput"] input {
    background: #111C2E;
    color: white;
    border: 1px solid #34445C;
    border-radius: 8px;
}

div[data-baseweb="select"] > div {
    background: #111C2E;
    border-color: #34445C;
}

div[role="radiogroup"] {
    gap: 8px;
}

div[role="radiogroup"] label {
    background: #111C2E;
    padding: 8px 13px;
    border-radius: 8px;
    border: 1px solid #34445C;
}

hr {
    border-color: #27364B;
}

[data-testid="stSidebar"] {
    background: #0D1728;
}

small {
    color: #B7C0CE;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "logged_in": False,
    "user": None,
    "navigation": "Home",
    "selected_destination": None,
    "notice": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def money(amount):
    return f"₹{amount:,.0f}"

def set_page(page):
    st.session_state.navigation = page
    st.session_state.selected_destination = None

def handle_destination_booking():
    if st.session_state.logged_in:
        target_page = "Book a Trip"
    else:
        st.session_state.notice = "Please log in or create an account before booking."
        target_page = "Login"

    st.session_state.navigation = target_page
    st.session_state.top_navigation = target_page

def logout():
    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.navigation = "Home"
    st.session_state.selected_destination = None
    st.rerun()

def destination_by_name(name):
    for item in DESTINATIONS:
        if item["name"] == name:
            return item
    return None

def show_destination_card(item, key):
    st.markdown(
        f"""
        <div class="destination-card">
            <img src="{item['image']}?auto=format&fit=crop&w=850&q=80">
            <div class="section-label">{item['region']} · {item['category']}</div>
            <h3>{item['name']}</h3>
            <p>{item['state']}</p>
            <p>{item['description']}</p>
            <div class="price">From {money(item['price'])} / person</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Explore Destination →", key=f"explore_{key}", use_container_width=True):
        st.session_state.selected_destination = item["name"]
        st.session_state.navigation = "Destinations"
        st.rerun()

def show_destination_details(item):

    travel_info = {
        "Araku Valley": ("October – March", "2–3 days", "Carry comfortable shoes for caves and waterfalls. Try local Araku coffee."),
        "Tirupati": ("September – February", "2 days", "Plan temple visits in advance and follow the temple dress code."),
        "Visakhapatnam": ("October – March", "2–3 days", "Visit beaches early in the morning or during sunset."),
        "Hampi": ("October – February", "2–3 days", "Wear comfortable footwear and explore the ruins with a local guide."),
        "Coorg": ("October – March", "3 days", "Carry light rain protection and enjoy the coffee plantations."),
        "Mysuru": ("October – February", "2 days", "Visit Mysore Palace and explore the local heritage markets."),
        "Gokarna": ("October – March", "2–3 days", "Carry beach footwear and check sea conditions before water activities."),
        "Madurai": ("October – March", "2 days", "Dress respectfully when visiting temples."),
        "Kodaikanal": ("April – June and September – October", "2–3 days", "Carry warm clothing for cool evenings."),
        "Rameswaram": ("October – April", "2 days", "Plan temple visits and check local weather before coastal trips."),
        "Munnar": ("September – March", "3 days", "Carry warm clothing and comfortable walking shoes."),
        "Wayanad": ("October – May", "2–3 days", "Check weather and trail conditions before trekking."),
        "Ooty": ("October – June", "2–3 days", "Reserve Nilgiri Mountain Railway tickets in advance."),
        "Alleppey": ("November – February", "2 days", "Book houseboats early, especially during holiday seasons."),
        "Goa": ("November – February", "3–4 days", "Carry sunscreen and check beach safety instructions."),
        "Jaipur": ("October – March", "2–3 days", "Carry water and comfortable shoes for fort visits."),
        "Manali": ("March – June and December – February", "3–4 days", "Check road and weather conditions before mountain excursions."),
        "Ladakh": ("June – September", "5–7 days", "Allow time for acclimatisation and check road conditions."),
        "Agra": ("October – March", "1–2 days", "Check monument visiting hours before planning your visit."),
        "Udaipur": ("October – March", "2–3 days", "Enjoy the lakeside attractions and book popular boat rides in advance."),
        "Rishikesh": ("September – April", "2–3 days", "Use registered adventure operators for river activities."),
        "Andaman": ("October – May", "5–6 days", "Check ferry schedules and water activity conditions."),
        "Varanasi": ("October – March", "2–3 days", "Visit the ghats during sunrise and check local boat availability."),
        "Mumbai": ("November – February", "2–3 days", "Use local transport and plan sightseeing around city traffic.")
    }

    best_time, duration, tip = travel_info.get(
        item["name"],
        ("October – March", "2–3 days", "Plan your journey in advance.")
    )

    st.image(item["image"], use_container_width=True)

    st.markdown(
        f"<div class='section-label'>{item['region']} · {item['category']}</div>",
        unsafe_allow_html=True
    )

    st.title(item["name"])
    st.write(item["description"])

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"<div class='metric'><strong>{money(item['price'])}</strong><span>Starting price / person</span></div>",
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"<div class='metric'><strong>{duration}</strong><span>Recommended duration</span></div>",
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"<div class='metric'><strong>{best_time}</strong><span>Best time to visit</span></div>",
            unsafe_allow_html=True
        )

    st.write("")

    section_heading(
        "EXPLORE THE LOCATION",
        "Famous Tourist Attractions",
        f"Popular places to discover in {item['name']}."
    )

    attraction_cols = st.columns(2)

    for i, place in enumerate(item["places"]):
        with attraction_cols[i % 2]:
            st.markdown(
                f"""
                <div class="info-panel" style="margin-bottom:12px;">
                    <span style="color:#D8B46A;">✦ TOURIST ATTRACTION</span>
                    <h3>{place}</h3>
                </div>
                """,
                unsafe_allow_html=True
            )

    section_heading("TRAVEL GUIDE", "Tips for Your Journey")

    with st.container(border=True):
        st.write(f"**Best time:** {best_time}")
        st.write(f"**Suggested stay:** {duration}")
        st.write(f"**Travel tip:** {tip}")
        st.write(f"**Destination:** {item['name']}, {item['state']}")

    st.write("")
    section_heading("START YOUR JOURNEY", "Ready to Explore?")

    st.markdown(
        f"""
        <div class="info-panel">
            <div class="section-label">YOUR TRAVEL ESTIMATE</div>
            <h2>{money(item['price'])} <small>per person</small></h2>
            <p>Choose your travel date and number of travellers on the booking page.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.button(
        "Book This Destination →",
        key=f"detail_book_{item['name']}",
        use_container_width=True,
        on_click=handle_destination_booking
    )

def section_heading(kicker, heading, subtitle=None):
    st.markdown(f"<div class='section-label'>{kicker}</div>", unsafe_allow_html=True)
    st.header(heading)
    if subtitle:
        st.caption(subtitle)

# --------------------------------------------------
# TOP NAVIGATION
# --------------------------------------------------

st.markdown("""
<div style="display:flex;align-items:center;justify-content:space-between;
padding:8px 0 18px 0;border-bottom:1px solid #27364B;margin-bottom:20px;">
<div>
<span style="font-family:Georgia;font-size:27px;color:#E0BD77;font-weight:bold;">
✦ TRAVEL INDIA
</span>
<div style="font-size:10px;letter-spacing:3px;color:#AAB5C5;">
JOURNEYS BEYOND EXPECTATIONS
</div>
</div>
</div>
""", unsafe_allow_html=True)

if st.session_state.logged_in:
    pages = [
    "Home",
    "Destinations",
    "Packages",
    "Book a Trip",
    "My Bookings",
    "My Profile"
]

    if st.session_state.get("is_admin", False):
        pages.append("Admin Dashboard")
else:
    pages = ["Home", "Destinations", "Packages", "Login", "Sign Up"]

if st.session_state.navigation not in pages:
    st.session_state.navigation = "Home"

nav_col, account_col = st.columns([5, 1])

with nav_col:
    selected_page = st.radio(
        "Navigation",
        pages,
        horizontal=True,
        key="top_navigation",
        label_visibility="collapsed",
        index=pages.index(st.session_state.navigation)
    )
    if selected_page != st.session_state.navigation:
        st.session_state.navigation = selected_page
        st.session_state.selected_destination = None
        st.rerun()

with account_col:
    if st.session_state.logged_in:
        st.caption(f"Hello, {st.session_state.user[1]}")
        if st.button("Logout", use_container_width=True):
            logout()
    else:
        st.caption("Guest account")

page = st.session_state.navigation

if st.session_state.notice:
    st.info(st.session_state.notice)
    st.session_state.notice = None

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">YOUR JOURNEY STARTS HERE</div>
        <h1>Discover the Soul<br>of Incredible India.</h1>
        <p>From peaceful beaches to majestic mountains,
        explore extraordinary places and create memories that last forever.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    metric_cols = st.columns(4)
    metrics = [
        ("24+", "Destinations"),
        ("100+", "Tourist attractions"),
        ("4", "Regions of India"),
        ("1", "Unforgettable experience")
    ]

    for col, (value, label) in zip(metric_cols, metrics):
        with col:
            st.markdown(
                f"<div class='metric'><strong>{value}</strong><span>{label}</span></div>",
                unsafe_allow_html=True
            )

    st.write("")
    section_heading(
        "HANDPICKED EXPERIENCES",
        "Explore Popular Destinations",
        "Find your next favourite place in India."
    )

    featured_names = ["Goa", "Munnar", "Jaipur", "Manali", "Araku Valley", "Andaman"]
    featured = [destination_by_name(n) for n in featured_names]

    cols = st.columns(3)
    for i, item in enumerate(featured):
        with cols[i % 3]:
            show_destination_card(item, f"home_{i}")

    st.write("")
    section_heading(
        "SOUTH INDIA COLLECTION",
        "Experience the Beauty of South India",
        "Discover hill stations, temples, beaches and backwaters."
    )

    south_featured = [
        destination_by_name(n)
        for n in ["Araku Valley", "Coorg", "Hampi", "Munnar", "Ooty", "Alleppey"]
    ]

    cols = st.columns(3)
    for i, item in enumerate(south_featured):
        with cols[i % 3]:
            show_destination_card(item, f"south_{i}")

    st.write("")
    st.markdown("""
    <div class="info-panel">
        <div class="section-label">TRAVEL WITH US</div>
        <h2>Every destination has a story.</h2>
        <p>Discover India's rich culture, unforgettable landscapes,
        historic monuments and beautiful experiences.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Explore All 24 Destinations →", use_container_width=True):
        set_page("Destinations")
        st.rerun()

# --------------------------------------------------
# DESTINATIONS PAGE
# --------------------------------------------------

elif page == "Destinations":

    section_heading(
        "THE TRAVEL COLLECTION",
        "Explore All Destinations",
        "Choose your next journey from India's most memorable places."
    )

    region_filter = st.selectbox(
        "Select region",
        ["All India", "South India", "North India", "West India", "Islands"]
    )

    category_filter = st.selectbox(
        "Select travel category",
        ["All Categories"] + sorted(set(d["category"] for d in DESTINATIONS))
    )

    search = st.text_input("Search destinations", placeholder="Search by destination or state...")

    filtered = DESTINATIONS.copy()

    if region_filter != "All India":
        filtered = [d for d in filtered if d["region"] == region_filter]

    if category_filter != "All Categories":
        filtered = [d for d in filtered if d["category"] == category_filter]
    if search.strip():
        search_text = search.strip().lower()

        filtered = [
            d for d in filtered
            if search_text in d["name"].lower()
            or search_text in d["state"].lower()
            or search_text in d["category"].lower()
            or search_text in d["region"].lower()
        ]

    st.caption(f"Showing {len(filtered)} destinations")

    if st.session_state.selected_destination:
        item = destination_by_name(st.session_state.selected_destination)
        if item:
            if st.button("← Back to all destinations"):
                st.session_state.selected_destination = None
                st.rerun()
            show_destination_details(item)
    else:
        if filtered:
            cols = st.columns(3)
            for i, item in enumerate(filtered):
                with cols[i % 3]:
                    show_destination_card(item, f"destination_{i}")
        else:
            st.warning("No destinations match your search.")

    st.write("")
    section_heading("MORE TO DISCOVER", "Upcoming Destination Ideas")

    extra_cols = st.columns(4)
    for i, (name, state) in enumerate(EXTRA_DESTINATIONS):
        with extra_cols[i % 4]:
            st.markdown(
                f"""
                <div class="info-panel" style="margin-bottom:12px;">
                    <strong style="color:#E0BD77;">{name}</strong>
                    <p>{state}</p>
                    <small>Coming soon</small>
                </div>
                """,
                unsafe_allow_html=True
            )

# --------------------------------------------------
# PACKAGES PAGE
# --------------------------------------------------

elif page == "Packages":

    section_heading(
        "CURATED JOURNEYS",
        "Travel Packages",
        "Choose an experience that matches your travel style."
    )

    package_types = [
        ("Beach Escapes", "Goa, Gokarna and Visakhapatnam", "🏖️", "Relax by India's beautiful coastlines."),
        ("Mountain Adventures", "Manali, Ladakh and Kodaikanal", "🏔️", "Enjoy mountain views and outdoor adventures."),
        ("Heritage Trails", "Jaipur, Hampi and Agra", "🏛️", "Explore historic monuments and royal culture."),
        ("Spiritual Journeys", "Tirupati, Madurai and Varanasi", "🙏", "Discover India's sacred destinations."),
        ("Nature Retreats", "Coorg, Munnar and Wayanad", "🌿", "Reconnect with nature and peaceful landscapes."),
        ("Island Experiences", "Andaman and Goa", "🌊", "Enjoy tropical beaches and coastal experiences.")
    ]

    cols = st.columns(3)
    for i, (title, places, emoji, description) in enumerate(package_types):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="info-panel" style="margin-bottom:15px;min-height:180px;">
                    <div style="font-size:30px;">{emoji}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                    <small>{places}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    section_heading(
        "SOUTH INDIA SPECIAL",
        "South India Tours",
        "Multi-destination ideas for exploring the southern states."
    )

    south_tours = [
        ("Kerala Nature Escape", "Munnar → Wayanad → Alleppey", "Tea gardens, forests and backwaters."),
        ("Karnataka Heritage Trail", "Mysuru → Coorg → Hampi", "Palaces, coffee estates and ancient heritage."),
        ("Tamil Nadu Discovery", "Ooty → Kodaikanal → Madurai", "Hill stations and magnificent temples."),
        ("Andhra Pradesh Explorer", "Araku Valley → Visakhapatnam → Tirupati", "Valleys, beaches and spiritual attractions.")
    ]

    for title, route, description in south_tours:
        with st.container(border=True):
            st.markdown(f"### {title}")
            st.markdown(f"<span class='gold-text'>{route}</span>", unsafe_allow_html=True)
            st.write(description)
            st.caption("Suggested itinerary — individual bookings are available for the listed destinations.")

    st.info("Package itineraries are currently suggestions. Individual destination bookings are available through Book a Trip.")

# --------------------------------------------------
# SIGN UP PAGE
# --------------------------------------------------

elif page == "Sign Up":

    section_heading("JOIN OUR COMMUNITY", "Create Your Travel India Account")

    left, right = st.columns([1, 1])

    with left:
        st.markdown("""
        <div class="info-panel">
            <div class="section-label">WELCOME ABOARD</div>
            <h2>Start your next adventure.</h2>
            <p>Create an account to book trips and manage your travel bookings.</p>
            <p>✦ Secure password storage</p>
            <p>✦ Personal booking history</p>
            <p>✦ Easy trip reservations</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        with st.form("signup_form"):
            full_name = st.text_input("Full name")
            email = st.text_input("Email address")
            phone = st.text_input("Phone number")
            password = st.text_input("Create password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create Account", use_container_width=True)

        if submitted:
            if not all([full_name.strip(), email.strip(), phone.strip(), password, confirm_password]):
                st.error("Please fill in all fields.")
            elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()):
                st.error("Please enter a valid email address.")
            elif not phone.strip().isdigit() or len(phone.strip()) < 10:
                st.error("Please enter a valid phone number.")
            elif len(password) < 8:
                st.error("Password must contain at least 8 characters.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                try:
                    success, message = database.register_user(
                        full_name.strip(),
                        email.strip().lower(),
                        phone.strip(),
                        password
                    )

                    if success:
                        st.success("Account created successfully! Please log in.")
                        st.session_state.navigation = "Login"
                        st.rerun()
                    else:
                        st.error(str(message))
                except Exception as e:
                    st.error(f"Registration error: {e}")

# --------------------------------------------------
# LOGIN PAGE
# --------------------------------------------------

elif page == "Login":

    section_heading("WELCOME BACK", "Login to Your Account")

    if st.session_state.notice:
        st.info(st.session_state.notice)
        st.session_state.notice = None

    left, right = st.columns([1, 1])

    with left:
        st.markdown("""
        <div class="info-panel">
            <div class="section-label">YOUR JOURNEY CONTINUES</div>
            <h2>Good to see you again.</h2>
            <p>Log in to reserve your next holiday and view your bookings.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        with st.form("login_form"):
            email = st.text_input("Email address")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)

        if submitted:
            if not email.strip() or not password:
                st.error("Enter your email and password.")
            else:
                try:
                    success, result = database.login_user(
                        email.strip().lower(),
                        password
                    )

                    if success:
                        user_id, full_name, user_email = result

                        conn = database.get_connection()
                        admin_row = conn.execute(
                            "SELECT is_admin FROM users WHERE user_id = ?",
                            (user_id,)
                        ).fetchone()
                        conn.close()

                        st.write("DEBUG - Live Admin value:", admin_row)
                        is_admin = bool(admin_row and admin_row[0] == 1)

                        st.session_state.logged_in = True
                        st.session_state.user = result
                        st.session_state.is_admin = is_admin
                        st.session_state.navigation = "Home"

                        if is_admin:
                            st.success("Admin login successful!")
                        else:
                            st.success("Login successful!")

                        st.rerun()
                    else:
                        st.error(str(result))
                except Exception as e:
                    st.error(f"Login error: {e}")

# --------------------------------------------------
# BOOK A TRIP PAGE
# --------------------------------------------------

elif page == "Book a Trip":

    section_heading("MAKE IT HAPPEN", "Book Your Trip")

    if not st.session_state.logged_in:
        st.warning("Please log in before booking a trip.")
        if st.button("Go to Login"):
            set_page("Login")
            st.rerun()
    else:
        user_id, user_name, user_email = st.session_state.user

        try:
            conn = database.get_connection()
            user_row = conn.execute(
                "SELECT phone FROM users WHERE user_id = ?",
                (user_id,)
            ).fetchone()
            conn.close()
            saved_phone = user_row[0] if user_row else ""
        except Exception:
            saved_phone = ""

        destination_names = [d["name"] for d in DESTINATIONS]

        default_destination = st.session_state.selected_destination
        if default_destination not in destination_names:
            default_destination = "Goa"

        with st.form("booking_form"):
            st.markdown("### Traveller details")
            st.text_input("Customer name", value=user_name, disabled=True)
            st.text_input("Email address", value=user_email, disabled=True)
            st.text_input("Phone number", value=saved_phone, disabled=True)

            st.markdown("### Your travel plan")
            destination = st.selectbox(
                "Choose destination",
                destination_names,
                index=destination_names.index(default_destination)
            )

            selected = destination_by_name(destination)
            persons = st.number_input("Number of travellers", min_value=1, max_value=20, value=1)
            travel_date = st.date_input("Travel date", min_value=date.today())

            total = selected["price"] * persons

            st.markdown(
                f"""
                <div class="info-panel">
                    <div class="section-label">BOOKING ESTIMATE</div>
                    <h2>{money(total)}</h2>
                    <p>{money(selected['price'])} per person × {persons} traveller(s)</p>
                    <small>Estimated package amount. Final inclusions should be confirmed before travel.</small>
                </div>
                """,
                unsafe_allow_html=True
            )

            confirmed = st.checkbox("I confirm that my travel details are correct.")
            submitted = st.form_submit_button("Confirm Booking", use_container_width=True)

        if submitted:
            if not confirmed:
                st.error("Please confirm your travel details.")
            elif not saved_phone:
                st.error("Your phone number is missing from your account. Please contact support.")
            else:
                try:
                    booking_id = database.save_booking(
                        user_name,
                        user_email,
                        saved_phone,
                        destination,
                        int(persons),
                        travel_date.strftime("%Y-%m-%d"),
                        float(total)
                    )

                    st.success("Your booking has been saved successfully!")
                    st.balloons()

                    st.markdown("## Your Booking Confirmation")

                    st.markdown(
                        f"""
                        <div class="info-panel">
                            <div class="section-label">TRAVEL INDIA · BOOKING CONFIRMED</div>
                            <h2>Booking #{booking_id}</h2>
                            <hr>
                            <p><strong>Customer:</strong> {user_name}</p>
                            <p><strong>Destination:</strong> {destination}</p>
                            <p><strong>Travel date:</strong> {travel_date.strftime("%d %B %Y")}</p>
                            <p><strong>Travellers:</strong> {int(persons)}</p>
                            <h2>{money(total)}</h2>
                            <small>Estimated package amount · Payment is not collected through this app.</small>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                except Exception as e:
                    st.error(f"Booking could not be saved: {e}")

# --------------------------------------------------
# MY BOOKINGS PAGE
# --------------------------------------------------

elif page == "My Bookings":

    section_heading("YOUR TRAVEL ACCOUNT", "My Bookings")

    if not st.session_state.logged_in:
        st.warning("Please log in to view your bookings.")
        if st.button("Login to continue"):
            set_page("Login")
            st.rerun()

    else:
        user_id, user_name, user_email = st.session_state.user

        try:
            all_bookings = database.get_all_bookings()

            if isinstance(all_bookings, pd.DataFrame):
                bookings_df = all_bookings.copy()
            else:
                bookings_df = pd.DataFrame(
                    all_bookings,
                    columns=[
                        "booking_id", "customer_name", "email", "phone",
                        "destination", "persons", "travel_date",
                        "total_amount", "booking_status"
                    ]
                )

            if bookings_df.empty:
                st.info("You have not made any bookings yet.")

            elif "email" in bookings_df.columns:

                my_bookings = bookings_df[
                    bookings_df["email"].astype(str).str.lower()
                    == user_email.lower()
                ].copy()

                if my_bookings.empty:
                    st.info("No bookings found for this account.")
                    if st.button("Explore Destinations"):
                        set_page("Destinations")
                        st.rerun()

                else:
                    st.markdown(f"### Welcome, {user_name}")
                    st.caption(f"Your travel history · {user_email}")

                    total_bookings = len(my_bookings)

                    total_value = pd.to_numeric(
                        my_bookings["total_amount"],
                        errors="coerce"
                    ).fillna(0).sum()

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric("Total Bookings", total_bookings)

                    with col2:
                        st.metric("Total Booking Value", money(total_value))

                    st.write("")
                    section_heading(
                        "YOUR JOURNEYS",
                        "Booking History",
                        "All your Travel India reservations in one place."
                    )

                    for _, booking in my_bookings.iterrows():

                        booking_id = booking.get("booking_id", "N/A")
                        destination = booking.get("destination", "Unknown")
                        travel_date = booking.get("travel_date", "Not available")
                        persons = booking.get("persons", 1)
                        amount = booking.get("total_amount", 0)
                        status = booking.get("booking_status", "Pending")

                        try:
                            amount_text = money(float(amount))
                        except (ValueError, TypeError):
                            amount_text = str(amount)

                        try:
                            date_text = pd.to_datetime(
                                travel_date
                            ).strftime("%d %B %Y")
                        except Exception:
                            date_text = str(travel_date)

                        status_color = (
                            "#42B883"
                            if str(status).lower() == "confirmed"
                            else "#D8B46A"
                        )

                        st.markdown(
                            f"""
                            <div class="info-panel" style="margin-bottom:16px;">
                                <div style="display:flex;justify-content:space-between;flex-wrap:wrap;">
                                    <div>
                                        <div class="section-label">BOOKING REFERENCE</div>
                                        <h2>#{booking_id}</h2>
                                    </div>
                                    <div style="color:{status_color};font-weight:700;">
                                        ● {status}
                                    </div>
                                </div>
                                <hr>
                                <h3>{destination}</h3>
                                <p>📅 Travel Date: {date_text}</p>
                                <p>👥 Travellers: {persons}</p>
                                <h2>{amount_text}</h2>
                                <small>Estimated package amount</small>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    if st.button("Book Another Trip", use_container_width=True):
                        set_page("Destinations")
                        st.rerun()

            else:
                st.warning("Booking data format could not be recognised.")

        except Exception as e:
            st.error(f"Could not load bookings: {e}")

# --------------------------------------------------
# MY PROFILE PAGE
# --------------------------------------------------

elif page == "My Profile":

    section_heading(
        "YOUR TRAVEL ACCOUNT",
        "My Profile",
        "Manage your personal information."
    )

    if not st.session_state.logged_in:
        st.warning("Please log in to view your profile.")

        if st.button("Login to continue"):
            set_page("Login")
            st.rerun()

    else:
        user_id, user_name, user_email = st.session_state.user

        conn = database.get_connection()

        profile = conn.execute(
            """
            SELECT full_name, email, phone
            FROM users
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        conn.close()

        if profile:
            with st.form("profile_form"):

                st.text_input(
                    "Email Address",
                    value=profile[1],
                    disabled=True
                )

                updated_name = st.text_input(
                    "Full Name",
                    value=profile[0]
                )

                updated_phone = st.text_input(
                    "Phone Number",
                    value=profile[2]
                )

                submitted = st.form_submit_button(
                    "Save Profile Changes"
                )

                if submitted:
                    if not updated_name.strip() or not updated_phone.strip():
                        st.error("Please fill in all fields.")

                    else:
                        st.write("DEBUG database file:", database.__file__)
                        st.write("DEBUG profile function exists:", hasattr(database, "update_user_profile"))

                        success = database.update_user_profile(
                            user_id,
                            updated_name.strip(),
                            updated_phone.strip()
                        )

                        if success:
                            st.session_state.user = (
                                user_id,
                                updated_name.strip(),
                                user_email
                            )

                            st.success("Profile updated successfully!")
                            st.rerun()

                        else:
                            st.error("Profile update failed.")
        else:
            st.error("User profile not found.")
elif page == "Admin Dashboard":
    section_heading(
        "TRAVEL INDIA MANAGEMENT",
        "Admin Dashboard",
        "Manage customers, bookings and travel operations."
    )

    if not st.session_state.get("is_admin", False):
        st.error("Access denied. Admin permission required.")

    else:
        conn = database.get_connection()

        bookings = pd.read_sql_query(
            "SELECT * FROM bookings ORDER BY booking_id DESC",
            conn
        )

        customer_count = conn.execute(
            "SELECT COUNT(*) FROM users WHERE is_admin = 0"
        ).fetchone()[0]

        conn.close()

        total_bookings = len(bookings)

        total_value = (
            pd.to_numeric(bookings["total_amount"], errors="coerce")
            .fillna(0).sum()
            if not bookings.empty else 0
        )

        pending_count = (
            int((bookings["booking_status"] == "Pending").sum())
            if not bookings.empty else 0
        )

        confirmed_count = (
            int((bookings["booking_status"] == "Confirmed").sum())
            if not bookings.empty else 0
        )

        cancelled_count = (
            int((bookings["booking_status"] == "Cancelled").sum())
            if not bookings.empty else 0
        )

        st.markdown("### Business Overview")

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Bookings", total_bookings)
        c2.metric("Registered Customers", customer_count)
        c3.metric("Total Booking Value", money(total_value))

        c4, c5, c6 = st.columns(3)

        c4.metric("Pending", pending_count)
        c5.metric("Confirmed", confirmed_count)
        c6.metric("Cancelled", cancelled_count)

        st.write("")

        section_heading(
            "BUSINESS ANALYTICS",
            "Travel Performance",
            "Understand customer bookings and destination revenue."
        )

        if not bookings.empty:

            chart1, chart2 = st.columns(2)

            with chart1:
                st.markdown("### Bookings by Destination")

                destination_counts = (
                    bookings.groupby("destination")
                    .size()
                    .sort_values(ascending=False)
                )

                st.bar_chart(destination_counts)

            with chart2:
                st.markdown("### Booking Status Distribution")

                status_counts = (
                    bookings["booking_status"]
                    .value_counts()
                )

                st.bar_chart(status_counts)

            st.markdown("### Revenue by Destination")

            revenue_data = bookings.copy()
            revenue_data["total_amount"] = pd.to_numeric(
                revenue_data["total_amount"],
                errors="coerce"
            ).fillna(0)

            revenue_by_destination = (
                revenue_data.groupby("destination")["total_amount"]
                .sum()
                .sort_values(ascending=False)
            )

            st.bar_chart(revenue_by_destination)

        st.write("")

        section_heading(
            "CUSTOMER MANAGEMENT",
            "Registered Customers",
            "View and search your Travel India customers."
        )

        conn = database.get_connection()

        customers = pd.read_sql_query(
            """
            SELECT user_id, full_name, email, phone, created_at
            FROM users
            WHERE is_admin = 0
            ORDER BY user_id DESC
            """,
            conn
        )

        conn.close()

        if customers.empty:
            st.info("No registered customers found.")

        else:
            customer_search = st.text_input(
                "Search customers",
                placeholder="Enter customer name or email...",
                key="admin_customer_search"
            )

            if customer_search.strip():
                mask = (
                    customers["full_name"].astype(str).str.contains(
                        customer_search, case=False, na=False
                    )
                    | customers["email"].astype(str).str.contains(
                        customer_search, case=False, na=False
                    )
                )
                customers = customers[mask]

            st.caption(f"Customers found: {len(customers)}")

            st.dataframe(
                customers,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### Download Business Reports")

            download1, download2 = st.columns(2)

            with download1:
                st.download_button(
                    "Download Customer Report",
                    data=customers.to_csv(index=False).encode("utf-8"),
                    file_name="travel_india_customers.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            with download2:
                st.download_button(
                    "Download Booking Report",
                    data=bookings.to_csv(index=False).encode("utf-8"),
                    file_name="travel_india_bookings.csv",
                    mime="text/csv",
                    use_container_width=True
                )

        st.write("")

        section_heading(
            "BOOKING MANAGEMENT",
            "All Customer Bookings",
            "Search and manage every booking made through Travel India."
        )

        if bookings.empty:
            st.info("No bookings available yet.")

        else:
            search = st.text_input(
                "Search by customer, email or destination",
                placeholder="Enter a name, email or destination..."
            )

            filtered = bookings.copy()

            if search.strip():
                mask = (
                    filtered["customer_name"].astype(str).str.contains(
                        search, case=False, na=False
                    )
                    | filtered["email"].astype(str).str.contains(
                        search, case=False, na=False
                    )
                    | filtered["destination"].astype(str).str.contains(
                        search, case=False, na=False
                    )
                )
                filtered = filtered[mask]

            st.caption(f"Showing {len(filtered)} booking(s)")

            st.dataframe(
                filtered,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Booking Report (CSV)",
                data=filtered.to_csv(index=False).encode("utf-8"),
                file_name="travel_india_booking_report.csv",
                mime="text/csv",
                use_container_width=True
            )

            st.write("")

            section_heading(
                "UPDATE RESERVATIONS",
                "Manage Booking Status"
            )

            booking_options = {
                f"#{row.booking_id} · {row.customer_name} · {row.destination}":
                int(row.booking_id)
                for row in filtered.itertuples()
            }

            if booking_options:
                selected_label = st.selectbox(
                    "Select a booking",
                    list(booking_options.keys())
                )

                selected_id = booking_options[selected_label]

                current_status = bookings.loc[
                    bookings["booking_id"] == selected_id,
                    "booking_status"
                ].iloc[0]

                status_options = [
                    "Pending",
                    "Confirmed",
                    "Cancelled"
                ]

                selected_status = st.selectbox(
                    "New booking status",
                    status_options,
                    index=(
                        status_options.index(current_status)
                        if current_status in status_options else 0
                    )
                )

                if st.button("Update Booking Status", use_container_width=True):
                    conn = database.get_connection()

                    conn.execute(
                        """
                        UPDATE bookings
                        SET booking_status = ?
                        WHERE booking_id = ?
                        """,
                        (selected_status, selected_id)
                    )

                    conn.commit()
                    conn.close()

                    st.success(
                        f"Booking #{selected_id} updated to {selected_status}."
                    )
                    st.rerun()

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.write("")
st.markdown("""
<hr>
<div style="text-align:center;padding:22px 5px;color:#AAB5C5;">
    <div style="font-family:Georgia;font-size:23px;color:#D8B46A;">
        ✦ TRAVEL INDIA
    </div>
    <p style="font-size:12px;letter-spacing:2px;">
        DISCOVER · EXPERIENCE · REMEMBER
    </p>
    <small>Explore the beauty of India, one journey at a time.</small>
</div>
""", unsafe_allow_html=True)
def update_user_profile(user_id, full_name, phone):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users
        SET full_name = ?, phone = ?
        WHERE user_id = ?
    """, (full_name, phone, user_id))

    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()

    return updated