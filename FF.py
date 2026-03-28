import streamlit as st
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
        url("https://img.freepik.com/premium-photo/picture-many-different-fast-food-items-including-hamburgers-fries-cup-sauce_873925-7490.jpg?w=2000");
        background-size: cover;
        background-attachment: fixed;
    }

    h1, h2, h3, h4, h5, h6, p, div {
        font-family: 'Comic Sans MS', cursive, sans-serif;
        color: White
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🍔 Haha FastFood Center")
menu = {
    "Burger": 120,
    "Pizza": 250,
    "Fries": 90,
    "Sandwich": 100,
    "Soft Drink": 50
}
if "order" not in st.session_state:
    st.session_state.order = []

st.header("Select Your Food")
item = st.selectbox("Choose Item", list(menu.keys()))
quantity = st.number_input("Quantity", min_value=1, step=1)
if st.button("Add to Cart"):
    st.session_state.order.append((item, quantity, menu[item]))
    st.success(f"{item} added!")
st.header("🛒 Your Order")
total = 0
if st.session_state.order:
    for i, (item, qty, price) in enumerate(st.session_state.order):
        cost = qty * price
        total += cost
        st.write(f"{i+1}. {item} x {qty} = ₹{cost}")
else:
    st.write("No items added")
st.header(f"💰 Total Bill: ₹{total}")