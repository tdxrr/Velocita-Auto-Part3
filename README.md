
# Velocita Auto
### Machine Learning Based Used Car Price Estimation

Velocita Auto merupakan aplikasi berbasis web yang digunakan untuk memperkirakan harga mobil bekas menggunakan Machine Learning.

## Fitur Utama
- Estimasi harga mobil bekas.
- Input spesifikasi kendaraan.
- Menampilkan hasil estimasi dalam INR.
- Konversi estimasi harga ke Rupiah (IDR).
- Menggunakan model Ridge Regression.

## Teknologi
- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- Joblib

## Model Machine Learning
Model yang digunakan adalah Ridge Regression dengan preprocessing StandardScaler dan OneHotEncoder.

## Struktur Project
```text
Velocita-Auto-Part3/
├── app.py
├── model_velocita.joblib
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Cara Menjalankan Aplikasi

1. Clone repository:
   `git clone https://github.com/tdxrr/Velocita-Auto-Part3.git`

2. Masuk ke folder project:
   `cd Velocita-Auto-Part3`

3. Buat virtual environment:
   `python -m venv venv`

4. Aktifkan virtual environment:
   `venv\Scripts\activate`

5. Install dependencies:
   `pip install -r requirements.txt`

6. Jalankan aplikasi:
   `python app.py`

7. Buka browser:
   `http://127.0.0.1:5000`

## Repository
https://github.com/tdxrr/Velocita-Auto-Part3

## Author
tdxrr
