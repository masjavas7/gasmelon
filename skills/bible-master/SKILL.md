---
name: bible-master
description: "Fase pra-produksi wajib sebelum naskah, manifest, dan generate: master bible proyek (pesan, aturan dunia, keadilan antagonis, arc, ledger janji/luka) dan character sheet semua tokoh, grup figuran, lokasi, dan properti kunci dengan passport verbatim, voice bible, QC siluet anti-tertukar, dan hash sheet terkunci. Pakai saat memulai serial/film baru, menambah tokoh/zona, atau mengganti wajah/kostum tokoh. Jangan pakai untuk menulis dialog episode (pakai narasi-micro-drama), koreografi tempur (pakai tempur-sinematik), atau generate video langsung tanpa bible lolos gerbang."
---

# BIBLE MASTER — Bible dan Sheet Dulu, Baru Naskah

Canon proyek tinggal di master bible pemilik, bukan di skill
ini. Skill ini mengunci urutan kerja: tidak ada naskah episode,
manifest, atau generate sebelum bible dan sheet lolos gerbang.
Bukti produksi 2026-12-20: 12 klip tanpa retake karena sheet
semua tokoh dibuat dan dikunci sebelum pilot; kegagalan yang
tersisa (motivasi antagonis, aturan tersirat, luka tanpa
akibat) semuanya lahir di bible yang belum lengkap.

> **Presedensi:** keselamatan & izin pemilik > `AGENTS.md` >
> skill ini dengan master bible proyek sebagai sumber fakta
> canon > `standar-produksi-video` > contoh bertanggal.

## Kontrak pemakaian

- **Input wajib**: brief/logline pemilik, daftar tokoh dan
  zona, foto referensi wajah bila tokoh memakai wajah nyata,
  keputusan format (rasio, durasi klip, jumlah klip).
- **Keluaran wajib**: file master bible proyek; character
  sheet tiap tokoh bernama, group sheet figuran, location
  sheet tiap zona, prop sheet properti kunci; passport +
  voice bible verbatim per tokoh; sha256 tiap sheet tercatat
  di manifest (`project.bible_gate=true`,
  `project.master_bible.file`).
- **Larangan mutlak**: generate pilot sebelum sheet tokoh
  utama + antagonis lolos QC; mengganti wajah/kostum terkunci
  tanpa sheet versi baru + hash baru; passport ditulis ulang
  bebas per klip (wajib salin verbatim dari bible).
- **Gerbang lolos**: checker manifest dengan `bible_gate` dan
  `story_clarity_gate` menyala tanpa error; QC siluet di bawah
  lolos; pemilik menyetujui sheet tokoh utama.

## Isi master bible (urutan wajib)

1. **Pesan satu kalimat** dan harga permanen yang membuktikannya.
2. **Aturan dunia eksplisit** (`project.world_rule`): pernyataan
   + `carrier_line_id` dialog di 3 klip pertama. Aturan yang
   hanya tersirat visual = belum ada.
3. **Keadilan antagonis** (`project.antagonist_justice`):
   kenapa antagonis merasa benar, dibawa dialog awal. Antagonis
   tanpa keadilan terbaca penakluk biasa.
4. **Tokoh**: want, need, luka, action signature, kalimat
   jangkar, voice bible, beat keraguan hero, kemenangan
   pendukung tier-B, ledger luka/kerusakan yang berakibat.
5. **Zona/geografi**: denah sumbu, sisi layar tiap kubu,
   jembatan antar-zona (establishing atau sound bridge).
6. **Palet, cahaya termotivasi, motif musik** satu instrumen.
7. **Ledger janji**: cliffhanger, benda di tangan musuh,
   pertanyaan terbuka per episode.

## Character sheet (gerbang gaya)

- Satu sheet per tokoh bernama: panel depan full-body, profil,
  belakang, portrait, detail emblem/senjata, strip palet.
- **QC siluet anti-tertukar**: tiap tokoh beda di minimal tiga
  sumbu (penutup kepala/rambut, warna kostum, usia/postur,
  aksesori/senjata). Dua tokoh berbagi warna jubah wajib beda
  bentuk (mis. belah vs utuh robek).
- Wajah nyata pemilik: sheet dibuat dari foto referensi;
  ciri khas (kacamata, goatee) dipertahankan apa adanya,
  bukan diubah jadi aksesori fantasi tanpa izin pemilik.
- Figuran: group sheet + `group_lock.headcount_exact`;
  passport memuat "exactly N".
- Lokasi/properti kunci: location/prop sheet dengan
  geography lock; zona tanpa sheet = zona belum boleh dipakai.
- Sheet lolos = file + sha256 masuk manifest; ganti sheet =
  versi baru, hash baru, pilot ulang klip tersulit tokoh itu.

## Sheet fotorealistik (mode `realism_mode: fotorealistik`)

Bila proyek/genre mengadopsi `realisme-sinematik`, sheet tokoh
fotorealistik bukan sheet stilisasi: isinya **foto keyframe lolos
mata pemilik** (file + sha256 + siapa menyetujui + kapan, tercatat di
bible/manifest) ditambah **ciri manusiawi stabil** tertulis (umur
terbaca, wajah/asimetri wajar, kulit hidup, dua-tiga ciri khas
manusiawi) dan **pakaian terkunci** persisnya (kain, warna, noda,
cara digulung/dipakai; tanpa teks/logo pada pakaian). Sheet
stilisasi (panel kartun/anime, emblem fantasi, material makhluk)
hanya sah untuk genre non-realisme; memakainya sebagai referensi
tokoh fotorealistik adalah cacat hulu. Setiap tokoh yang muncul
berulang — termasuk rival/villain — wajib sheet fotorealistiknya
sendiri; tokoh tanpa aset dikarang generator menjadi arketipe
generik. Desain manusia biasa dan gate IP visual pra-generate
mengikuti `realisme-sinematik` Bagian 2. Cara membuat still/sheet
itu sendiri (staging, skala terukur, panel, keyframe) milik
`still-keyframe-storyboard`; bible menetapkan isi wajibnya.

## Urutan fase

Bible -> sheet semua tokoh/zona -> naskah -> manifest
(`bible_gate` + `story_clarity_gate` menyala) -> checker ->
pilot klip tersulit -> batch. Fase tidak dilompati; kuota
generate tidak dipakai untuk menambal bible yang bolong.

## Fase 0 Attention War (sebelum bible)
Attention brief wajib lebih dulu: audiens, janji, hook_type, friction, anchor_line, binary_choice a/b/payoff, next_episode_title, discussion_question, metric. Tanpa itu bible tidak dimulai; `attention_gate` menegakkan.
