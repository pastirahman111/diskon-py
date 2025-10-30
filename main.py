from flask import Flask, request

app = Flask(__name__)

def hitung_diskon(harga, diskon):
    """Fungsi menghitung harga setelah diskon"""
    nilai_diskon = harga * (diskon / 100)
    total_setelah_diskon = harga - nilai_diskon
    return nilai_diskon, total_setelah_diskon


@app.route("/", methods=["GET", "POST"])
def index():
    hasil = ""
    harga_val = ""
    diskon_val = ""

    if request.method == "POST":
        harga_val = request.form.get("harga", "")
        diskon_val = request.form.get("diskon", "")
        try:
            harga = float(harga_val)
            diskon = float(diskon_val)
            if harga <= 0:
                hasil = "<div class='alert'>❌ Harga harus lebih dari 0.</div>"
            elif not (0 <= diskon <= 99):
                hasil = "<div class='alert'>❌ Diskon harus antara 0–99%.</div>"
            else:
                potongan, total = hitung_diskon(harga, diskon)
                hasil = f"""
                <div class="card">
                    <h3>📊 Hasil Perhitungan</h3>
                    <p><b>Total harga sebelum diskon:</b> Rp {harga:,.2f}</p>
                    <p><b>Diskon ({diskon:.0f}%):</b> Rp {potongan:,.2f}</p>
                    <p style="font-size:18px; color:green;">
                        <b>Total harga setelah diskon:</b> Rp {total:,.2f}
                    </p>
                </div>
                """
        except ValueError:
            hasil = "<div class='alert'>❌ Input harus angka.</div>"

    return f"""
    <html>
    <head>
        <title>Aplikasi Perhitungan Diskon</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                margin: 0;
                padding: 40px;
                color: #333;
            }}
            h2 {{
                text-align: center;
                color: #007bff;
            }}
            form {{
                max-width: 400px;
                margin: auto;
                padding: 20px;
                background: white;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            }}
            label {{
                font-weight: bold;
            }}
            input {{
                width: 100%;
                padding: 10px;
                margin: 8px 0 15px;
                border: 1px solid #ccc;
                border-radius: 5px;
            }}
            button {{
                width: 100%;
                padding: 10px;
                background: #007bff;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                transition: 0.3s;
            }}
            button:hover {{
                background: #0056b3;
            }}
            .alert {{
                margin: 20px auto;
                max-width: 400px;
                padding: 10px;
                background: #f8d7da;
                color: #721c24;
                border-radius: 5px;
                text-align: center;
            }}
            .card {{
                margin: 20px auto;
                max-width: 400px;
                padding: 20px;
                background: #e9f7ef;
                border-left: 6px solid #28a745;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            }}
        </style>
    </head>
    <body>
        <h2>💰 Aplikasi Perhitungan Diskon</h2>
        <form method="POST">
            <label>Harga Barang (Rp):</label>
            <input type="number" name="harga" value="{harga_val}" min="1" required>
            <label>Diskon (%):</label>
            <input type="number" name="diskon" value="{diskon_val}" min="0" max="99" required>
            <button type="submit">Hitung</button>
        </form>
        {hasil}
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
