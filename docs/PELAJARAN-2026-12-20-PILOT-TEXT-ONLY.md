# Pelajaran 2026-12-20 — Pilot text-only tanpa keyframe

Catatan pembelajaran resmi repo. Ditulis sesudah vonis pemilik
atas pilot empat genre (folklore-epik, komedi-laga, anime-laga,
superhero) yang digenerate lewat Google Flow pada 2026-12-20.

## Kejadian

Empat klip pilot, satu per genre, digenerate text-to-video
murni dari prompt hasil render manifest contoh, model termurah
(Veo 3.1 Lite, 10 kredit/klip, 8 detik, 720×1280), total
40 kredit. Tidak ada keyframe foto realistis, tidak ada
`reference_file`, tidak ada `first_frame`. Manifest contoh
mematikan gate (`character_lock_gate`/`ensemble_gate`/
`continuity_gate` tidak menyala) dan menekan peringatannya
dengan `not_applicable`, sehingga checker hijau dan prompt
ter-render tanpa satu pun bahan visual.

## Vonis pemilik

Pilot masih jauh dari yang diinginkan; hampir semua sangat
terlihat AI, dan itu berarti gagal total. Raksasa seharusnya
manusia yang sangat realistis, bukan kartun atau patung batu:
yang membedakan hanya ukurannya yang sangat besar. Daya
tariknya adalah terlihat sangat mirip manusia asli dan sangat
realistis, bukan terkesan AI. Kata kuncinya: jangan sampai
terlihat AI.

Diagnosis per klip menguatkan vonis itu: folklore menjadi
patung batu berlumut berotot (prompt memang memerintahkan
"moss-covered stone giant"); anime menyerupai tokoh berlisensi
yang sudah dikenal (gagal gate IP visual); superhero menjadi
robot zirah dengan petir dan teks gibberish; komedi paling
manusiawi tetapi kostum, wajah, dan fisika berubah-ubah.

## Akar masalah

Dua lapis, dan keduanya harus diakui:

1. **Kepatuhan agent.** Aturan keyframe-first sudah ada di repo
   (`sutradara-film`: Still-First → Image-to-Video, verifikasi
   wajah dan kostum terhadap `reference_file`, baru generate
   dengan gerakan kamera ringan). Agent tidak
   mengimplementasikannya: generate hanya lewat teks. Repo ini
   memiliki banyak aturan; problemnya agent tidak membacanya
   saat generate.
2. **Penegakan repo.** Aturan itu terkubur di dalam satu skill
   dan gate-nya opt-in: manifest bisa mematikan gate, menekan
   peringatan, dan tetap hijau. Kewajiban generate tidak
   dijelaskan di pintu depan repo, sehingga agent lain yang
   git clone dan install bisa mengulangi kesalahan yang sama
   tanpa pernah tahu ada yang wajib.

Kuota 40 kredit terbakar untuk klip yang sejak awal tidak
memenuhi syarat hasil yang diharapkan. Itu pemborosan yang
seharusnya dicegah gerbang, bukan disesali sesudahnya.

## Perbaikan yang dipasang (1.14.0)

- **Protokol wajib generate di pintu depan** `README.md` dan
  `AGENTS.md`: agent wajib membaca ulang aturan repo sebelum
  generate dan mentaatinya; prompting disusun dulu, semua
  bahan disiapkan dulu, keyframe foto realistis lolos QC mata,
  checker hijau, baru image-to-video. Dilarang text-to-video
  klip tokoh fotorealistik dan membakar kuota coba-coba.
- **Skill baru `realisme-sinematik`**: kewajiban baca aturan,
  desain manusia biasa, keyframe-first dengan gate mata
  pemilik, bahasa kamera nyata, satu klip satu shot satu
  gerakan, gate QC "terlihat AI?" 8 aspek, ekonomi kuota.
- **Gate ditegakkan mesin** di checker dan compiler: klip
  tokoh fotorealistik wajib `generate_mode: image_to_video`,
  `reference_file` + sha256 + `human_design`, `first_frame`
  approved + `keyframe_file` + `approved_by`/`approved_at` +
  `keyframe_qc` 8 aspek, `motion_utama`, `camera_language`,
  `imperfection_set`, `dialogue_mode`, `model_tier`,
  `credit_budget`, `scale_anchor` konsisten.
  `character_lock_gate` default menyala untuk fotorealistik
  dan tidak bisa dimatikan untuk klip tokoh utama. Kata
  look-AI terlarang adalah error. Compiler menolak render
  manifest melanggar, bahkan dengan `--force`.
- **`folklore-epik` didefinisikan ulang**: manusia biasa
  berskala sangat besar; patung batu, lumut, dan mata menyala
  dilarang eksplisit.
- Contoh manifest diperbarui memenuhi gate baru; keyframe
  contoh ditandai placeholder jujur, bukan persetujuan pemilik.

## Aturan untuk agent berikutnya

1. Sebelum generate apa pun: baca `AGENTS.md`, protokol wajib
   generate, `contract/rules.yaml`, skill genre terpilih, dan
   `realisme-sinematik` untuk klip fotorealistik. Membaca
   sesudah generate sama dengan tidak membaca.
2. Susun prompting dan siapkan semua bahan dulu. Generate
   adalah langkah terakhir, bukan langkah pertama.
3. Keyframe foto realistis lolos QC mata dulu; keyframe yang
   terlihat AI tidak akan menjadi video yang tidak terlihat AI.
4. Penolakan checker/compiler adalah gerbang penyelamat
   kuota. Jangan diakali, jangan `--force`, jangan mematikan
   gate supaya hijau.
5. Model termurah bukan alasan melewati keyframe. Hemat yang
   benar adalah tidak membakar kuota untuk klip yang pasti
   gagal.
6. Laporkan vonis apa adanya. Klip yang terlihat AI dinyatakan
   gagal, bukan diloloskan dengan bahasa halus.
7. Keyframe lolos alur belum tentu lolos skala: keputusan shot,
   rasio berbatas tubuh, dan audit foreground diperiksa dan
   diukur sebelum keyframe dinyatakan lolos (bagian berikut).

## Pelajaran lanjutan: keyframe lolos alur, gagal skala (1.15.0)

Sesudah protokol 1.14.0 dipasang, keyframe folklore v1 dibuat
dengan alur yang benar (gambar dulu, manusia biasa realistis,
tanpa kredit video) — dan tetap GAGAL menurut pemilik, kali ini
skalanya: petani foreground terlalu besar (seharusnya sangat
kecil, tidak lebih besar dari lengan bawah raksasa) dan
pematang sawah terlalu besar skalanya sehingga raksasa tampak
berdiri di pematang. Akar masalahnya: `scale_anchor` contoh
hanya berbunyi "8x tinggi gubuk sawah, kepala setinggi pucuk
kelapa, petani foreground pembanding" — rasio terhadap benda
ada, batas ukuran pembanding terhadap tubuh raksasa tidak ada;
petani pembanding bukan aset terkunci; perspektif foreground
membesarkannya. Keyframe v2 mengoreksi petani/petak menjadi
kecil, tetapi padi di depan kamera berukuran sangat besar
sehingga skala terasa tebal/rusak: foreground framing raksasa
(daun padi out-of-focus dekat kamera) bertabrakan dengan skala
subjek raksasa — penonton membaca daun raksasa = dunia ikut
membesar.

Perbaikan 1.15.0: skill baru `still-keyframe-storyboard`
(character still, scene still, storyboard panel, keyframe
final; keputusan shot sebelum prompt; skala terukur berbatas
tubuh; audit foreground; QC uji ukur). Checker menolak
`scale_anchor` subjek raksasa tanpa perbandingan tubuh
berbatas. Contoh folklore diperbarui: petani pembanding jadi
aset terkunci, `scale_anchor` berbatas tubuh, prompt keyframe
tanpa foreground daun besar. Aturan folklore soal foreground
daun padi diamendemen `[DIGANTI]`: foreground framing besar
dilarang untuk subjek berskala raksasa kecuali disengaja dan
terukur. Pelajaran umumnya: keyframe saja bisa sudah salah —
mulai dari shot-nya dilihat dari mana, cara pengambilan, dan
skala; itu keputusan tertulis sebelum prompt, bukan kata sifat.
