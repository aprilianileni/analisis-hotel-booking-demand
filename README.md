# Analisis Hotel Booking Demand

## Deskripsi Proyek
Proyek ini bertujuan menganalisis faktor-faktor yang berkaitan dengan pembatalan reservasi hotel menggunakan Exploratory Data Analysis (EDA) dan Machine Learning.

## Dataset
Dataset yang digunakan adalah Hotel Booking Demand, yang berisi data reservasi City Hotel dan Resort Hotel.

Dataset mencakup informasi jenis hotel, waktu pemesanan, jumlah tamu, lama menginap, jenis deposit, dan status pembatalan reservasi.

## Tujuan Analisis
1. Mengetahui perbedaan tingkat pembatalan reservasi antara City Hotel dan Resort Hotel.
2. Menganalisis hubungan antara lead time dan tingkat pembatalan reservasi.
3. Membangun model Machine Learning untuk mengklasifikasikan status reservasi hotel.

## Metode
- Data Cleaning dan Data Wrangling
- Exploratory Data Analysis (EDA)
- Visualisasi Data
- Random Forest Classifier

## Hasil Analisis
- City Hotel memiliki tingkat pembatalan sebesar 30,10%.
- Resort Hotel memiliki tingkat pembatalan sebesar 23,48%.
- Reservasi yang dibatalkan memiliki rata-rata lead time 105,74 hari.
- Reservasi yang tidak dibatalkan memiliki rata-rata lead time 70,18 hari.
- Model Random Forest memperoleh akurasi sebesar 71,63%.

## Cara Menjalankan Proyek

### 1. Menjalankan Notebook
Notebook dapat dijalankan menggunakan Google Colab atau Jupyter Notebook.

Buka file `ML_Leni_Apriliani.ipynb`, kemudian jalankan seluruh sel secara berurutan.

### 2. Menjalankan Dashboard Secara Lokal
Pastikan Python sudah terinstal, kemudian jalankan perintah berikut melalui terminal:

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

### 3. Dashboard Online
Dashboard dapat diakses melalui tautan berikut:

[Hotel Booking Demand Dashboard](https://aprilianileni-analisis-hotel-booking-demand-dashboard-kv9ved.streamlit.app/)

## Screenshot Dashboard

![Hotel Booking Demand Dashboard](dashboard.png)

## Tools dan Library
- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
