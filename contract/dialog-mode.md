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
- **narator_dialog_asli** (v1.19) — film narasi-led: narator
  finishing dan dialog asli native bergantian, boleh di dalam satu
  klip, diatur `clips[].audio_map` segmen bertimestamp. Satu
  jendela satu jalur suara; narator wajib diam selama jendela
  dialog asli; tumpang tindih lane suara >0,15 dtk = QC merah.
  Ini mode baku brief "narator pendongeng + dialog asli tokoh".

## Tabel keputusan

| Realisme | Genre/format | Bukti pilot dialog tersulit | Mode |
|---|---|---|---|
| Fotorealistik | Apa pun (termasuk superhero, folklore, micro-drama) | Belum ada / belum lulus | **voiceover** (default aman) |
| Fotorealistik | Apa pun | Lulus transkrip kata-per-kata + face-to-face + speaker lock | native boleh; hybrid boleh per klip |
| Fotorealistik | Apa pun | Gagal/UNVERIFIABLE | voiceover; native dilarang sampai pilot baru lulus |
| Stilisasi/anime/kartun | Dialog-led (micro-drama, komedi) | Belum ada | native boleh direncanakan, batch menunggu pilot |
| Stilisasi/anime/kartun | Dialog-led | Lulus transkrip kata-per-kata | native |
| Stilisasi/anime/kartun | Dialog-led | Gagal/UNVERIFIABLE | voiceover atau hybrid per klip; jangan paksa native |
| Apa pun | Narasi-led tanpa dialog tokoh | — | voiceover |
| Apa pun | Narasi-led + dialog asli tokoh (religi/sejarah/dokumenter/micro-drama) | Dialog asli terbukti transkrip | **narator_dialog_asli** |
| Fotorealistik | Narasi-led + dialog asli | Belum terbukti | Rencanakan narator_dialog_asli; pilot dialog + preflight transkripsi sebelum batch |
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

## Preservasi dialog asli (v1.19)

- Dialog asli generator adalah jiwa film: menghapus/memute total
  atau mengganti TTS klip berdialog native adalah deviasi yang
  wajib exception pemilik menyebut klip itu, bukan default
  voiceover. Default aman melindungi dari suara ganda, bukan
  menghapus dialog.
- `audio_map` lane: native_dialog|narator|tts|ambience|musik|
  hening_terencana. Segmen native_dialog final wajib
  transcript_status terverifikasi + korelasi_waveform >=0,90
  terhadap audio native sumber (`tools/audio_gate.py
  --korelasi-ref`).
- Narator: voice casting gate >=3 kandidat teks uji identik +
  vonis pemilik ber-hash sebelum narasi penuh; serak/berwibawa
  dari pemilihan voice + naskah kalimat pendek/jeda kata kunci,
  bukan pitch/gravel DSP (pitch shift >±5% = exception).
