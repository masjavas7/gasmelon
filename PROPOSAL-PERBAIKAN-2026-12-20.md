# PROPOSAL PERBAIKAN REPO — dari Bottleneck Produksi Episode 1

Tanggal: 2026-12-20
Status: PROPOSAL, menunggu persetujuan pemilik per poin.
Sumber bukti: produksi Reruntuhan Senyap Episode 1
"Serangan yang Sama" (12 klip direncanakan, 11 klip generate,
klip 12 animasi pengganti lalu dipotong pemilik langsung ke
kredit). Setiap poin menyebut bottleneck terukur yang
melahirkannya. Tidak ada poin yang diterapkan sebelum pemilik
menyetujui.

## P0 — menghabiskan kuota / merusak hasil

### P0-1. Kunci kuota di mesin, bukan di instruksi

Bottleneck: worker video klip 11 membuat 2 take tanpa izin
retake; kuota instruksi habis dan klip 12 tidak kebagian
generate. Larangan prosa tidak cukup.

Usulan:
- Ledger kuota per instruksi pemilik di manifest/proyek:
  `quota.total`, `quota.used`, `quota.retakes_authorized`.
- Tool generate wajib memeriksa ledger sebelum generate dan
  menolak take yang melebihi kuota atau retake tanpa izin
  tertulis pemilik.
- Setiap attempt tercatat otomatis dengan hasil dan sisa kuota.
- Checker memvalidasi konsistensi ledger vs attempts.

### P0-2. Gerbang transkrip per klip sesudah generate

Bottleneck: dialog klip 9 ("Naiklah. Angin tidak
menyembunyikanmu.") dan klip 11 ("Gerakan pertamamu selalu
jujur.") tidak terdengar di audio; baru ketahuan saat transkrip
finishing. Klip 8 ambigu ("mundur" terdengar "mondur").

Usulan:
- Sesudah tiap klip generate, ASR lokal mentranskrip audio dan
  membandingkan baris naskah klip itu.
- Baris hilang/ambigu = status klip merah saat itu juga, masuk
  antrean vonis telinga pemilik sebelum batch lanjut.
- Kamus ASR nama canon per proyek (mis. Masjavas, Wira, Ki
  Jagat) agar salah dengar nama tidak jadi vonis palsu.
- Subtitle final hanya boleh diklaim mengikuti audio untuk
  baris yang lolos gerbang ini; sisanya ditandai mengikuti
  naskah.

### P0-3. Budget prompt adaptif dan bukti hukum ter-render

Bottleneck: margin prompt 10 klip hanya 4-71 karakter dari
batas 3.800; hukum tempo manifest semula tidak ikut ter-render
ke prompt sehingga generator tidak pernah menerimanya.

Usulan:
- Renderer kompresi adaptif resmi: bagian non-kritis dipadatkan
  otomatis sebelum hukum kritis terancam terpotong.
- Peringatan keras margin <150 karakter; passport tokoh versi
  ringkas terstandar di kontrak.
- Setiap hukum manifest (tempo, dialog kilat, tempur udara,
  jarak, kontinuitas) wajib punya bukti baris ter-render,
  diuji unit test renderer per hukum.

### P0-4. Estimasi tuturan dialog kilat

Bottleneck: enam baris naskah harus dipendekkan karena ambang
estimasi baris tempur 2,0 dtk lahir sebelum dialog bergerak;
kalimat jangkar berubah bentuk.

Usulan:
- Baris dialog kilat yang menumpang pertukaran (segmen
  sangat_cepat ber-impact, altitude udara/jatuh) boleh estimasi
  maks 2,5 dtk.
- Baris dialog diam/tanah tetap maks 2,0 dtk.
- Checker membedakan kedua kelas baris dari field manifest,
  bukan dari teks.

## P1 — kualitas gambar berulang meleset

### P1-5. Teks kostum tidak garbled

Bottleneck: teks MASJAVAS di kaos garbled/tidak terbaca di
banyak frame dekat (mis. "NASJAVAS", "MAA...AVAS").

Usulan:
- Aturan teks kostum: wajib terbaca hanya di shot medium;
  close-up generator dilarang mengarang huruf.
- Opsi teks ditempel deterministik pasca-produksi seperti
  thumbnail.
- QC frame per klip dengan OCR teks kostum bila shot medium.

### P1-6. State kecil wajib terbaca

Bottleneck: retak kacamata dan mata tertutup sering tidak
terlihat; sisi layar tertukar sesaat di klip 1 dan 11.

Usulan:
- Ledger kerusakan wajib penanda visual minimum: perubahan
  state penting dibuktikan close-up insert terencana di klip
  berikutnya.
- QC sambungan per klip: deteksi posisi/sisi tokoh antar-klip,
  bukan hanya contact sheet akhir.
- Beat mata tertutup/retak ditulis sebagai framing wajib, bukan
  fakta fisik sampingan.

### P1-7. Sheet visual ekspor panel transparan

Bottleneck: animasi pengganti klip 12 dari crop sheet panel
campuran terlihat tempelan, tepi cutout putih kasar.

Usulan:
- Standar sheet tokoh: selain panel gabungan, ekspor PNG
  transparan terpisah per pose utama.
- Sheet zona ekspor latar bersih tanpa panel.
- Hash tiap ekspor masuk manifest seperti sheet utama.

## P2 — kebersihan sistem

### P2-8. Gerbang tidak berlaku dinyatakan eksplisit

Bottleneck: hero_kilat_gate dan ensemble_gate selalu
memperingatkan pada serial yang memang tidak memakainya;
warning berarti tenggelam.

Usulan: manifest boleh menyatakan gerbang `not_applicable`
dengan alasan genre; checker tidak memperingatkan gerbang itu.

### P2-9. Angka QC terikat hash file

Bottleneck: loudnorm.json tersimpan adalah pengukuran lama
(-15,26 LUFS) yang tidak sama dengan file final (-14,59 LUFS).

Usulan: setiap pengukuran QC wajib timestamp + sha256 file yang
diukur; laporan menolak angka yang hash-nya tidak cocok dengan
file final.

### P2-10. Uji rakitan otomatis

Bottleneck: kartu kredit animasi 3,1 dtk membuat total 123,2
dtk; frame hitam +-2 frame di transisi kredit.

Usulan: tool rakit menguji durasi total persis target, deteksi
frame hitam di sambungan, dan loudness/true peak file hasil
sebelum dinyatakan final.

### P2-11. Jalur resmi klip pengganti darurat

Bottleneck: kuota generator habis (403) di klip terakhir;
animasi still pengganti kualitasnya jauh di bawah generate dan
akhirnya dipotong pemilik langsung ke kredit.

Usulan:
- Skill finishing memuat jalur darurat resmi: kapan animasi
  still boleh menggantikan generate, standar kualitas minimum
  (tanpa tepi cutout kasar, dialog hanya subtitle ditandai),
  dan kapan lebih baik memotong klip langsung ke kredit.
- Keputusan potong/ganti dicatat di manifest sebagai vonis
  pemilik.

## Urutan penerapan yang disarankan

1. P0-1 kunci kuota, P0-2 gerbang transkrip, P0-3 budget
   prompt — mencegah kehilangan kuota dan kejutan finishing.
2. P0-4 estimasi dialog kilat — mengembalikan kebebasan naskah.
3. P1-5 s.d. P1-7 — kualitas gambar dan aset.
4. P2-8 s.d. P2-11 — kebersihan sistem dan jalur darurat.

Setiap poin yang disetujui diterapkan sebagai versi repo
berikutnya lengkap dengan checker, unit test, changelog, dan
sinkronisasi skill terpasang. Push hanya atas instruksi pemilik.
