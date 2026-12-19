import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Hotel Booking Demand Dashboard",
    page_icon="🏨",
    layout="wide"
)

df = pd.read_csv("hotel_bookings_clean.csv")

st.title("🏨 Hotel Booking Demand Dashboard")
st.write("Dashboard analisis data untuk memahami pola pembatalan reservasi hotel.")

total_reservasi = len(df)
total_pembatalan = df["is_canceled"].sum()
persentase_pembatalan = df["is_canceled"].mean() * 100
rata_rata_lead_time = df["lead_time"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Reservasi", f"{total_reservasi:,}")
col2.metric("Total Pembatalan", f"{total_pembatalan:,}")
col3.metric("Tingkat Pembatalan", f"{persentase_pembatalan:.2f}%")
col4.metric("Rata-rata Lead Time", f"{rata_rata_lead_time:.2f} hari")

st.divider()

st.header("1. Tingkat Pembatalan Berdasarkan Jenis Hotel")

cancel_hotel = df.groupby("hotel")["is_canceled"].mean() * 100

fig1, ax1 = plt.subplots()
cancel_hotel.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Tingkat Pembatalan (%)")
ax1.set_xlabel("Jenis Hotel")
ax1.set_title("Tingkat Pembatalan City Hotel dan Resort Hotel")
ax1.tick_params(axis="x", rotation=0)
st.pyplot(fig1)

st.write(
    f"City Hotel memiliki tingkat pembatalan sebesar "
    f"{cancel_hotel.get('City Hotel', 0):.2f}%, sedangkan "
    f"Resort Hotel sebesar {cancel_hotel.get('Resort Hotel', 0):.2f}%."
)

st.divider()

st.header("2. Rata-rata Lead Time Berdasarkan Status Pembatalan")

lead_time_status = df.groupby("is_canceled")["lead_time"].mean()
lead_time_status.index = ["Tidak Dibatalkan", "Dibatalkan"]

fig2, ax2 = plt.subplots()
lead_time_status.plot(kind="bar", ax=ax2)
ax2.set_ylabel("Rata-rata Lead Time (hari)")
ax2.set_xlabel("Status Reservasi")
ax2.set_title("Rata-rata Lead Time Berdasarkan Status Pembatalan")
ax2.tick_params(axis="x", rotation=0)
st.pyplot(fig2)

st.write(
    f"Rata-rata lead time reservasi yang dibatalkan adalah "
    f"{lead_time_status['Dibatalkan']:.2f} hari, sedangkan "
    f"reservasi yang tidak dibatalkan adalah "
    f"{lead_time_status['Tidak Dibatalkan']:.2f} hari."
)

st.divider()

st.header("3. Tingkat Pembatalan Berdasarkan Kelompok Lead Time")

df["lead_time_group"] = pd.cut(
    df["lead_time"],
    bins=[-1, 30, 90, 180, 365, float("inf")],
    labels=["0–30 hari", "31–90 hari", "91–180 hari", "181–365 hari", ">365 hari"]
)

cancel_lead_time = df.groupby(
    "lead_time_group", observed=False
)["is_canceled"].mean() * 100

fig3, ax3 = plt.subplots()
cancel_lead_time.plot(kind="bar", ax=ax3)
ax3.set_ylabel("Tingkat Pembatalan (%)")
ax3.set_xlabel("Kelompok Lead Time")
ax3.set_title("Tingkat Pembatalan Berdasarkan Kelompok Lead Time")
ax3.tick_params(axis="x", rotation=0)
st.pyplot(fig3)

st.divider()

st.header("Kesimpulan")

st.markdown("""
- City Hotel memiliki tingkat pembatalan lebih tinggi dibandingkan Resort Hotel.
- Reservasi yang dibatalkan memiliki rata-rata lead time lebih tinggi.
- Semakin panjang lead time, tingkat pembatalan cenderung meningkat.
""")

st.caption("Sumber data: Hotel Booking Demand Dataset")
