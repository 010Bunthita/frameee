import streamlit as st
# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Hair Salon Booking System",
    page_icon="💇"
)

# กำหนดราคาบริการ
prices = {
    "ตัดผม": 200,
    "สระผม": 100,
    "ไดร์ผม": 150,
    "ทำสีผม": 1500,
    "ดัดผม": 1200,
    "ยืดผม": 1800,
    "ทรีทเมนต์": 500
}

# หัวข้อเว็บไซต์
st.title("💇 Hair Salon Booking System")
st.write("ระบบจองคิวร้านทำผมออนไลน์")
st.write("จองคิวง่าย ๆ สะดวก รวดเร็ว")

st.divider()

# แสดงบริการ
st.subheader("✂️ บริการของร้าน")

col1, col2, col3 = st.columns(3)

with col1:
  st.info("ตัดผม")
  st.write("200 บาท")
  st.info("สระผม")
  st.write("100 บาท")
  st.info("ไดร์ผม")
  st.write("150 บาท")

with col2:
  st.info("ทำสีผม")
  st.write("1,500 บาท")
  st.info("ดัดผม")
  st.write("1,200 บาท")

with col3:
  st.info("ยืดผม")
  st.write("1,800 บาท")
  st.info("ทรีทเมนต์")
  st.write("500 บาท")

st.divider()

# แบบฟอร์มจองคิว
st.subheader("📝 แบบฟอร์มจองคิว")

name = st.text_input("ชื่อ-นามสกุล")

phone = st.text_input("เบอร์โทรศัพท์")

service = st.selectbox(
    "เลือกบริการ",
    list(prices.keys())
)

date = st.date_input(
    "เลือกวันที่จอง"
)

time = st.selectbox(
    "เลือกเวลา",
    [
        "09:00 น.",
        "10:00 น.",
        "11:00 น.",
        "12:00 น.",
        "13:00 น.",
        "14:00 น.",
        "15:00 น.",
        "16:00 น.",
        "17:00 น."
    ]
)

# คำนวณราคา
price = prices[service]

st.divider()

st.subheader("💰 สรุปค่าบริการ")

st.write("บริการ:", service)
st.write("ราคา:", f"{price:,} บาท")

st.divider()

# ยืนยันการจอง
if st.button("ยืนยันการจองคิว"):
  if name.strip() == "":
    st.error("กรุณากรอกชื่อ-นามสกุล")

  elif phone.strip() == "":
    st.error("กรุณากรอกเบอร์โทรศัพท์")

  else:
    st.success("จองคิวเรียบร้อยแล้ว! 🎉")

    st.subheader("📋 รายละเอียดการจอง")

    st.write("ชื่อลูกค้า:", name)
    st.write("เบอร์โทรศัพท์:", phone)
    st.write("บริการ:", service)
    st.write("วันที่จอง:", date)

    st.write("เวลาจอง:", time)

    st.write("ค่าบริการ:", f"{price:,} บาท")
    st.success(f"ยอดชำระทั้งหมด {price:,} บาท")

st.divider()

st.caption("💇 HAIR SALON BOOKING SYSTEM")
st.caption("ขอบคุณที่ใช้บริการ")
