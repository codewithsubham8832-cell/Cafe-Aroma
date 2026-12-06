
from database import create_table, save_order
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cafe Aroma",
    page_icon="☕",
    layout="centered"
)

st.title("☕ Cafe Aroma")
st.write("created by subham")

st.subheader("Welcome to Cafe Aroma")

st.write(
    "Experience the perfect blend of coffee, "
    "delicious food and beautiful moments."
)

st.image("interface.jpg")
st.divider()
st.success("Fresh Coffee. Fresh Moments.")

st.subheader("Menu")

menu = {
    "items": [
        "🍕 pizza", "☕ coffee", "🍵 tea",
        "🥪 sandwich", "🍟 french fries",
        "🍔 burger", "🍗 chilli chicken"
    ],
    "price": [150, 80, 50, 70, 100, 120, 200]
}

df = pd.DataFrame(menu)

st.dataframe(df, use_container_width=True, hide_index=True)

create_table()

st.divider()


st.title("Place Your Order")

items = st.multiselect(
    "Select Your Food",
    menu["items"]
)

total = 0

for item in items:

    st.write(f"### {item}")

    quantity = st.number_input(
        f"Quantity of {item}",
        min_value=1,
        max_value=20,
        value=1,
        key=item
    )

    price = menu["price"][menu["items"].index(item)]

    subtotal = price * quantity

    total += subtotal

    st.write(f"Price: ₹{price}")
    st.write(f"Subtotal: ₹{subtotal}")

st.divider()

name = st.text_input("Enter your name")
phone = st.text_input("Enter your number")
st.divider()

st.title("Bill")
st.write("Customer Name:", name)
st.write("Phone Number:", phone)
st.subheader(f"Total Bill: ₹{total}")


st.divider()

if st.button("Submit Order"):

    if name.strip() == "":
        st.warning("Please enter your name!")

    elif phone.strip() == "":
        st.warning("Please enter your phone number!")

    elif len(phone) != 10 or not phone.isdigit():
        st.warning("Enter a valid 10-digit phone number!")

    elif len(items) == 0:
        st.warning("Please select at least one food item!")

    else:

        order_details = []

        for item in items:

            quantity = st.session_state[item]

            order_details.append(
                f"{item} x {quantity}"
            )

        food_data = ", ".join(order_details)

        save_order(
            name,
            phone,
            food_data,
            total
        )

        st.success("Order saved successfully!")
        st.balloons()
