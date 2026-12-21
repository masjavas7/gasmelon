---
name: "kompilator-narasi-prompt"
description: "Lapisan tengah narasi ke prompt video: manifest JSON sebagai sumber kebenaran tunggal, passport tokoh/suara verbatim, matriks kewenangan referensi, rantai state dan properti, checker deterministik pra-generate, renderer prompt klip 10 detik, estimator durasi dialog Bahasa Indonesia, still-first klip sulit, dan repair berbasis daftar cacat. Pakai untuk mengubah naskah menjadi storyboard, shot list, manifest, atau prompt pack, dan untuk memperbaiki prompt yang gagal. Jangan pakai untuk menulis cerita dari nol (pakai narasi-micro-drama), koreografi tempur (pakai tempur-sinematik), atau mengedit prompt prosa bebas di luar manifest."
---

# KOMPILATOR NARASI-PROMPT — Manifest, Checker, Renderer

Modul ini menutup bottleneck yang ditemukan audit 2026-12-17: narasi
sudah kuat, tetapi terjemahannya ke prompt masih manual dan prosa,
sehingga kesalahan (blok terparafrase, dialog tertukar, timeline tidak
berjumlah 10 detik, properti teleport, prompt melewati batas karakter)
baru diketahui setelah kuota terbakar. Pola mekaniknya diadopsi dari
repo publik (PromptForge, video-director, Seedance skill Emily2040,
Continuity Studio, Oberon, visual-skills, varg, Palmier) dan ditulis
ulang sebagai implementasi sendiri; sintaks dan batas vendor lain tidak
diasumsikan berlaku pada generator kita.

Prinsip tunggalnya:

> **Narasi/naskah → manifest JSON → checker → renderer prompt →
> generate → QC → state nyata take diterima → manifest klip berikutnya.**
> Prompt final adalah hasil render manifest, bukan dokumen utama yang
> diedit bebas.

## Kontrak pemakaian

**Presedensi global (AGENTS.md Bagian 0, identik di semua skill):** (1) keselamatan dan izin pemilik pada tugas ini; (2) `AGENTS.md` untuk perilaku agent; (3) skill genre/episode spesifik, dengan master bible/state episode sebagai sumber fakta canon; (4) `standar-produksi-video` sebagai standar umum; (5) lampiran, contoh, dan pelajaran bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus aturan lama, bukan menumpuk. Canon tokoh: state episode/master bible menang; tokoh mati tidak dihidupkan kembali tanpa keputusan eksplisit pemilik tercatat di bible.

- **Scope:** lapisan manifest/checker/renderer klip 10 detik.
  Cerita/dialog kanonik milik `narasi-micro-drama`/`serial-pahlawan`
  (ringkasan operasional di sini: larangan "Antre. Satu-satu." +
  5 pintu + tempur bercerita); koreografi/mode milik
  `tempur-sinematik`; shot milik `sutradara-film`. Contoh tokoh/
  episode adalah lampiran; lingkungan pemilik lampiran opsional.
- **Kuota & berhenti:** maks 6 klip video sukses per instruksi pemilik yang mengizinkan generate
  (retake sukses menghitung sama). Rantai serial/klip dependen
  tidak diparalelkan. Generator menolak 403/kuota = berhenti,
  jangan ulang permintaan sama pada giliran sama, laporkan error
  persis. **Pilot** = klip risiko terbesar. **Lolos checker** =
  `check_prompts.py` keluar 0 (peringatan boleh, tertulis di
  laporan); merah = gagal, perbaiki manifest. Loudness final
  −14 LUFS ±1, true peak ≤−1 dBTP (QC audio, bukan checker ini).

- **Pemicu:** mengubah naskah menjadi storyboard/shot list/manifest/
  prompt pack; memperbaiki prompt gagal; semua prompt Jalur A dan
  Jalur B sebelum generate (gerbang wajib AGENTS.md).
- **Input wajib:** naskah terkunci kata-per-kata (dari
  `narasi-micro-drama`/`micro-drama-sinematik`/`tempur-sinematik`),
  bible tokoh/lokasi/properti, sheet/plate referensi bila ada.
- **Satuan generate & format:** klip **10 detik**; rasio mengikuti
  `project.format.aspect_ratio` manifest (9:16 hanya bila manifest
  kosong). Take 30 detik hanya pilihan eksplisit pemilik dan di
  luar skema checker ini sampai capability-nya diverifikasi.
- **Keluaran wajib:** `manifest.json`, laporan checker hijau, prompt
  hasil render per klip, daftar referensi per klip sesuai
  `asset_refs`, dan sesudah generate: QC transkrip + contact sheet +
  defect list per attempt.
- **Larangan mutlak:** generate dari prompt prosa di luar manifest;
  memparafrase blok terkunci; memaksa generate saat checker merah;
  mengarang dialog di subtitle; mengulang generate ditolak
  403/kuota pada giliran yang sama.
- **Gerbang lolos/gagal:** `tools/check_prompts.py` keluar 0 sebelum
  generate. Merah = perbaiki manifest, bukan prompt hasil render.

## 1. Skema manifest

Contoh utuh: `examples/contoh-manifest-episode.json` (micro-drama
2 klip berantai) dan `examples/contoh-manifest-tempur.json` (satu
pertukaran tempur) — keduanya manifest lama tanpa gate, jadi field
wajib-gate di bawah tampil sebagai peringatan di sana.

**Episode baru** = `project.dialogue_gate_5pintu: true` dan/atau
`project.tempur_dialog_gate: true`; salah satu menyalakan keduanya
di checker, dan manifest episode baru wajib menulis **kedua flag**.
Tiga tingkat field, persis perilaku `tools/manifest_lib.py`:

| Tingkat | Field | Perilaku checker |
|---|---|---|
| WAJIB-ERROR (semua manifest) | `project.title/style_lock/format.aspect_ratio/format.clip_duration_sec=10/negative_lock[]`; `assets.*.type/name/reference_role/passport/do_not_inherit[]` (+`voice_passport/action_signature` tokoh, `geography_lock` lokasi); `clips[].clip_id/duration_sec=10/function/asset_refs[]/status(enum)/attempts[]/state_in{}/state_out{}/beats[]`; `beats[].id/start_sec/end_sec/function/framing/camera/action`; `beats[].dialogue[].line_id/speaker_id/text/language/delivery/start_sec/end_sec` | kosong/di luar enum = error |
| WAJIB-GATE (error episode baru, peringatan manifest lama) | `project.capability.max_prompt_chars` eksplisit ≤3800; `clips[].mode` (enum tempur/sutradara), `cut_policy`, `transition`, `story{new_info,carrier,consequence}`, `continuity{cause_effect,screen_direction}` (+`first_frame_ref` bila `depends_on`); klip tempur: `combat_evidence{beat_id,at_sec}`, `resistance{hero_counter,near_win,enemy_cost,hero_dignity}`; `beats[].scale_pct` angka, `physical_facts[]` ≥1 (target 3 = peringatan bila <3), `exchanges` klip tempur; dialog: `trigger/target_id/effect/target_visible=true/eyeline`, `delivery` enum tertutup | kosong = error bila gate, peringatan bila lama |
| OPSIONAL | `assets.*.reference_file/sha256`, `beats[].sound[]/prop_states{}/prop_transitions[]/contact_at_sec[]` (wajib terisi pada beat `exchanges>0`), `dialogue[].non_speakers[]/allow_repeat`, `story.carrier_desc`, dramaturgi tertutup: `desire/obstacle/geometry/gaze/rhythm` | dicek formatnya bila diisi |

Dialog **hanya** sah di `beats[].dialogue[]`; `clips[].dialogue`
ditolak checker (tidak dirender). `project.max_dialogue_turns`
[DIGANTI rasio tempur bercerita untuk episode baru, 2026-12-18]:
diabaikan + peringatan bila gate menyala; manifest lama tanpa gate
tetap batas 12 atau nilai eksplisitnya. Status klip enum: planned,
checked, pilot, submitted, outcome_unknown, generated, qc_pass,
qc_fail, approved, assembled. ID aset pola `C01`/`S01`/`P01`
permanen, tidak diganti walau isi aset diperbarui. Renderer
merender: format+mode, transition, screen_direction, story
info/carrier/consequence, style, referensi+lock verbatim, state
in/out, per beat framing/kamera/`scale_pct`/`contact_at_sec`/aksi/
fakta/dialog (termasuk trigger/target/eyeline/effect)/suara, dan
negative lock. Field audit yang tidak dirender: `cause_effect`,
`first_frame_ref`, `resistance`, `combat_evidence`, dramaturgi.

## 2. Blok terkunci dan kewenangan referensi

Blok berikut disimpan satu kali di manifest dan dirender verbatim ke
setiap klip yang memakainya: style lock, character passport, voice
passport, action signature, location/geography lock, prop passport,
negative lock. Mengubah blok = mengubah manifest dengan versi baru;
checker dan hash manifest membuat perubahan itu terlihat, bukan
menyusup lewat parafrase prompt.

Setiap referensi hanya mengontrol satu hal (`reference_role`) dan
menyatakan apa yang tidak boleh terbawa (`do_not_inherit`): sheet tokoh
mengontrol wajah/kostum, bukan pose/latar; plate lokasi mengontrol
ruang/cahaya, bukan orang; still adegan mengontrol komposisi awal;
referensi gerak hanya mengontrol gerak, bukan cast. Tetapkan
kewenangan ini sebelum menulis aksi.

## 3. Rantai state dan properti

- Rantai dicek mengikuti **`depends_on`**, bukan urutan daftar:
  induk state = `depends_on` terakhir, dan `state_in` klip sama
  persis dengan `state_out` induk yang diterima — bukan rencana
  awal. Branch paralel sah. Bila take diterima berakhir berbeda,
  perbarui manifest dari frame akhir nyata, lalu klip dependen
  mengikuti state nyata itu. Klip bukan pertama tanpa
  `depends_on` wajib `state_break_reason` (episode baru).
- Lompatan state yang disengaja wajib `state_break_reason` format
  `"<time_skip|location_jump|accepted_take_differs>: <kalimat ≥3
  kata>"` (atau objek `{type, note}`); teks bebas lain ditolak
  checker episode baru. `state_in` baru tetap wajib lengkap.
- State minimum: posisi sisi layar, arah hadap, eyeline, postur,
  tangan, properti (pemegang/posisi/kondisi), emosi dalam bentuk
  fisik, cahaya/waktu, open loop belum terjawab.
- Properti tidak berpindah pemegang/tempat/kondisi tanpa
  `prop_transitions` di beat penyebabnya. Tokoh tidak bertukar sisi
  layar, pakaian kotor/basah dan luka ringan tidak hilang sendiri,
  cahaya tidak berubah tanpa alasan waktu/cuaca.

## 4. Dialog, speaker-lock, dan estimator

- Satu baris satu `speaker_id` tokoh terdaftar yang hadir di
  `asset_refs` klip; non-pembicara tercatat dan dirender
  "mouth closed and still" (aturan berlaku, lihat presedensi AGENTS).
- Klip tempur 1–2 **baris pendek** = maks 8 kata dan estimasi
  maks 2,0 dtk.
  Baris 9–12 kata hanya klip dialog non-kontak, jendela ≥2,4 dtk;
  >12 kata ditolak episode baru. Dialog hanya di jeda napas:
  jendela baris tidak boleh menimpa `contact_at_sec` ±0,2 dtk
  (checker memeriksa ini; definisi kontak/jeda napas di
  `tempur-sinematik` Bagian 1).
- `delivery` episode baru wajib **satu enum tertutup**: `pelan`
  4,2; `berbisik` 4,4; `deadpan` 5,2 (kualitas suara datar saja,
  bukan template dialog); `emosional` 5,9; `narasi` 5,6; `tegas`
  6,4; `normal` 6,0; `teriak` 6,2; `cepat` 7,0 suku kata/detik.
  Di luar enum = error (kata bebas seperti "tidak cepat" tidak
  sah). Estimasi `tools/estimate_speech.py`: suku kata Bahasa
  Indonesia (diftong ai/au/ei/oi menyatu) / rate + jeda tanda
  baca internal + napas. **Jendela dialog episode baru =
  estimasi + 0,3 dtk reaksi**; melebihi jendela = checker merah:
  **pendekkan baris, jangan percepat delivery**.
- **Anggaran timing dialog penuh 10 detik** (kalibrasi bukti pilot
  folklore Omni Flash 2026-12-20: 3 baris, 19 kata, 40 suku kata,
  tersampaikan utuh dalam 10,03 dtk): batas bukan angka kaku
  2 baris. **3 baris pendek (≤8 kata/baris) sah** bila tiap baris
  estimator + 0,3 dtk reaksi muat jendelanya dan totalnya muat
  10 dtk sesudah hook aksi; >3 baris atau 3 baris kepanjangan
  ditolak checker. Alokasi baku adegan dialog: hook aksi ±1 dtk,
  lalu jendela baris berurutan proporsional suku kata (pilot:
  1,0–3,5 teriak 10 suku kata; 3,5–6,7 tegas 16; 6,7–10,0
  emosional 14), reaksi 0,3 dtk di dalam jendela adalah jeda
  napas antarbaris, jendela tidak tumpang tindih dan tidak
  menimpa kontak ±0,2 dtk. Tempur/serial tetap 1–2 baris pendek.
- **Face-to-face wajib** (`face_to_face: true`, checker episode
  baru): pembicara menghadap lawan bicara — wajah, badan, dan
  eyeline ke target yang hadir terlihat; non-pembicara mulut
  tertutup dan bereaksi; arah hadap/tatap konsisten antarbaris,
  tidak bicara ke kamera kecuali beat memang memerintahkan.
- Rate terkalibrasi bukti pilot 2026-12-20: `teriak` 6,2
  terkonfirmasi, `tegas` 6,4, `emosional` 5,9 suku kata/detik;
  jeda elipsis satu kesatuan 0,4 dtk (bukan per titik), jeda
  kalimat internal 0,25 dtk. Pengucapan Bahasa Indonesia wajib
  jelas per kata; tidak muat = pendekkan baris, jangan percepat
  delivery melewati rate enum.
- Rate selain tiga terkalibrasi di atas tetap hipotesis kerja;
  kalibrasi berikutnya dari transkrip pilot generator sendiri,
  perbarui `DELIVERY_RATES` beserta tanggal buktinya.

## 5. Shot grammar klip 10 detik

Satu mode per klip (tabel `tempur-sinematik` Bagian 1). Beat
manifest per mode (checker episode baru): `duel`/`drama`/`dialog`
3–4, `cepat`/`gang`/`tempur`/`fight` 5–6, `keroyokan` 3–6 (3
pertukaran panjang boleh 3 beat), `blockbuster` 4–6. Beat ≠
pertukaran: `beats[].exchanges` menulis pertukaran tuntas beat itu
(0 untuk beat dialog/jeda napas); beat `exchanges>0` wajib bukti
kontak (`contact_at_sec` di dalam beat, atau near-miss di action).
Total exchanges per mode: duel tepat 1, cepat 4–6, keroyokan
tepat 3, gang/tempur/fight ≥3, blockbuster ≥1. Satu gerakan kamera
utama, beat pertama menetapkan geografi, beat terakhir menahan
pose/state yang bisa diwarisi. Setiap beat menjawab: fungsi
dramatisnya apa, siapa di frame sisi mana, melihat ke mana, aksi fisik
utamanya apa, tiga fakta fisiknya apa, kamera bergerak atau tidak dan
mengapa, suara jangkarnya apa. Kata sifat kosong ("sinematik",
"sedih", "epic") dilarang menggantikan fakta visual: bukan "Dimas
sedih", melainkan "Dimas berhenti mengaduk, bahunya turun, sendok
logam berhenti berbunyi, uap panci melewati wajahnya". Portrait:
susun tokoh diagonal kedalaman, aksi besar bergerak masuk ke
kedalaman, bukan menyapu keluar frame.

## 6. Checker pra-generate (gerbang wajib)

```bash
python3 tools/check_prompts.py manifest.json [--json]
python3 tools/compile_prompts.py manifest.json [--clip ID] [--out-dir DIR]
```

Checker menggagalkan (exit 1): field WAJIB-ERROR kosong/di luar
enum; field WAJIB-GATE kosong pada episode baru; satuan bukan
10 detik; timeline beat celah/tumpang tindih/tidak berakhir tepat
10 detik; pembicara tak terdaftar/bukan tokoh/absen dari klip;
dialog di level klip; frasa terlarang pemilik; estimasi + 0,3 dtk
reaksi melebihi jendela (episode baru); baris tempur >8 kata/
>2,0 dtk; dialog menimpa kontak ±0,2 dtk; >3 baris per klip atau 3 baris >8 kata/baris; face_to_face bukan true;
aset tak terdaftar; rantai state putus mengikuti `depends_on`;
properti teleport; prompt render melebihi `max_prompt_chars`;
rasio tempur bercerita jebol; carrier/combat_evidence tidak sah.
Peringatan (tidak menggagalkan): field WAJIB-GATE kosong pada
manifest lama tanpa gate, `physical_facts` <3, dan field lama
yang belum diisi. Di luar daftar konflik negative persis di bawah,
checker **tidak** memeriksa kontradiksi semantik prompt; audit
manual wajib.

Konflik yang benar-benar dicek checker (daftar tertutup):
(1) negative "no people/tanpa orang/no crowd/tanpa keramaian" vs
aksi/suara keramaian; (2) "no music/tanpa musik" vs musik;
(3) "no text/tanpa teks" vs tulisan terbaca; (4) framing close-up
vs badan penuh dalam beat sama; (5) negative melarang dialog
tetapi klip berdialog; (6) `style_lock` melarang/memerintahkan
cut bertabrakan `cut_policy` klip. Checker membuktikan struktur
benar, bukan adegan bagus: emosi, humor, ketegangan, cliffhanger
tetap dinilai pilot dan pemilik.

## 7. Still-first untuk klip sulit

Klip pembuka, hero shot, tempur, staging gerobak/counter/pintu, tiga
tokoh atau lebih, properti penting berpindah tangan, dan klip yang
pernah gagal karena geografi: kunci sheet tokoh → plate lokasi kosong
→ still komposisi awal disetujui → prompt image-to-video fokus gerak,
dialog, kamera, SFX tanpa mendeskripsikan ulang still secara panjang.
Storyboard grid adalah previz manusia; frame terpilih yang dipakai
generate agar sheet ramai tidak memicu duplikasi tokoh. Still-first
selektif karena memakan kuota gambar dan waktu persetujuan.

**Mode fotorealistik (`realism_mode: fotorealistik`, aturan utuh
`realisme-sinematik`): still-first bukan selektif, melainkan wajib
untuk setiap klip tokoh.** Render prompt video klip tokoh
fotorealistik **ditolak** bila belum ada: (a) `reference_file` +
sha256 terverifikasi untuk setiap tokoh non-crowd di klip itu, dan
(b) keyframe/first-frame berstatus disetujui mata pemilik dengan
bukti tercatat (file still ada + `approved_by` pemilik +
`approved_at`). Text-to-video untuk klip tokoh fotorealistik ditolak
render; jalur sahnya image-to-video dari keyframe lolos itu. Prompt
image-to-video hasil render mode ini pendek dan **fokus gerak**:
satu gerakan utama, reaksi lingkungan terlambat, satu gerakan
kamera, ambience, negative anti-CGI verbatim — tanpa mendeskripsikan
ulang identitas/pakaian/lokasi secara panjang dan tanpa lembar
spesifikasi beat/persen/fakta yang mengencerkan sinyal visual.
Dialog native tidak dirender ke klip realisme; dialog dicatat
sebagai voiceover finishing. Penolakan ini gerbang, bukan peringatan:
manifest yang belum memenuhi (a)+(b) diperbaiki di hulunya
(sheet/keyframe), bukan dipaksa render. Still/keyframe itu dibuat
lewat `still-keyframe-storyboard` (keputusan shot, skala terukur
berbatas tubuh di `scale_anchor`, audit foreground); checker
menolak `scale_anchor` subjek raksasa tanpa perbandingan tubuh
berbatas.

## 8. QC sesudah generate dan repair

```bash
python3 tools/transcript_diff.py manifest.json transkrip.txt [--clip ID] [--lenient]
python3 tools/contact_sheet.py klip.mp4 contact.jpg [--frames 12] [--cols 4]
```

- Transkrip klip mentah dibandingkan kata-per-kata dengan dialog
  terkunci: baris hilang/berubah/tertukar = fatal retake; kata
  tambahan mode baku menggagalkan, `--lenient` menurunkannya jadi
  peringatan dengar-manusia (ASR bisa salah dengar). Subtitle
  mengikuti audio terucap, tidak memulihkan naskah.
- Contact sheet bertimecode adalah bukti frame untuk entrance,
  eyeline, mulut, identitas, dan frame kontak tempur.
- Setiap attempt dicatat di `attempts[]`: prompt version, hash
  manifest, referensi, file hasil, defect list bertimestamp
  (type/evidence/severity), repair yang mengubah **satu variabel
  utama**, yang dipertahankan sama, dan keputusan. Urutan repair:
  kurangi beat sebelum menambah kata sifat; pendekkan dialog sebelum
  mempercepat delivery; kunci kamera sebelum menambah instruksi
  gerak; perjelas geografi sebelum mengganti kostum/wajah; ganti
  kontak sulit dengan tangkisan/near-miss sebelum memaksa kontak
  wajah. Rollback bila repair memperburuk. Batas attempt ditetapkan
  sebelum generate agar kuota tidak terbakar tanpa keputusan.
- Klip dependen hanya digenerate setelah induknya lolos QC naratif,
  identitas, fisika/kontinuitas, dan audio; persiapan independen
  boleh paralel (graf `depends_on`, lihat `orkestrasi-worker-paralel`).
  Timeout tanpa hasil jelas = status `outcome_unknown`, jangan
  membuat request baru yang menghabiskan kuota dobel.

## 9. Batas kejujuran modul

- Manifest terlalu besar membuat agent mengisi formulir dan berhenti
  menyutradarai; field hanya yang mencegah cacat nyata.
- Prompt hasil render harus tetap di bawah batas capability; detail
  yang tidak membantu generator tinggal di manifest.
- Aturan Seedance/Kling/Veo/Sora tidak otomatis berlaku di generator
  kita; yang diadopsi mekanik compiler-nya.
- Pilot tempur dan kalibrasi estimator belum terverifikasi sampai
  klip nyata lolos QC dan dinilai pemilik; jangan mengklaim terbukti
  sebelum itu.

## PELAJARAN EP.2 — ANTI-PENGULANGAN (2026-12-17)
**Status: BERLAKU, kecuali anggaran prompt.** [DIGANTI: anggaran
6500 karakter — `max_prompt_chars` ≤3800 episode baru, pelajaran
Ep.3 di bawah.] Signature aksi/suara ditulis bentuk pendek sejak
awal; sisihkan ruang sebelum render.
- state_out wajib frame terakhir klip, bukan pose tengah;
  state_in disalin dari state_out induk `depends_on` (Bagian 3).
- Manifest mencatat attempt, outcome, hash, transkrip, indeks
  gerak, dan penyimpangan jujur tiap klip; status pilot untuk
  still yang disetujui karena enum checker terbatas.
- Checker LOLOS bukan vonis kreatif; vonis pemilik dan QC
  terukur (gerak, loudness, transkrip) dicatat terpisah.

## PELAJARAN EP.3 — BATAS PROMPT GENERATOR (2026-12-18)
**Status: BERLAKU.** Terukur di produksi Episode 3: task generate
video menolak/memadatkan prompt di atas ±4000 karakter. Episode
baru wajib `max_prompt_chars` eksplisit **≤3800** (tanpa field =
error; manifest lama tanpa gate = peringatan + default 4000),
signature aksi/suara bentuk pendek sejak awal, dan jendela dialog
≥ estimasi + 0,3 dtk reaksi dengan beat lain dipadatkan agar
timeline tetap 10 detik.

## PELAJARAN EP.4 — KONTINUITAS & SKALA JADI FIELD (2026-12-18)
**Status: BERLAKU.** Prompt teks saja tidak menjaga urutan cerita
dan skala tokoh. Field berikut WAJIB-GATE (error episode baru,
peringatan manifest lama):

- `clips[].continuity.first_frame_ref`: path frame akhir nyata
  klip sebelumnya, dipakai sebagai referensi generate klip ini.
- `clips[].continuity.cause_effect`: rantai sebab-akibat satu
  kalimat dari klip sebelumnya.
- `clips[].continuity.screen_direction`: arah perjalanan layar
  klip ini, konsisten dengan peta rute episode.
- `beats[].scale_pct`: tinggi tokoh terbesar sebagai persen
  tinggi frame, **angka 5–100** (string ditolak). `framing` enum
  tertutup episode baru: extreme-wide, wide, wide-medium,
  medium-wide, medium, medium-close, close-up, insert,
  insert-close-up, macro, pov, over-shoulder, low-angle,
  high-angle, top-down. Checker: extreme-wide >30 = error gate;
  non-insert >55 = error gate, >45 = peringatan; insert
  ditentukan field `framing` persis (close-up/insert/
  insert-close-up/macro), bukan kata "insert" di action.
- Renderer benar-benar menyertakan `scale_pct` per beat dan
  `screen_direction` per klip ke prompt; kata "wide" tanpa angka
  terbukti diabaikan generator (Ep.4 tokoh 55–85% frame).
- Sesudah generate, ukur scale_pct nyata dari contact sheet;
  beat non-insert >55% adalah cacat retake, bukan selera.

## FIELD RESISTANCE LENGKAP (2026-12-18)
**Status: BERLAKU.** Klip tempur (label `combat: true` atau mode
tempur) wajib `resistance.hero_counter`, `near_win`,
`enemy_cost`, DAN `hero_dignity` (bukti visual hero ksatria:
postur tegak, tatapan tenang, dialog memerintah, bangkit
sendiri). WAJIB-GATE: kosong = error episode baru, peringatan
manifest lama.

## DIALOG NYAMBUNG — UJI 5 PINTU (2026-12-18, arahan pemilik)

Latar: dialog "Antre. Satu-satu." di Ep.5 dinilai pemilik sering
tidak nyambung cerita karena diulang sebagai template
warisan tanpa sebab-akibat. Aturan ini berlaku semua episode
berikutnya, semua genre serial/micro-drama/tempur.

Setiap baris dialog terkunci wajib lulus LIMA pintu, ditulis di
kartu beat/manifest sebelum generate:
(a) **Pemicu terlihat** di adegan yang sama sebelum baris
    diucapkan (serangan, pengakuan, benda, keputusan lawan).
(b) **Sasaran hadir**: lawan bicara/sasaran ada di frame atau
    eyeline jelas ke arahnya; bukan bicara ke kamera/kosong.
(c) **Mengubah keadaan**: keputusan, info, harga, atau relasi
    berubah karena baris itu. Uji hapus: baris dihapus = cerita
    berubah. Tidak berubah = baris hiasan, hapus.
(d) **Hanya tokoh itu, hanya momen itu**: baris menyebut nama,
    harga, misi, atau relasi spesifik adegan ini; baris yang bisa
    dipindah ke episode/klip lain tanpa terasa salah = template,
    tulis ulang.
(e) **Akibat terlihat** sesudahnya di klip sama/berikutnya:
    reaksi, keputusan, serangan, atau pengorbanan yang disebabkan
    baris itu.
Gagal satu pintu = tulis ulang atau hapus. Diam, napas, dan aksi
lebih baik daripada one-liner yang tidak nyambung.

**Larangan eksplisit pemilik:** "Antre. Satu-satu." dan variannya
DILARANG di episode selanjutnya, begitu pula one-liner generik.
Checker menolak persis pola ternormalisasi ini (kapital/tanda baca
tidak menghindar): `antre … satu satu`, `antre`, `antre dulu`,
`antre saja`, `satu satu`, `satu satu saja`, `sudah berikutnya`,
`sudah berikutnya siapa`, `siapa lagi`, `berikutnya`,
`berikutnya siapa`. Tidak ada pengecualian di checker; pengecualian
hanya lewat keputusan pemilik tercatat + perubahan checker.
Ksatria dibuktikan postur, keputusan, dan harga — bukan slogan.

Contoh dialog ksatria yang BENAR (terikat adegan, bukan template):
- Ke sahabat yang dirasuki, sambil menahan tangannya:
  "Siluet. Pulang." (nama + relasi + misi di satu baris)
- Ke penagih yang menstempel warga: "Tagih aku. Lepaskan mereka."
  (tawaran harga diri menggantikan warga, akibat: penagih memilih)
- Ke sekutu yang mau berkorban: "Detikmu bukan untukku, Ki."
  (menolak pengorbanan spesifik yang sedang ditawarkan)
Contoh DILARANG: baris gagah tanpa pemicu/sasaran/akibat, dialog
mengisi sunyi, eksposisi berkedok perintah, slogan warisan diulang
karena pernah terdengar keren di episode lama.

## FIELD DIALOG 5 PINTU + CHECKER (2026-12-18)
Tiap `beats[].dialogue[]` wajib-gate field: `trigger` (pemicu
terlihat), `target_id` (sasaran di asset_refs), `target_visible:
true`, `eyeline` (arah tatap ke sasaran), `effect` (perubahan
keadaan/akibat terlihat). Renderer menyertakan trigger/target/
eyeline/effect ke prompt. Checker `tools/manifest_lib.py`:
- ERROR selalu bila teks memuat frasa terlarang daftar di atas.
- ERROR episode baru (gate menyala) bila trigger/target_id/
  effect kosong, `target_visible` bukan true, atau eyeline
  kosong; manifest lama tanpa gate = peringatan field kosong.
- ERROR bila target_id absen dari asset_refs; episode baru
  target wajib tokoh, kecuali benda (`prop`) yang namanya disebut
  persis di teks baris.
Audit manual tetap wajib sebelum kunci manifest: checker hanya
membuktikan field terisi, bukan barisnya benar-benar nyambung;
koordinator membaca pemicu->baris->akibat tiap baris dan menolak
template yang bisa dipindah episode.
Meter/state permanen: tulis overlay deterministik + benda besar
terlihat di manifest; jangan minta generator menghitung glif.

## TEMPUR BERCERITA — FIELD INFO & RASIO DIALOG (2026-12-18)

Pemilik: pertempuran banyak tetapi penonton wajib paham alur
lewat dialog. Manifest episode baru wajib menulis **kedua flag**
`project.tempur_dialog_gate: true` dan
`project.dialogue_gate_5pintu: true` (checker menyalakan keduanya
bila salah satu true) dan field per klip `story: {new_info,
carrier, consequence}`. **Info baru** = fakta yang mengubah
keputusan klip berikut, ditulis "penonton kini tahu X, karena itu
tokoh melakukan Y". `carrier` sah persis: `line_id` dialog yang
ada di klip itu, atau `"visual: <deskripsi ≥3 kata>"` /
`"overlay: …"` / `"subtitle: …"` (atau enum itu + `carrier_desc`
≥3 kata). Klip tempur ditandai `combat: true` atau mode
duel/cepat/keroyokan/blockbuster/gang/tempur/fight, dan episode
baru wajib `combat_evidence: {beat_id, at_sec}` menunjuk kontak
pertama yang cocok `contact_at_sec` ±0,2 dtk — label saja tidak
dihitung klip kontak.

Checker menghitung rasio persis untuk n klip dan menolak bila
gate menyala (peringatan manifest lama tanpa gate):
- klip kontak ≥ceil(2n/3) (12 klip: ≥8);
- klip berdialog ≥ceil(5n/6) (12 klip: ≥10), tanpa dialog
  ≤n−ceil(5n/6) (12 klip: ≤2);
- total baris n..ceil(4n/3) (12 klip: 12–16), 1–2 baris/klip;
- tiap klip story.new_info + carrier sah + consequence;
- **filler** = klip tempur info kosong atau sama persis klip
  sebelumnya, maks 1 berturut-turut.
Pola beat yang dikompilasi: serangan -> jeda napas dialog sebab
-> balasan membuktikan/membantah -> akibat/harga. Dialog tetap
lulus uji 5 pintu (trigger/target_id/effect) dan tidak diucapkan
saat kontak/mulut mustahil. Tabel info per klip adalah tampilan
manusia dari field story; audit penonton awam tiap 3 klip
(siapa mau apa, kenapa bertarung, taruhan, perubahan) tetap
manual (4 jawaban satu kalimat sesudah klip 3/6/9/12; "tidak
tahu" = naskah belum kunci) karena checker hanya membuktikan
field dan rasio terisi.
Contoh carrier sah: C03 aturan tagihan Nyai, C05 kelemahan
tanduk, C08 bracer-rem, C10 perlawanan Siluet asli.

## Pembaruan 2026-12-18 — Ledger Hero Kilat vs Monster Kejam
Manifest mode horor-aksi (hero sangat cepat, monster kejam
membunuh/merusak) wajib field per klip: `hero_impacts`,
`hero_positions`, `monster_kills`, `destruction`,
`casualty_ledger`, `destruction_ledger`, `cruelty_beat`
(definisi: tempur-sinematik Mode Hero Kilat vs Monster Kejam).
Field kosong, klip horde tanpa kill/destruction, atau state
bangunan yang mundur tanpa sebab = checker merah episode baru.

## Pembaruan 2026-12-18 — GATE LEDGER NYATA, MARGIN PROMPT, HASH, CROP_PLAN (Pelajaran Ep.7, P0+P1)

Bukti Ep.7: field ledger Hero Kilat wajib menurut skill tetapi
tidak diperiksa checker sama sekali; prompt C01 hanya bersisa
margin 10 karakter dan C11 26 karakter dari batas 3800 tanpa
peringatan; hash approval dihitung manual; generator 3:4 di-crop
ke 4:5 tanpa rencana crop di manifest.

### Gate ledger nyata (opt-in per proyek)

- Proyek horor-aksi baru mengaktifkan `project.hero_kilat_gate`.
  Bila aktif, checker menggagalkan (exit 1): field ledger per
  klip kosong (`hero_impacts`, `hero_positions`, `monster_kills`,
  `destruction`, `casualty_ledger`, `destruction_ledger`,
  `cruelty_beat`); `hero_impacts` tidak sama dengan total
  `contact_at_sec` klip itu; klip bertanda `hero_kilat: true`
  di luar 6–9 kontak; klip pengecualian (napas/cliffhanger)
  tanpa `ledger_exempt_reason` ≥3 kata; klip horde tanpa
  `monster_kills` > 0 atau `destruction` non-kosong.
- Ledger kumulatif terstruktur `ledger_cumulative`
  (`bitten`/`transformed`/`killed`) wajib monoton naik antar-klip
  dan selisihnya sama dengan `neck_bites`/
  `zombie_transformations` klip itu. Teks bebas ledger saja
  tidak cukup untuk gate ini.
- Renderer menulis satu baris ringkas `LEDGER: ...` (≤90
  karakter, dihitung checker) hanya bila kills/bites > 0,
  menggantikan fakta duplikat agar tidak memakan budget prompt.
- Manifest lama tanpa gate = peringatan, bukan error retroaktif;
  episode baru mode Hero Kilat wajib mengaktifkan gate.

### Margin prompt dan hash prompt pack

- Checker memberi **peringatan margin** bila prompt render
  bersisa <100 karakter atau <3% dari `max_prompt_chars`, beserta
  breakdown karakter per seksi (REFS/LOCKS/BEATS/dialog) agar
  pemadatan terarah. Prompt melebihi batas tetap error.
- Kompilasi menulis hash prompt pack (sha256 keseluruhan + per
  klip) sebagai keluaran baku; approval pemilik terikat hash
  manifest + hash prompt pack itu, bukan hitungan manual.

### crop_plan dan rasio

- `aspect_ratio` divalidasi terhadap enum rasio yang didukung;
  nilai di luar enum = error.
- Bila rasio native generator (`capability.native_aspect`)
  berbeda dari rasio target, manifest wajib `crop_plan`
  (mis. crop tengah 3:4 → 4:5, safe-zone 90% lebar tengah;
  lihat `standar-produksi-video` 21.3). Tanpa `crop_plan` pada
  kondisi itu, checker menggagalkan episode baru.

## SKEMA MANIFEST KONTINUITAS (2026-12-19)

Episode baru: `project.continuity_gate=true`,
`project.continuity_locks` {LOCK-ID: frasa verbatim},
`project.safety_inserts` daftar insert terencana, tiap klip
`continuity_mode` (chain/storyboard), `start_state`, `end_state`,
`continuity_locks` daftar ID yang dirujuk, dan `joins[]` satu Join
Contract per pasangan klip bersebelahan {from_clip, to_clip,
end_state, start_state, delta, risk, hard_cut, bridge,
sound_bridge, fallback}. `tools/check_prompts.py` menolak manifest
gate-continuity yang tidak lengkap; manifest lama hanya peringatan.
Prompt render menyebut peran tiap referensi eksplisit: frame akhir
klip sebelumnya = jangkar awal, keyframe target = jangkar akhir,
referensi tokoh = identitas.

## GERBANG ENSEMBLE HIDUP P0 (2026-12-19, arahan pemilik)

Episode micro-drama/serial baru wajib `project.ensemble_gate=true`.
Peran pembantu dan pendukung adalah syarat cerita, bukan hiasan:
episode hanya 3 orang ditolak checker. Manifest lama tanpa gate
hanya peringatan, tidak rusak retroaktif. Empat mekanisme P0 yang
ditegakkan `tools/check_prompts.py` (implementasi
`tools/manifest_lib.py`, uji `tools/tests/test_ensemble_gate.py`):

1. **Cast registry ber-ID.** Setiap aset (tokoh, lokasi, properti)
   wajib `ref_id` pola `REF-NAMA` unik dan permanen. Tokoh wajib
   `ensemble_tier` A/B/C: lapis A 1-3 utama, lapis B 2-4 pendukung
   bernama, lapis C figuran total 3-8 orang (`headcount` per aset
   kelompok + `group_lock` seragam/warna/aktivitas). Pendukung
   lapis B wajib `story_function` (saksi|penolong|penghalang|
   pembawa_info|cermin_moral) dan `removal_test` >=5 kata (uji
   hapus tertulis). Tokoh A/B dan setiap entitas yang tampil di
   >=2 klip wajib `reference_file` + `sha256`.
2. **Matriks elemen per klip.** Setiap klip wajib `ensemble`
   {zone, tier_a[], tier_b[], tier_c_headcount, readable_faces,
   visible_people, blocking_lock, reaction_beats[], witness_required,
   witness_id}. Checker menolak: tokoh A/B di `asset_refs` yang
   absen dari matriks, `visible_people` != A+B+figuran (matriks
   tidak jujur), `visible_people` >6, `readable_faces` >4, >2
   pembicara berbeda per klip, figuran lapis C berbicara,
   pendukung >2 baris dialog per episode, `blocking_lock` zona
   sama yang tidak verbatim identik, beat reaksi pendukung <2 per
   episode, dan tidak ada klip `witness_required=true` yang
   disaksikan pendukung lapis B tampil. Renderer menulis baris
   `ENSEMBLE:` (zona, nama+REF-ID lapis A/B, jumlah figuran,
   jumlah orang persis, batas wajah terbaca, blocking lock) ke
   prompt agar generator menerima beban frame yang sama dengan
   yang dicek.
3. **First-frame storyboard per klip.** Setiap klip wajib
   `first_frame` {prompt >=8 kata, status planned|approved,
   asset_refs sama persis tokoh A/B matriks, reference_file bila
   approved}. Still frame awal digenerate dan disetujui sebelum
   video klip ensemble digenerate; video menganimasikan still itu,
   bukan menebak komposisi ramai dari teks.
4. **Pilot ensemble beban tertinggi.** `project.pilot_clip_id`
   wajib menunjuk klip dengan skor beban ensemble tertinggi
   (visible_people + readable_faces + 2 x pembicara berbeda),
   tepat satu klip `is_pilot=true` yang sama, dan `first_frame`
   pilot wajib status approved sebelum batch. Pilot dua orang
   tidak lagi cukup membuktikan arsitektur ensemble.

### P1+P2 ensemble (2026-12-19, diterapkan bersama P0)

Gate yang sama (`ensemble_gate`) juga menegakkan:

- **Sheet multi-angle:** tokoh lapis A/B wajib `reference_angles`
  {front, three_quarter, profile}, masing-masing
  {reference_file, sha256} terverifikasi bila path manifest ada.
  Figuran lapis C cukup sheet kelompok + `group_lock`.
- **Plate lokasi + denah zona:** setiap lokasi wajib `zone_plan`
  {zona: {plate_file, sha256, camera_side, blocking_lock}};
  `ensemble.zone` klip wajib ada di denah dan `blocking_lock`
  klip wajib sama persis dengan denah (sumber verbatim tunggal).
- **Continuity ledger per klip:** `continuity_ledger`
  {characters: {ID: {position, costume_state, emotion_physical}},
  props, movement_events[]}. Perubahan posisi/kostum tokoh dari
  klip tampil sebelumnya tanpa `movement_events` tercatat =
  teleport, ditolak checker.
- **QC hitung orang + drift wajah:** `qc_plan`
  {person_count_expected sama persis `visible_people`,
  face_drift_checkpoints_sec [0,5,10], identity_assets sama
  persis tokoh A/B matriks}. Sesudah generate, frame 0/5/10 detik
  dihitung orangnya dan dibandingkan identitasnya ke sheet;
  selisih dari rencana = klip gagal QC, bukan diterima diam-diam.
- **Acting + voice lock pendukung:** lapis B wajib `acting_lock`
  >=6 kata perilaku khas dan `reaction_signature` >=4 kata;
  `voice_passport` semua tokoh wajib unik.
- **Arc pendukung + ledger retensi:** `project.supporting_arc_ledger`
  satu entri per pendukung {asset_id, debt_or_change,
  payoff_episode} dan `project.retention_ledger` {hook,
  reaction_beats_planned >=2, cliffhanger}.
- **Contoh baku:** `examples/contoh-manifest-ensemble.json` lolos
  checker dan menjadi acuan bentuk manifest ensemble.
- **Estimasi kuota sebelum batch:** `tools/estimate_quota.py
  manifest.json` menampilkan klip, cadangan retake, batch pesan
  pemilik (maks 6 sukses/pesan), dan aset gambar sebelum approval.
- **Sinkronisasi skill:** repo `skills/` sumber kebenaran;
  `tools/sync_skills.py --check` mengaudit salinan terpasang,
  tanpa `--check` menyalin satu arah. Perubahan dicatat di
  `CHANGELOG-SKILL.md`.

### Kematangan produksi (2026-12-19, riset 49 repo GitHub)

- **Genre eksplisit:** `project.genre` wajib untuk episode baru
  (tempur/horor_aksi/drama/micro_drama/edukasi/iklan/horor/umum).
  [DIGANTI: gerbang dialog tidak lagi menyalakan rasio tempur]
  Rasio kontak hanya genre tempur/horor-aksi atau
  `tempur_dialog_gate`; drama dialog-led maks 1,5 baris/klip.
- **Shot sebagai keputusan:** tiap klip ensemble wajib `shot`
  {story_information, coverage_role, difficulty_score 1-5,
  retry_budget 0-2, axis_side}. Shot tanpa informasi baru
  penonton adalah filler.
- **Binding referensi:** `reference_slots` terurut ber-peran
  (first_frame/identity/wardrobe/location/prop/motion/voice),
  maks 5 per klip, slot identity tepat tokoh A/B matriks —
  tepat satu aset wajah kanonik per tokoh tampil, expression
  grid tidak pernah masuk slot video.
- **Anti-amalgamation:** >=2 wajah terbaca wajib
  `spatial_separation`; kontak/overlap wajah-ke-wajah dan tight
  two-shot memicu wajah melebur — pisah klip + match-cut.
- **Profil generator:** `project.generator_profile`
  (seedance/kling/veo/runway/hailuo/wan) dicek durasi native
  (Veo maks 8 detik: klip 10 detik wajib chain/ganti profil);
  flag prompt_optimizer/prompt_extend/enhancement default mati
  untuk prompt compiler. Negative/dialog dirender per profil:
  Kling inline "No...", Wan field terpisah, Runway/Hailuo/Veo
  frasa positif; dialog berlabel pembicara + penanda
  anti-subtitle generate, subtitle 100% editing. I2V delta-only:
  prompt hanya gerak, bukan deskripsi ulang gambar.
- **Ledger take berkode:** `project.take_ledger` mencatat
  attempt, verdict, failure_class (transport/filter_prompt/
  filter_aset/drift_identitas/drift_blocking/dialog_salah/
  anatomi/amalgamation/pacing/audio). Tiga gagal sekelas pada
  klip sama = rencanakan ulang staging. Retry transport boleh
  sama; filter wajib ubah prompt/aset, bukan ganti seed.
- **Metrik retensi terukur:** retention_ledger hook_sec <=2,
  twist_position_pct 50-90.
- **Alat baru:** `tools/dry_run.py` (uji manifest tanpa kuota),
  `tools/final_qc.py` (flash hitam 1 frame, freeze EOF, dead
  air, dimensi), `tools/audit_identity.py` (drift embedding
  YuNet+SFace, cast collision, frame terburuk; tanpa model =
  UNVERIFIABLE, bukan lolos palsu). Approval terikat hash
  artefak; hash berubah sesudah approval = approval basi.
- **Animatic sebelum pilot:** `tools/animatic.py manifest.json`
  merender tontonan murah per klip (first-frame/sheet, zoom
  lambat, subtitle dialog sesuai jendela) untuk approval
  pacing/hook; `project.animatic.status=approved` dicatat
  sebelum pilot video. Model audit wajah diunduh
  `tools/download_face_models.py` ke `tools/models/` (di luar
  git, sha256 tercatat di models.lock.json).

## MANIFEST MODE PAHLAWAN SUPER (canon dari bible proyek)

Untuk episode mode pahlawan super, manifest wajib memuat field
berikut dan checker memperlakukannya merah bila kosong sampai
checker menegakkannya secara native. Nama senjata, sumber
kekuatan, outfit, dan larangan visual adalah canon PROYEK dari
master bible proyek itu — inti universal tidak membawa canon
serial pemilik mana pun; placeholder di bawah wajib diganti
nilai bible proyek sebelum generate:

- `project.superhero_mode: true` dan `project.weapon_lock` berisi
  nama senjata tepat dari bible (`"<nama-senjata-proyek>"`),
  jumlah senjata tepat satu, posisi genggaman, arah mata
  senjata, dan state inti energi per beat.
- `power_ledger` per tokoh berkekuatan: tier awal, energi episode,
  plafon energi, harga terbayar, dan cooldown. Sumber kekuatan
  sesuai bible proyek (`"<sumber-kekuatan-proyek>"`), konsisten
  antar-klip dan tidak berganti tema di tengah episode.
- Passport outfit superhero total disalin verbatim dari bible/
  sheet proyek, `reference_file` menunjuk sheet terkunci proyek
  (`"<sheet-pahlawan-proyek>.webp"`), dan `negative_lock`
  melarang penyimpangan outfit/motif yang dilarang bible,
  senjata kedua, dan logo waralaba lain.
- Field tempur berkekuatan: `foot_anchor`, `weight_transfer`,
  `vfx_source`, `contact_point`, `opponent_reaction`,
  `recovery_landing`, `power_tier`, `power_cost`,
  `destruction_scale`, `team_combo`, dan `counter_introduced`.

## STATE MANIFEST PASCA-GENERATE (v1.18)

Manifest adalah state, bukan hanya rencana (pintu masuk
`START-HERE.md`; mode dialog `contract/dialog-mode.md`):
`project.brand` null|{name,watermark_text,credit_text,url}
(default null, tanpa brand pemilik di inti);
`clips[].attempts[]` {take_id,raw_path,sha256,source,status:
accepted|rejected|forced_pass|motion_keyframe};
`clips[].audio_ledger` {planned_lane,actual_lane:
native|tts|empty|unverified,transcript,verdict:
pass|fail|unverifiable,tts_exception};
`outputs` {final_path,final_sha256,release_verdict{status,
plan_hash}}; `project.environment_profile.transcription`
{engine,model,preflight_passed} dari
`tools/preflight_audio.py` sebelum generate. Rakit final dan
paket posting membaca state ini; hasil generate yang tidak
kembali ke manifest dianggap belum terbukti.

## FIELD JARAK TEMPUR MANIFEST (2026-12-20)

Beat tempur wajib memuat `combat_distance_in`,
`combat_distance_out` (J0 sampai J4), `distance_change_cause`,
dan `tension_marker` berisi kontak, senjata_terarah, atau
kuda_kuda_tatapan. Beat J0 atau J1 tanpa tension_marker, dialog
musuh di luar J3/J4, dan perubahan zona tanpa sebab
diperlakukan merah sampai checker menegakkannya.
Prompt hasil render menyebut zona jarak dan penanda konfliknya
secara eksplisit, misalnya "spear distance J2, spearhead aimed at
enemy, both in guard stance, empty threat space between them".

## HADAP MUSUH DAN RANTAI KLIP (koreksi pemilik 2026-12-20)

Selama adegan konflik, tokoh utama tidak boleh membelakangi musuh.
Dada, wajah, tatapan, dan senjata selalu menghadap musuh. Mundur
hanya mundur hadap musuh atau menyamping diagonal sambil menatap
musuh, tidak berlari membelakangi musuh, tidak menoleh pergi saat
musuh mengancam. Frame tokoh utama membelakangi musuh adalah QC
merah wajib retake.

Setiap klip adalah lanjutan langsung klip berikutnya: frame akhir,
posisi tokoh, jarak tempur, kostum, luka, senjata, cahaya, dan arah
hadap klip N menjadi frame awal klip N+1 tanpa lompatan. Generate
berurutan memakai frame akhir klip sebelumnya sebagai anchor,
dilarang generate klip lepas yang posisinya tidak nyambung.

## Dialog-tempur simultan + VFX realism (v1.17.0)

Manifest klip tempur realistis wajib `vfx_realism`
live_action lengkap dan `combat_dialogue_continuous:
true`; beat berdialog `action_continues: true`; min 4
kontak membingkai baris di luar jendela ±0,2 dtk.
Estimator timing dan face-to-face tetap berlaku. Prompt
hasil render wajib memuat interaksi fisik efek dan aksi
yang berjalan selama dialog; frasa cartoon physics /
fisika kartun / game render dilarang di jalur realistis.
