import streamlit as st

st.set_page_config(page_title="Sushi House", page_icon="🍣", layout="wide")

st.markdown("""
<style>
.stApp {background:linear-gradient(135deg,#101010,#211313);color:#f8f5f2}
.block-container {padding-top:1.5rem;max-width:1400px}
h1,h2,h3 {color:#fff7f2!important}
.hero {padding:28px 30px;border-radius:18px;margin-bottom:22px;background:linear-gradient(110deg,#111,#581014);border:1px solid #76292b}
.hero small {color:#f3b7b2;letter-spacing:3px;font-weight:bold}
.hero h1 {font-size:3rem;margin:8px 0}
.hero p {color:#e5d6d3;font-size:1.1rem}
.menu-card {background:linear-gradient(145deg,#242020,#171717);border:1px solid #633032;border-radius:15px;padding:17px;margin-bottom:12px;min-height:190px}
.dish-emoji {font-size:3rem}
.price {color:#ffb0a8;font-size:1.25rem;font-weight:800}
div.stButton>button {background:#c52228;color:white;border:0;border-radius:9px;font-weight:700}
div.stButton>button:hover {background:#e03439;color:white}
section[data-testid="stSidebar"] {background:#191515}
</style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = {}

menu = [
    {"name":"California Roll","desc":"Crab, avocado, cucumber","price":180,"emoji":"🍙"},
    {"name":"Spicy Tuna Roll","desc":"Spicy tuna, cucumber","price":200,"emoji":"🌶️"},
    {"name":"Salmon Nigiri","desc":"Fresh salmon over rice","price":160,"emoji":"🍣"},
    {"name":"Tuna Nigiri","desc":"Fresh tuna over rice","price":180,"emoji":"🐟"},
    {"name":"Dragon Roll","desc":"Eel, avocado, cucumber","price":260,"emoji":"🐉"},
    {"name":"Rainbow Roll","desc":"Assorted fish and avocado","price":280,"emoji":"🌈"},
    {"name":"Philadelphia Roll","desc":"Salmon, cream cheese","price":240,"emoji":"🥑"},
    {"name":"Tempura Roll","desc":"Crispy shrimp, avocado","price":260,"emoji":"🍤"},
]

st.markdown("""
<div class="hero">
<small>FRESH ROLLS · GREAT VIBES</small>
<h1>🍣 Sushi <span style="color:#e22b32">House</span></h1>
<p>Japanese favorites, freshly made just for you.</p>
</div>
""", unsafe_allow_html=True)

menu_col, side_col = st.columns([2.2, 1])
with menu_col:
    st.subheader("🍱 Our Menu")
    st.caption("Choose your favorites and add them to your order.")
    for start in range(0, len(menu), 2):
        cols = st.columns(2)
        for col, item in zip(cols, menu[start:start+2]):
            with col:
                st.markdown(f"""
                <div class="menu-card">
                <div class="dish-emoji">{item['emoji']}</div>
                <h3 style="margin:4px 0">{item['name']}</h3>
                <p style="color:#c8bbbb;margin:0 0 10px">{item['desc']}</p>
                <div class="price">{item['price']} EGP</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"＋ Add to Cart · {item['price']} EGP", key=f"add_{item['name']}", use_container_width=True):
                    st.session_state.cart[item["name"]] = st.session_state.cart.get(item["name"], 0) + 1
                    st.toast(f"{item['name']} added to your cart!")
                    st.rerun()

with side_col:
    st.subheader("🛒 Your Order")
    if st.session_state.cart:
        total = 0
        for item in menu:
            qty = st.session_state.cart.get(item["name"], 0)
            if qty:
                row = st.columns([3,1,1])
                row[0].write(item["name"])
                row[1].write(f"×{qty}")
                if row[2].button("✕", key=f"remove_{item['name']}"):
                    st.session_state.cart.pop(item["name"], None)
                    st.rerun()
                total += item["price"] * qty
        st.markdown("---")
        st.markdown(f"### Total: **{total} EGP**")
        if st.button("✅ Place Order", use_container_width=True):
            st.success("Thank you! Your order has been placed.")
            st.session_state.cart = {}
    else:
        st.info("Your cart is empty. Add some delicious sushi!")

    st.markdown("---")
    st.subheader("⭐ Feedback")
    with st.form("feedback_form"):
        rating = st.select_slider("How was your experience?", options=[1,2,3,4,5], value=5, format_func=lambda x: "⭐"*x)
        feedback = st.text_area("Your feedback", placeholder="Tell us what you think...")
        submitted = st.form_submit_button("Send Feedback", use_container_width=True)
    if submitted:
        if feedback.strip():
            st.success(f"Thanks for your feedback! Rating: {rating}/5")
        else:
            st.info("Please write a short comment before submitting.")

st.markdown("---")
st.caption("Sushi House · Made with Streamlit 🍣")
