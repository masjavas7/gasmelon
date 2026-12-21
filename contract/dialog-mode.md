# Mode Dialog — Tabel Keputusan Tunggal

Satu-satunya penentu mode dialog. Skill genre/realisme/micro-drama
merujuk ke sini; default dialog di skill mana pun yang bertabrakan
dengan file ini gugur. Mode dipilih per proyek dan dicatat di
manifest (`dialogue_mode` + fallback per klip) sebelum pilot.

## Mode

- **native** — dialog diucapkan generator di dalam klip; bibir,
  suara, face-to-face, dan speaker lock semua di dalam klip.
- **voiceover** — dialog/narasi direkam/digenerate terpisah dan
  dipasang di finishing; tokoh dalam frame tidak berbicara
  (mulut tertutup), ambience generator menjadi bed di bawahnya,
  subtitle mengikuti voiceover terucap.
- **hybrid** — sebagian klip native, sebagian voiceover, ditetapkan
  per klip di manifest sebelum generate; bukan campuran dua jalur
  dalam satu klip.

## Tabel keputusan

| Realisme | Genre/format | Bukti pilot dialog tersulit | Mode |
|---|---|---|---|
| Fotorealistik | Apa pun (termasuk superhero, folklore, micro-drama) | Belum ada / belum lulus | **voiceover** (default aman) |
| Fotorealistik | Apa pun | Lulus transkrip kata-per-kata + face-to-face + speaker lock | native boleh; hybrid boleh per klip |
| Fotorealistik | Apa pun | Gagal/UNVERIFIABLE | voiceover; native dilarang sampai pilot baru lulus |
| Stilisasi/anime/kartun | Dialog-led (micro-drama, komedi) | Belum ada | native boleh direncanakan, batch menunggu pilot |
| Stilisasi/anime/kartun | Dialog-led | Lulus transkrip kata-per-kata | native |
| Stilisasi/anime/kartun | Dialog-led | Gagal/UNVERIFIABLE | voiceover atau hybrid per klip; jangan paksa native |
| Apa pun | Narasi-led (edukasi, iklan narator) | — | voiceover |
| Apa pun | Tanpa dialog (aksi/atmosfer murni) | — | voiceover (ambience saja) / tanpa jalur dialog |

## Aturan penentu

1. **Default aman fotorealistik = voiceover.** Native fotorealistik
   hanya sesudah pilot klip dialog tersulit lulus transkrip
   kata-per-kata terhadap line book terkunci, plus face-to-face dan
   non-pembicara mulut tertutup terbukti di frame jendela dialog.
   Keputusan tertulis pemilik saja tidak menggantikan bukti pilot;
   pemilik boleh memaksa (forced-pass) hanya sebagai deviasi
   berlabel tercatat di manifest, bukan lolos bersih.
2. Bukti pilot berlaku untuk kombinasi generator + realisme +
   bahasa yang sama. Ganti generator/model/bahasa = bukti gugur,
   pilot dialog diulang sebelum native dipakai lagi.
3. Alat transkripsi tak terbukti ada di preflight = bukti pilot
   tidak bisa dihasilkan = native tidak boleh dipilih.
4. Hybrid ditetapkan per klip sebelum generate di `audio_ledger`
   (jalur terencana tiap klip); mengubah jalur sesudah generate
   mengikuti aturan TTS/exception di bawah.

## Larangan suara ganda

- Satu klip, satu jalur suara dialog. Klip dengan dialog native
  yang terbukti ada tidak boleh diberi narator/TTS/voiceover
  tempelan di atasnya — dalam rakitan mana pun, termasuk rakitan
  ulang (no-carryover-mix: rakitan baru dibangun dari
  `audio_ledger`, bukan mewarisi mix lama).
- Dua lapisan suara dialog dalam satu klip final = QC merah,
  rakitan ditolak.

## TTS/narator tempelan: exception sempit

TTS/narator tempelan hanya boleh bila SEMUA terpenuhi:

1. Klip terbukti dialognya kosong atau salah kata (bukti transkrip/
   audio gate terlampir di manifest, bukan kesan dengar sepintas).
2. Exception pemilik tercatat di `audio_ledger` untuk klip itu:
   siapa menyetujui, kapan, alasan, teks persis yang diucapkan.
3. Jalur native klip itu dimatikan/diganti, bukan ditumpuk.
4. Exception tidak menular ke klip lain dan tidak terbawa ke
   rakitan berikutnya tanpa dicatat ulang dari ledger.

## UNVERIFIABLE memblokir

- Transkrip dilewati, alat tak terpasang, hasil ambigu, atau audio
  tak bisa diperiksa = UNVERIFIABLE pada aspek wajib: memblokir
  label final dan memblokir klaim dialog lulus. Bukan peringatan.
- Klip UNVERIFIABLE tidak boleh "dianggap native lulus" dan tidak
  boleh ditambal TTS tanpa bukti kosong/salah kata di atas.
- Jalan keluar hanya: buktikan (pasang/jalankan alat bukti),
  ganti mode ke voiceover terencana, atau forced-pass pemilik
  berlabel deviasi di manifest.

## Pencatatan wajib di manifest

`dialogue_mode`, bukti pilot (hash klip pilot + hasil transkrip),
fallback per klip, dan `audio_ledger` per klip: jalur terencana,
jalur aktual, exception TTS bila ada. Rakit mencetak tabel jalur
audio; jalur aktual ≠ terencana tanpa exception = rakitan ditolak.
