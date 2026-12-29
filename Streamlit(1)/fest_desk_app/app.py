import streamlit as st

st.title("College Fest Booking Desk")

# Create booking list
if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

# Sidebar inputs
with st.sidebar:
    st.header("Booking Details")

    name = st.text_input("Enter your name")

    event = st.selectbox(
        "Select Event",
        ["Hackathon", "Dance Night", "Quiz League"]
    )

    tickets = st.number_input(
        "Number of Tickets",
        min_value=1,
        max_value=10,
        value=1
    )

    visitor = st.radio(
        "Visitor Type",
        ["Student", "Guest"]
    )

    coupons = st.slider(
        "Food Coupons",
        0, 5, 0
    )

# Calculate amount
prices = {
    "Hackathon": 200,
    "Dance Night": 300,
    "Quiz League": 100
}

ticket_amount = prices[event] * tickets

if visitor == "Student":
    discount = ticket_amount * 0.10
else:
    discount = 0

coupon_amount = coupons * 40

final_total = ticket_amount - discount + coupon_amount

# Main area - Booking summary
st.subheader("Booking Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Ticket Amount", f"₹{ticket_amount:.0f}")
col2.metric("Discount", f"₹{discount:.0f}")
col3.metric("Coupon Amount", f"₹{coupon_amount:.0f}")
col4.metric("Final Total", f"₹{final_total:.0f}")

# Add booking
if st.button("Add Booking"):
    if name.strip():
        booking = {
            "Visitor Name": name,
            "Event": event,
            "Final Total": final_total
        }

        st.session_state["bookings"].append(booking)
        st.success("Booking added successfully!")
    else:
        st.warning("Please enter your name.")

# Display bookings
st.subheader("Saved Bookings")

st.write(st.session_state["bookings"])

st.write("Booking Count:", len(st.session_state["bookings"]))

grand_total = sum(
    booking["Final Total"]
    for booking in st.session_state["bookings"]
)

st.write("Grand Total:", f"₹{grand_total:.0f}")