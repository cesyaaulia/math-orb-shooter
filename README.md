# 🎮 Math Orb Shooter 

Math Orb Shooter adalah game edukasi berbasis **Python dan Pygame** yang menggabungkan konsep **game arcade shooter** dengan **latihan matematika interaktif**. Pemain harus mengalahkan monster (orb) dengan cara menjawab soal matematika yang muncul secara real-time.

Proyek ini dikembangkan sebagai **Final Project mata kuliah Object-Oriented Programming (OOP)** dan berfokus pada penerapan konsep **Encapsulation, Inheritance, dan Polymorphism** dalam sebuah aplikasi game yang fungsional.

<div  align="center">
<img width="1202" height="948" alt="Image" src="https://github.com/user-attachments/assets/058d3914-9d6a-4425-ae58-229c0800c448" />
</div>

---

## 📌 Fitur Utama
- 🎯 Gameplay arcade shooter berbasis gelombang (Wave System)
- 🧮 Soal matematika dinamis (penjumlahan, pengurangan, perkalian, pembagian, dan mixed operation)
- 🔢 Sistem input jawaban berbasis teks
- ❤️ Sistem nyawa (Health / HP)
- 🏆 Sistem skor dan leaderboard (JSON)
- 📈 Tingkat kesulitan meningkat setiap wave
- 🎨 Interface dan aset sederhana menggunakan Pygame

---

## 🛠️ Teknologi yang Digunakan
- **Python 3**
- **Pygame**
- JSON (penyimpanan leaderboard)
- Platform: Windows / Linux / macOS

---

## 📂 Struktur Proyek
```
math-orb-shooter/
│
├── GAME.py                       # File utama game
├── assets/                       # Asset gambar dan suara
├── data/                         # Data penyimpanan game
│   ├── leaderboard.json          # Penyimpanan skor tertinggi (JSON)
│   └── highscore.txt             # Penyimpanan skor sederhana (fallback)
├── docs/                         # Dokumentasi proyek
│   └── Math_Orb_Shooter_Final_Project_Report.pdf
├── README.md                     # Dokumentasi repository
└── .gitignore
```

---

## ▶️ Cara Menjalankan Game
1. Pastikan **Python 3.x** sudah terinstall
2. Install library Pygame:
   ```bash
   pip install pygame
   ```
3. Clone repository ini:
   ```bash
   git clone https://github.com/cesyaaulia/math-orb-shooter.git
   ```
4. Masuk ke direktori proyek:
   ```bash
   cd math-orb-shooter
   ```
5. Jalankan game:
   ```bash
   python GAME.py
   ```

---

## 🎮 Cara Bermain
- Perhatikan soal matematika yang muncul di layar
- Ketik jawaban yang benar pada input box
- Jawaban benar akan menembakkan peluru ke monster terdekat
- Setiap monster yang dikalahkan menambah skor
- Jika monster menyentuh player, HP akan berkurang
- Game berakhir ketika HP habis

---

## 📖 Tujuan Proyek
Proyek ini bertujuan untuk:
- Mengimplementasikan konsep Object-Oriented Programming dalam studi kasus nyata
- Mengembangkan game edukatif berbasis matematika
- Melatih kemampuan logika, pemrograman, dan desain sistem
- Memenuhi tugas akhir mata kuliah Object-Oriented Programming

---

## 💾 Manajemen File Data (High Score)
Game ini menggunakan dua file untuk menyimpan skor pemain:

- **`leaderboard.json`**  
  Digunakan sebagai sistem leaderboard utama. File ini menyimpan daftar skor tertinggi pemain dalam format JSON dan ditampilkan langsung di dalam game.

- **`highscore.txt`**  
  Digunakan sebagai penyimpanan skor sederhana (fallback). File ini berfungsi sebagai cadangan atau penyimpanan skor tunggal.

Kedua file tersebut diletakkan di dalam folder **`data/`** agar data game terpisah dari kode program utama dan lebih mudah dikelola.

---

## 📄 Project Documentation
Dokumentasi lengkap proyek tersedia dalam format PDF pada repository ini:

📁 `docs/Math_Orb_Shooter_Final_Project_Report.pdf`

Dokumen tersebut berisi:
- Latar belakang dan perumusan masalah
- Tujuan dan manfaat aplikasi
- Desain sistem dan class diagram
- Implementasi konsep OOP (Encapsulation, Inheritance, Polymorphism)
- Hasil pengujian dan pembahasan
- Kesimpulan dan saran pengembangan

---

## 💻 Developer
**Group 5**

- **Axl Rafael Gladwin**  
  (24091397019)
- **Renita Dwi Setiyani**  
  (24091397098)
- **Achmad Hakim ALjumadi**  
  (24091397099)
- **Cesya Aulia Ramadhani**  
  (24091397121)
- **Muhammad Maulidul Ad’nan**  
  (24091397130)

---

*Terima kasih telah melihat dan menilai proyek Math Orb Shooter!*

