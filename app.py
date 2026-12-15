
from flask import Flask, render_template, request
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Konfigurasi aplikasi
TAHUN_REFERENSI = 2026
KURS_INR_KE_IDR = 199.69

# Memuat model dan preprocessing
paket_model = joblib.load("model_velocita.joblib")

model = paket_model["model"]
preprocessor = paket_model["preprocessor"]


@app.route("/", methods=["GET", "POST"])
def index():

    hasil = None
    hasil_idr = None
    spesifikasi = None
    error = None

    if request.method == "POST":

        try:
            # Mengambil data dari formulir
            year = int(request.form["year"])
            km_driven = float(request.form["km_driven"])

            brand = request.form["brand"].strip()
            fuel = request.form["fuel"]
            seller_type = request.form["seller_type"]
            transmission = request.form["transmission"]
            owner = request.form["owner"]

            # Validasi data
            if year < 1900 or year > TAHUN_REFERENSI:
                raise ValueError("Tahun produksi mobil tidak valid.")

            if not np.isfinite(km_driven) or km_driven < 0:
                raise ValueError("Jarak tempuh tidak valid.")

            if not brand:
                raise ValueError("Merek mobil harus diisi.")

            # Feature engineering
            car_age = TAHUN_REFERENSI - year

            # Menyiapkan data sesuai fitur training
            data_input = pd.DataFrame([{
                "car_age": car_age,
                "km_driven": km_driven,
                "brand": brand,
                "fuel": fuel,
                "seller_type": seller_type,
                "transmission": transmission,
                "owner": owner
            }])

            # Preprocessing
            data_processed = preprocessor.transform(data_input)

            # Prediksi menggunakan Ridge Regression
            prediksi_log = model.predict(data_processed)

            # Mengembalikan harga ke skala asli
            harga = float(np.expm1(prediksi_log[0]))

            hasil = max(0, round(harga))

            # Konversi INR ke IDR
            hasil_idr = round(hasil * KURS_INR_KE_IDR)

            # Menyiapkan spesifikasi kendaraan
            spesifikasi = {
                "Merek Mobil": brand,
                "Tahun Produksi": year,
                "Jarak Tempuh": f"{km_driven:,.0f} KM",
                "Bahan Bakar": fuel,
                "Tipe Penjual": seller_type,
                "Transmisi": transmission,
                "Kepemilikan": owner
            }

        except ValueError as e:
            error = str(e)

        except Exception as e:
            error = f"Terjadi kesalahan saat prediksi: {e}"

    return render_template(
        "index.html",
        hasil=hasil,
        hasil_idr=hasil_idr,
        spesifikasi=spesifikasi,
        error=error,
        kurs=KURS_INR_KE_IDR
    )


if __name__ == "__main__":
    app.run(debug=True)
