# Contoh Narasi Episode (fiktif, tersanitasi)

Contoh isian artefak `narasi-micro-drama` untuk satu episode
60 detik = 6 klip × 10 detik portrait. Tokoh, tempat, dan dialog
fiktif; ganti dengan bible proyek sendiri. Contoh ini berhenti di
naskah terkunci — manifest dan prompt pack adalah pekerjaan
`kompilator-narasi-prompt`.

## 1. Kontrak seri — "Kunci Kos Ibu Ratna"

- **Logline:** Penjaga kos muda yang selalu dituduh lalai harus
  membuktikan ia tidak pernah membuka kamar penyewa, melawan ibu
  kos yang memegang semua kunci cadangan.
- **Core expectation:** penonton menunggu bukti siapa yang
  sebenarnya membuka kamar-kamar itu — dan pengakuan Ibu Ratna.
- **Pleasure point:** orang kecil yang diremehkan terbukti benar
  selapis demi selapis, dibayar tunai tiap loop.
- **Loop arc episode 1–4:** tuduhan → bukti pertama → jebakan
  kunci → pengakuan sebagian.
- **Tema:** kepercayaan tidak dibuktikan dengan kata, tetapi
  dengan siapa yang berani menyerahkan kuncinya.
- **Aturan dunia:** satu lokasi kos, tidak ada tokoh kaya
  penyelamat, rahasia hanya terungkap lewat bukti terlihat,
  dialog Bahasa Indonesia sehari-hari.
- **Series engine:** tiap episode satu kamar, satu barang hilang,
  satu tuduhan; kunci cadangan selalu jadi pertanyaan.

Kartu dramatik ringkas:

- **Sari (24, penjaga kos):** want = namanya bersih dan tetap
  bekerja; need = berani menolak diperlakukan bersalah; luka =
  pernah dipecat karena tuduhan tanpa bukti; strategi bertahan =
  mencatat segalanya di buku kecil. Kalimat jangkar: "Saya catat,
  Bu." Objek jangkar: buku catatan bersampul cokelat.
- **Ibu Ratna (58, ibu kos):** want = kos tetap dipercaya
  penyewa; need = mengakui ia sendiri yang ceroboh; yang ia
  pertahankan = wibawa di depan penyewa; ia merasa benar karena
  "penjaga kos memang harus dicurigai dulu".

## 2. Promise ledger (awal episode 1)

| ID | Janji | Ditanam | Siapa tahu/curiga | Batas bayar | Payoff | Status |
|---|---|---|---|---|---|---|
| P01 | Siapa membuka kamar 3? | Ep1-K1 | Penonton curiga Ibu Ratna; Sari tidak tahu | Ep4 | Pengakuan sebagian | terbuka |
| P02 | Isi buku catatan Sari | Ep1-K2 | Sari tahu pasti; Ibu Ratna curiga | Ep2 | Bukti jam kunci dipinjam | terbuka |
| P03 | Kunci cadangan kedua | Ep1-K5 | Ibu Ratna tahu pasti; penonton curiga | Ep3 | Kunci ditemukan di laci | terbuka |

## 3. Matriks knowledge–belief (rahasia P01)

Kebenaran cerita: Ibu Ratna membuka kamar 3 untuk mengambil
dokumennya yang tertinggal, lalu lupa mengunci lagi.

| Tokoh | Awal Ep1 | Akhir Ep1 | Beat penyebab perubahan |
|---|---|---|---|
| Sari | tidak tahu | curiga | K4: melihat gantungan kunci basah padahal hujan baru reda |
| Ibu Ratna | tahu pasti | tahu pasti | — (ia menyembunyikan, bukan lupa fakta) |
| Doni (penyewa kamar 3) | yakin Sari pelakunya | ragu | K6: Sari menunjukkan catatan jam |

## 4. Episode contract — Episode 1 "Kamar 3 Terbuka"

- **Hook visual:** pintu kamar 3 terbuka sendiri tertiup angin,
  Doni berdiri di ambang dengan koper terbuka.
- **Hook verbal:** Doni: "Barang saya hilang. Kuncinya cuma di
  kamu, kan?"
- **Konflik utama:** Sari dituduh; ia harus membuktikan tanpa
  menuduh balik Ibu Ratna di depan penyewa.
- **Eskalasi:** tuduhan → Ibu Ratna membela wibawa kos dengan
  mengorbankan Sari → Sari menemukan petunjuk fisik → pilihan
  dilema: membuka catatan berarti mempermalukan Ibu Ratna.
- **Reversal:** catatan Sari membuktikan kunci cadangan dipinjam
  jam 14.00 — bukan oleh Sari.
- **End hook:** gut punch emosional — Ibu Ratna melihat buku
  catatan itu dan untuk pertama kali memanggil "Sari", bukan
  "kamu". (Rotasi: Ep2 cliffhanger peristiwa, Ep3 pertanyaan
  tertinggal.)
- **Kewajiban waris:** P01 diperdalam, P02 dibayar sebagian,
  P03 ditanam. Episode 2 wajib membuka isi catatan jam 14.00.
- **Value turn episode:** Sari diremehkan dan terancam dipecat →
  Sari memegang bukti dan Ibu Ratna yang terancam wibawanya.

## 5. Hook lab (tiga formula, satu dipilih)

1. Gambar + dialog bertentangan: Sari menyapu tenang, Doni
   berteriak barangnya hilang. — Kuat, tetapi tuduhan belum
   spesifik.
2. **Tuduhan yang sudah terjadi (dipilih):** pintu terbuka, koper
   terbuka, "Kuncinya cuma di kamu, kan?" — pertanyaan spesifik
   dalam 2 detik, langsung menanam P01.
3. Objek + pertanyaan: close-up gantungan kunci basah. — Bagus
   untuk cover, terlalu lambat untuk hook verbal episode 1.

## 6. Kartu beat per klip

Dialog terkunci kata-per-kata; estimasi dari
`tools/estimate_speech.py --mode dialog` (angka ilustratif,
kalibrasi pilot sendiri).

### K1 — Tuduhan (hook)
- State masuk: pagi, Sari menyapu lorong; Doni keluar kamar 3.
- Tujuan/hambatan: Doni menuntut jawaban; Sari belum tahu apa-apa.
- Dialog: DONI: "Barang saya hilang. Kuncinya cuma di kamu, kan?"
  (±2,6 dtk). Sari diam, sapu berhenti — diam sah, jangkar fisik.
- Value turn: keamanan Sari runtuh; pengetahuan penonton naik.
- Risiko: pintu bergerak + dua wajah — sedang. Vonis: wajib.

### K2 — Buku catatan
- State masuk: Ibu Ratna masuk lorong, penyewa lain mengintip.
- Dialog: IBU RATNA: "Sari, jelaskan sekarang juga." (±1,8 dtk)
  SARI: "Saya catat, Bu. Semua kunci saya catat." (±2,4 dtk)
- Value turn: relasi — Sari melawan dengan bukti, bukan emosi;
  P02 ditanam.
- Risiko: tiga wajah aktif — penyewa hanya siluet pintu. Wajib.

### K3 — Pengorbanan wibawa
- Dialog: IBU RATNA: "Kalau tidak ketemu, kamu berhenti besok."
  (±2,2 dtk). Sari menunduk, buku catatan ditekan ke dada.
- Subtext: Ibu Ratna melindungi nama kos, bukan mencari kebenaran
  (unsaid); ia tidak sanggup mengaku ceroboh (unsayable).
- Value turn: status Sari jatuh; pilihan menyempit. Wajib.

### K4 — Petunjuk fisik (visual, tanpa dialog)
- Sari melihat gantungan kunci cadangan di meja Ibu Ratna: basah,
  padahal hujan reda sejak subuh dan Sari tidak keluar.
- Beat diam sah: napas berhenti, tangan tidak menyentuh kunci,
  ia memotret dengan mata lalu mundur. Makna dibawa properti.
- Value turn: pengetahuan Sari naik (tidak tahu → curiga, P01
  diperdalam). Risiko rendah. Wajib.

### K5 — Dilema
- Dialog: SARI (pelan, ke diri sendiri di depan pintu Ibu Ratna):
  "Kalau saya buka, Ibu yang malu." (±2,0 dtk) Tangannya terangkat
  untuk mengetuk, lalu turun. Ia memilih jalan lain: menunjukkan
  catatan ke Doni dulu.
- Value turn: pilihan aktif + harga — Sari menolak menang dengan
  mempermalukan. P03 ditanam: kunci kedua terlihat di laci
  setengah terbuka. Wajib.

### K6 — Reversal + end hook
- Dialog: SARI: "Jam dua, kunci dipinjam. Bukan saya, Mas."
  (±2,2 dtk) Doni membaca catatan, wajahnya berubah (yakin →
  ragu). Ibu Ratna tiba di belakang mereka, melihat buku itu.
- End hook gut punch: IBU RATNA (lirih): "Sari..." — sapaan
  berubah pertama kali; potong di wajah Sari yang menoleh.
- Value turn: kuasa berbalik; P02 dibayar sebagian, kewajiban
  Ep2 jelas. Wajib.

Klip yang dibuang saat penyusunan: Sari berjalan mengambil sapu
(tanpa value turn, risiko retensi) dan penjelasan aturan kos oleh
Ibu Ratna (eksposisi) — keduanya tidak masuk daftar generate.

## 7. Voice bible + line book (ringkas)

- **Sari:** register sopan pendek, sapaan "Bu/Mas", partikel
  hampir tidak ada saat tegang, kalimat jangkar "Saya catat, Bu",
  tidak pernah berteriak, menghindar dengan menunjukkan bukti.
  Contoh dilarang: "Pokoknya bukan saya, titik!" (terlalu
  defensif untuk strateginya).
- **Ibu Ratna:** kalimat perintah pendek, sapaan "kamu" ke Sari
  (berubah jadi "Sari" hanya di K6 — perubahan itu value turn),
  partikel "lho" saat terkejut, marah dengan ultimatum, tidak
  pernah meminta maaf langsung.
- **Doni:** cepat, partikel "kan/dong", menuduh dalam bentuk
  pertanyaan, melunak dengan diam bukan kata.

Uji tukar line book: baris "Kalau tidak ketemu, kamu berhenti
besok" tidak mungkin diucapkan Sari; baris "Saya catat, Bu" tidak
mungkin diucapkan Ibu Ratna. Lolos.

## 8. Checker narasi dan cold-viewer (hasil)

Checker: payoff sebelum setup — tidak ada; janji lewat batas —
tidak ada; pertanyaan tanpa ledger — tidak ada; pengetahuan di
luar matriks — tidak ada (Sari hanya curiga di K4, belum menuduh);
end hook terhubung reversal — ya (buku catatan K6); klip tanpa
value turn — dua klip dibuang sebelum generate; dialog melebihi
anggaran — tidak, terpadat K2 ±4,2 dtk ucap dari 10 dtk; pembicara
terdaftar voice bible — ya; properti berubah tanpa beat — kunci
basah K4 adalah beat penyebabnya; rotasi end hook — Ep1 gut
punch, Ep2/Ep3 direncanakan berbeda.

Cold-viewer: penonton dingin bisa menyebut tujuan Sari (membersih-
kan nama tanpa mempermalukan Ibu Ratna), perubahan tiap klip,
pertanyaan yang ingin dijawab (siapa meminjam kunci jam dua, dan
mengapa Ibu Ratna memanggil "Sari"), dan alasan lanjut. Dialog
yang terasa eksposisi: tidak ada; satu-satunya penjelasan aturan
kos sudah dibuang di kartu beat. Gate lolos — paket narasi siap
diserahkan ke `kompilator-narasi-prompt` tanpa mengubah dialog,
urutan beat, atau status pengetahuan.
