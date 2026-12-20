# Pelajaran 2026-12-20 — Agent tidak mengimplementasikan repo sendiri

Tiga kegagalan berurutan dalam satu malam, semuanya aturan repo
sudah ada sebelum kegagalan terjadi:

1. Pilot 4 genre text-to-video murni tanpa keyframe — melanggar
   keyframe-first `sutradara-film`; vonis pemilik: gagal total,
   sangat terlihat AI.
2. Keyframe folklore skala salah dua kali — petani pembanding
   terlalu besar, lalu padi foreground raksasa merusak skala;
   aturan skala berbatas tubuh belum dijalankan sebagai uji ukur.
3. Desain pilot dialog 3 baris dibuat dari prosa bebas tanpa
   membaca skill narasi/kompilator dan tanpa menjalankan
   checker/estimator — agent melewati gerbang mesin repo sendiri.

Akar masalah jujur: bukan repo kekurangan aturan, melainkan agent
mengandalkan ingatan dan prosa, lalu generate sebelum gerbang
repo dijalankan. Koreksi pemilik yang menyeimbangkan: pilot
dialog 3 baris itu sendiri TIDAK gagal — dialog tersampaikan
utuh dalam 10,03 dtk di Omni Flash — sehingga aturan kaku
"maks 2 baris" ternyata terlalu sempit dan direvisi menjadi
anggaran timing terukur (v1.16.0): 3 baris pendek ≤8 kata sah
bila estimator+reaksi muat jendela 10 dtk, face-to-face wajib,
rate terkalibrasi bukti pilot.

Aturan untuk agent berikutnya (gerbang pra-generate README/
AGENTS): baca skill relevan tugas, susun manifest, checker +
estimator hijau, prompt hanya dari compiler, catat bukti
preflight sebelum bakar kredit. Checker merah = generate
dilarang. Mengakali gerbang adalah kegagalan agent, bukan
kegagalan repo atau generator.
