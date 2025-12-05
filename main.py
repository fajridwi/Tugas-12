from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
        <h2>Nama Kelompok: Komputasi Awan 01-12</h2>
        <p><b>Nama Anggota Kelompok:</b></p>
        <p>1. Khusnia Fitri - 1203230030</p>
        <p>2. Muhammad Fajri Dwi Prasetya Subandi - 1203230076</p>
    """

if __name__ == "__main__":
    app.run()
