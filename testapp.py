
import streamlit as st
from datetime import date

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="โปรแกรมจองคลินิก",
    page_icon="🏥",
    layout="centered"
)

# ชื่อเว็บไซต์
st.title("🏥 โปรแกรมจองคลินิกออนไลน์")
st.write("ระบบจองคิวพบแพทย์ออนไลน์")

# ข้อมูลคลินิกและราคา
clinics = {
    "คลินิกทั่วไป": 200,
    "คลินิกทันตกรรม": 500,
    "คลินิกผิวหนัง": 800
}

# เก็บข้อมูลการจอง
if "bookings" not in st.session_state:
    st.session_state.bookings = []

st.divider()

# แสดงประเภทคลินิก
st.subheader("🏥 ประเภทคลินิก")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("คลินิกทั่วไป")
    st.write("200 บาท")

with col2:
    st.info("คลินิกทันตกรรม")
    st.write("500 บาท")

with col3:
    st.info("คลินิกผิวหนัง")
    st.write("800 บาท")

st.divider()

# แบบฟอร์มจองคิว
st.subheader("📝 แบบฟอร์มจองคลินิก")

name = st.text_input("ชื่อ-นามสกุล")

phone = st.text_input("เบอร์โทรศัพท์")

clinic = st.selectbox(
    "เลือกคลินิก",
    list(clinics.keys())
)

doctor = st.selectbox(
    "เลือกแพทย์",
    ["แพทย์ท่านที่ 1", "แพทย์ท่านที่ 2"]
)

booking_date = st.date_input(
    "เลือกวันที่ต้องการจอง",
    min_value=date.today()
)

booking_time = st.selectbox(
    "เลือกเวลาจองคิว",
    [
        "09:00", "10:00", "11:00",
        "13:00", "14:00", "15:00", "16:00"
    ]
)

# คำนวณค่าบริการ
price = clinics[clinic]

st.divider()

# สรุปค่าบริการ
st.subheader("💰 สรุปค่าบริการ")
st.write("ประเภทคลินิก:", clinic)
st.write("ค่าบริการ:", price, "บาท")

# ปุ่มยืนยันการจอง
if st.button("ยืนยันการจองคิว", use_container_width=True):

    if name.strip() == "":
        st.error("กรุณากรอกชื่อ-นามสกุล")

    elif len(phone) != 10 or not phone.isdigit():
        st.error("กรุณากรอกเบอร์โทรศัพท์ 10 หลัก")

    else:
        # ตรวจสอบคิวซ้ำของแพทย์
        booked = any(
            b["วันที่"] == str(booking_date)
            and b["เวลา"] == booking_time
            and b["แพทย์"] == doctor
            and b["คลินิก"] == clinic
            for b in st.session_state.bookings
        )

        if booked:
            st.error(
                "เวลานี้มีผู้จองแล้ว กรุณาเลือกเวลาใหม่"
            )

        else:
            booking = {
                "รหัส": max(
                    [b["รหัส"] for b in st.session_state.bookings],
                    default=0
                ) + 1,
                "ชื่อ": name,
                "เบอร์โทร": phone,
                "คลินิก": clinic,
                "แพทย์": doctor,
                "วันที่": str(booking_date),
                "เวลา": booking_time,
                "ราคา": price
            }

            st.session_state.bookings.append(booking)

            st.success("จองคิวสำเร็จเรียบร้อยแล้ว!")

            st.subheader("📋 รายละเอียดการจอง")
            st.write("รหัสการจอง:", booking["รหัส"])
            st.write("ชื่อผู้จอง:", name)
            st.write("เบอร์โทรศัพท์:", phone)
            st.write("คลินิก:", clinic)
            st.write("แพทย์:", doctor)
            st.write("วันที่:", booking_date)
            st.write("เวลา:", booking_time)
            st.write("ค่าบริการ:", price, "บาท")

st.divider()

# ตรวจสอบรายการจอง
st.subheader("🔍 ตรวจสอบรายการจอง")

if st.session_state.bookings:

    for b in st.session_state.bookings:
        with st.expander(
            f"การจองหมายเลข {b['รหัส']} - {b['ชื่อ']}"
        ):
            st.write("ชื่อ:", b["ชื่อ"])
            st.write("เบอร์โทร:", b["เบอร์โทร"])
            st.write("คลินิก:", b["คลินิก"])
            st.write("แพทย์:", b["แพทย์"])
            st.write("วันที่:", b["วันที่"])
            st.write("เวลา:", b["เวลา"])
            st.write("ราคา:", b["ราคา"], "บาท")

    st.divider()

    # ยกเลิกการจอง
    st.subheader("❌ ยกเลิกการจอง")

    booking_ids = [
        b["รหัส"] for b in st.session_state.bookings
    ]

    cancel_id = st.selectbox(
        "เลือกรหัสการจองที่ต้องการยกเลิก",
        booking_ids
    )

    if st.button("ยืนยันยกเลิกการจอง"):

        st.session_state.bookings = [
            b for b in st.session_state.bookings
            if b["รหัส"] != cancel_id
        ]

        st.success("ยกเลิกการจองเรียบร้อยแล้ว")
        st.rerun()

else:
    st.write("ยังไม่มีรายการจองคิว")

st.divider()

# ประโยชน์ของโปรแกรม
st.subheader("⭐ ประโยชน์ของโปรแกรม")

st.write("1. ผู้ป่วยจองคิวได้สะดวกและประหยัดเวลา")
st.write("2. แพทย์สามารถจัดตารางเวลาตรวจได้")
st.write("3. พนักงานลดเวลาในการรับจองคิว")
st.write("4. เจ้าของคลินิกจัดการระบบนัดหมายได้ง่าย")

st.divider()

st.caption("โปรแกรมจองคลินิกออนไลน์")
