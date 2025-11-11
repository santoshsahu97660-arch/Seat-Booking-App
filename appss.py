import streamlit as st
import pandas as pd
from datetime import datetime

# 🎨 Page setup
st.set_page_config(page_title="Class Seat Booking", page_icon="🎓", layout="centered")

# 🖼️ Display your photo (upload 'santosh.jpg' in same folder)
st.image("santosh.jpg", width=180, caption="Instructor: Santosh Sir 🧑‍🏫")

# 🌟 Title section
st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50;'>🎓 Welcome to Seat Booking System 🎓</h1>
    <h4 style='text-align: center; color: #555;'>Book your seat easily & stay happy 😊</h4>
    <hr>
    """,
    unsafe_allow_html=True
)

# 💾 Initialize data in session state
if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

# 🧾 Seat Booking Form
st.subheader("🪑 Book Your Seat")

with st.form("booking_form", clear_on_submit=True):
    name = st.text_input("👤 Full Name:")
    number = st.text_input("📞 Mobile Number:")
    course = st.selectbox("📘 Select Your Course:", ["Python", "Data Science", "Java", "AI & ML", "Web Development"])
    seat_no = st.number_input("💺 Preferred Seat Number (1–50):", min_value=1, max_value=50, step=1)

    submit = st.form_submit_button("🎯 Book My Seat")

    if submit:
        # Check if seat already booked
        existing = [b for b in st.session_state["bookings"] if b["Seat No"] == seat_no]
        if existing:
            st.error(f"❌ Sorry! Seat No. {seat_no} is already booked by {existing[0]['Name']}. Please choose another seat.")
        elif name and number:
            st.session_state["bookings"].append({
                "Name": name,
                "Number": number,
                "Course": course,
                "Seat No": seat_no,
                "Booked At": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            })
            st.success(f"🎉 Congratulations {name}! Your seat no. {seat_no} for {course} is successfully booked! ✅")
            st.balloons()  # 🎈 animation
        else:
            st.warning("⚠️ Please fill all the details before submitting!")

# 📋 Show booked seats
st.write("---")
st.subheader("📚 Booked Seats List")

if len(st.session_state["bookings"]) > 0:
    df = pd.DataFrame(st.session_state["bookings"])
    st.dataframe(df, use_container_width=True)
else:
    st.info("No seats booked yet! Be the first one to grab your spot 🪑")

# 💬 Footer
st.write("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>© 2025 Santosh’s Class Booking App | Built with ❤️ using Streamlit</p>",
    unsafe_allow_html=True
)
