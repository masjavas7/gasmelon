# THE ATTENTION WAR — Otak Strategi (L0)

Ringkasan operasional dari dokumen pemilik "THE ATTENTION WAR
Master Edition" (Game of Attention & Friction Shifting
Strategy). Penanda sumber: Master Edition, dokumen pemilik;
disinkronkan 2026-12-20 (Fase 1 P0). Isi di sini parafrase
operasional, bukan salinan dokumen master; bila berbeda,
dokumen master pemilik yang menang untuk strategi, kontrak
repo yang menang untuk field dan gate mesin.

Lapis ini di atas semua skill: sebelum bible, jawab perhatian
siapa, berhenti karena apa, bertahan karena apa, berkomentar
karena apa, diteruskan karena apa, dan diukur dengan apa.
Viralitas adalah hasil yang tidak bisa dijanjikan; yang bisa
dirancang adalah janji yang jujur, ritme yang menahan, payoff
yang membayar, dan distribusi yang memberi nilai.

## Empat tahap perhatian

Stop (hook menghentikan scroll) -> Curiosity (alasan lanjut)
-> Retention (ritme, info bertahap, janji hook dibayar) ->
Reward (payoff emosional/informasi, penonton tidak ditipu).
Perhatian bukan satu metrik: terlihat, berhenti, membuka,
bertahan, merespons, meneruskan, dan bertindak adalah lapisan
berbeda; jangan membandingkan angka mentah lintas platform
tanpa definisi pengukurannya.

## Hook dan curiosity gap

Tipe: curiosity, contradiction, benefit, warning, story,
mystery, specificity, question. Rumus: masalah+konsekuensi,
anggapan+koreksi, hasil+mekanisme, cerita+pertanyaan,
pilihan+trade-off. Janji spesifik, dapat dipenuhi, terhubung
isi, tanpa klaim palsu.

`curiosity_gap` adalah pertanyaan terbuka yang membuat
penonton lanjut: apa yang belum diketahui, mengapa penting,
dan kapan jawabannya dibayar. Celah tanpa rencana pembayaran
adalah clickbait; celah yang dibayar tepat waktu adalah
retensi. Tulis celah dan titik bayarnya di brief sebelum
produksi, bukan sesudah edit.

## Friction (gesekan sehat)

Sumber: trade_off, experience_gap, resource_gap,
interpretation_gap, expectation_gap. Perbedaan perspektif
nyata yang dirumuskan adil; bukan konflik palsu, akun palsu,
tuduhan tanpa bukti, atau serangan identitas. Gesekan yang
sehat mengundang alasan dan pengalaman, bukan keributan.

## Reward payoff dan comment trigger

`reward_payoff` adalah kepuasan yang diterima penonton
karena bertahan: jawaban, pembalikan, kemenangan, atau
kejelasan yang dijanjikan hook. Payoff lemah membuat hook
terasa menipu walau angkanya naik sekali.

`comment_trigger` adalah pemicu komentar bermutu: pilihan
dua sisi yang adil, pertanyaan pengalaman, atau trade-off
yang memang bisa diperdebatkan. Hindari pertanyaan kosong
tanpa konteks dan umpan komentar yang jawabannya sudah
dikunci kreator. Komentar yang dicari adalah alasan,
pengalaman, dan koreksi, bukan sekadar jumlah.

## A-F-S-D Loop

Attention (hook/visual/janji) -> Friction (dilema/trade-off/
pertanyaan terbuka) -> Social Spread (Source, Amplifier,
Banter direncanakan) -> Distribution (kemasan per platform,
bukan salinan mentah). Sesudah rilis: data, komentar,
kesalahpahaman, tindak lanjut, satu variabel diuji.

## Attention brief wajib (fase 0, di master bible)

Audiens, janji konten, tipe hook, friction, pertanyaan
diskusi, rencana social spread, distribusi, metrik
keberhasilan. Ditegakkan `attention_gate` di checker lewat
`project.attention`. Field lama: `audience`, `promise`,
`hook_type`, `friction`, `discussion_question`, `metric`,
`anchor_line`, `next_episode_title`,
`binary_choice {a, b, payoff}`.

Field baru Fase 1 P0, wajib non-kosong saat gate menyala
(error bila hilang): `curiosity_gap`, `reward_payoff`,
`comment_trigger`, `distribution_pack`. Diperingatkan bila
hilang: `multiplication_plan`, `measurement_plan`.
`distribution_pack` boleh string, daftar, atau objek
non-kosong, misalnya kemasan per platform dan jadwalnya.

## Distribusi multi-platform

Satu ide, kemasan berbeda. Jangan menyalin materi yang sama
secara mentah ke semua platform: sesuaikan format, perilaku
audiens, dan tujuan tiap kanal. Video vertikal untuk
penemuan, versi panjang untuk kedalaman, teks/carousel untuk
diskusi dan simpanan, cuplikan untuk mengarahkan ke materi
utama. Caption dan judul tiap kemasan tidak menjanjikan hal
yang tidak ada di isinya.

Alur kerja: terbitkan konten utama, potong bagian yang tetap
berkonteks, buat ringkasan teks, arahkan audiens ke materi
lengkap bila relevan, kumpulkan pertanyaan yang muncul,
buat tindak lanjut dari kebutuhan nyata, lalu nilai performa
tiap platform terpisah. Periksa hak musik, gambar, dan
cuplikan sebelum distribusi; siapkan rencana moderasi
komentar; jangan spam lintas komunitas.

## Content multiplication

Satu episode melahirkan turunan bernilai beda (teaser,
cuplikan, poster, pertanyaan teori, recap, carousel,
checklist, tanya-jawab); bukan unggahan identik. Setiap
turunan wajib punya alasan keberadaan sendiri: sudut
pandang, kedalaman, format, audiens, tahap perjalanan
penonton, atau bukti yang berbeda. `multiplication_plan`
menulis turunan apa saja yang direncanakan sejak brief,
bukan improvisasi sesudah rilis. Menggandakan materi hanya
untuk mengejar volume dilarang; volume tanpa nilai baru
mengikis kepercayaan.

## Analytics, diagnosis retensi, eksperimen

`measurement_plan` menetapkan sebelum rilis: tujuan,
metrik utama sesuai tujuan, jendela ukur, dan keputusan apa
yang diambil dari hasilnya. Ukur sesuai tujuan: jangkauan
untuk awareness, CTR untuk klik, durasi tonton dan kurva
retensi untuk bertahan, komentar relevan/simpan/bagikan
untuk percakapan, tindak lanjut untuk konversi.

Diagnosis adalah hipotesis, bukan vonis. Jangkauan tinggi
tetapi retensi rendah berarti pembuka menarik namun isi
tidak membayar janji atau ritmenya lemah. CTR rendah dengan
impresi tinggi berarti kemasan janji perlu diuji. Komentar
tinggi tetapi bagikan rendah berarti topik memicu respons
namun belum layak diteruskan. Periksa data dan konteks
sebelum mengubah strategi.

Eksperimen mengubah satu variabel dalam satu waktu: tetapkan
variabel, metrik utama, dan kondisi awal; uji; bandingkan
pada periode yang masuk akal; catat hasil beserta
keterbatasannya; baru uji variabel berikutnya. Mengubah
hook, judul, thumbnail, dan jam rilis sekaligus membuat
sebab hasil tidak bisa dibaca. Analytics loop kembali
memperbarui bible dan brief episode berikutnya.

## Etika perhatian

Dilarang: konflik palsu, komentar atau dukungan palsu, akun
palsu, janji viral, klaim hasil pasti, tuduhan tanpa bukti,
potongan konteks yang mengubah makna, serangan identitas,
penyebaran data pribadi, dan menyembunyikan kepentingan
komersial yang relevan. Emosi dipakai proporsional:
takjub tanpa sensasi palsu, empati tanpa eksploitasi,
marah hanya pada ketidakadilan berbukti, takut hanya pada
risiko nyata, humor tanpa mempermalukan.

Etika yang sama mengikat hak karya: tokoh atau IP
berlisensi tanpa hak tidak dimonetisasi (gate IP di
checker), dan publikasi nonkomersial atasnya tetap
berisiko. Perhatian yang dibangun di atas pelanggaran
bukan aset, melainkan utang.

## Studi kasus reel referensi pemilik (2026-12-20)

Reel tempur vertikal fotorealistik tanpa dialog: hook
pengenalan tokoh + close-up wajah, potongan keras 1-3 detik
cut-on-action, kontras skala close-up/wide/aerial, debu dan
puing sebagai jembatan antar-klip generate, eskalasi skala
wajah->tinju->udara->beam, klimaks terlebar paling berwarna
di akhir, struktur ramah loop tanpa kartu penutup, musik
instrumental penggerak ritme. Pelajaran repo: klip tempur
boleh dipecah shot 1-3 detik dalam manifest beat, impact
cut menyembunyikan diskontinuitas generate, lingkungan
terkunci satu prompt, konsistensi kostum per segmen.

## Checklist sebelum rilis

Tujuan dan audiens jelas; hook dan curiosity gap tertulis;
janji realistis dan dibayar payoff; friction adil dan
comment trigger bermutu; distribution pack per platform
siap; multiplication plan bernilai beda; measurement plan
dan satu variabel eksperimen ditetapkan; hak karya dan
atribusi diperiksa; tidak ada konflik, komentar, atau janji
viral palsu.
