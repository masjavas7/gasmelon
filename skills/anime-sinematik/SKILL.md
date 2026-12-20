---
name: "anime-sinematik"
description: "Pack genre anime di atas mesin inti gasmelon: dua jalur terkunci — anime murni (style bible, model sheet, cadence ones/twos/threes, sakuga, ekspresi, lip-sync) dan anime-ke-live-action VFX energi (dua petarung orisinal, warna energi per tokoh, aura klimaks, kehancuran arena terbayar). Pakai untuk membuat, merevisi, atau menilai film pendek vertikal anime atau laga energi gaya anime dengan tokoh orisinal. Jangan pakai untuk meniru tokoh, kostum, jurus, atau franchise anime mana pun, dialog drama realistis tanpa bahasa visual anime (pakai micro-drama-sinematik), tempur bela diri realistis tanpa energi (pakai tempur-sinematik), atau gerak sama persis dari driving video (pakai motion-control-referensi)."
---

# ANIME SINEMATIK — Pack Genre Anime: Anime Murni dan Laga Energi Live-Action

Pack ini tipis dengan sengaja: ia tidak mengganti mesin inti. Cerita milik
`narasi-micro-drama`, shot episode milik `sutradara-film`, koreografi
kontak milik `tempur-sinematik`, tempo milik `tempo-gerak-aksi`,
manifest/checker milik `kompilator-narasi-prompt`, standar umum milik
`standar-produksi-video`, strategi perhatian milik
[Attention War](../../contract/attention-war.md). Yang pack ini
tambahkan hanya yang
selama ini kosong: bahasa visual anime — model yang tidak drift, cadence
yang disengaja, ekspresi yang terbaca, energi berwarna per tokoh, dan
eskalasi kuasa yang terbayar. Jiwa pack: rumah produksi sangat profesional
dan Attention War — setiap fase sistematik ber-gate, setiap janji visual
ditanam lalu dibayar, tidak ada generate sebelum keputusan terkunci
tertulis.

## Kontrak pemakaian

**Presedensi global (identik di semua skill):** (1) keselamatan dan izin
pemilik pada tugas ini; (2) Attention War L0 dan `AGENTS.md` untuk
strategi perhatian, routing, kuota, berhenti; (3) skill genre/episode
spesifik, dengan master bible/state episode sebagai sumber fakta canon;
(4) `standar-produksi-video` sebagai standar umum; (5) lampiran, contoh,
pelajaran bertanggal. Amendemen menandai `[DIGANTI: ...]` atau menghapus
aturan lama, bukan menumpuk. Canon tokoh: master bible menang; tokoh mati
tidak dihidupkan kembali tanpa keputusan eksplisit pemilik tercatat di
bible.

- **Scope:** pilihan jalur anime, style bible dan model sheet,
  cadence/timing, routing kelas shot, voice-first, eskalasi kuasa dan
  warna energi, destruction ledger, gate khusus anime, QC frame anatomi
  anime, pilot vertikal 27–45 detik. Di luar scope: plot kanonik,
  koreografi kontak realistis, angka kuota/loudness (kontrak/rules
  menang).
- **Pemicu:** permintaan anime, gaya anime, sakuga, aura, energi,
  transformasi kuasa, duel petarung berkekuatan, anime jadi live-action,
  atau tokoh bergaya anime bergerak.
- **Input wajib:** brief satu kalimat (siapa melawan siapa, taruhan apa),
  jalur terpilih (Bagian 1), master bible tokoh orisinal, arena, janji
  perhatian (hook dan payoff), durasi target, format. Input kurang =
  berhenti di fase pemiliknya, jangan mengarang tokoh dari franchise.
- **Satuan generate dan kuota:** klip 10 detik, kuota maks 6 generate
  video sukses per instruksi pemilik yang mengizinkan generate, pilot dan
  retake sukses terhitung, still tidak, retake maks 2 per scene sebelum
  eskalasi. Rantai klip dependen tidak diparalelkan; persiapan independen
  boleh.
- **Berhenti 403/kuota:** generator menolak (403/kuota/wilayah) =
  berhenti, jangan mengulang permintaan sama pada giliran sama, laporkan
  error persis dan pilihan nyata ke pemilik.
- **Format baku pack:** vertikal 9:16 (`vertikal_9_16` di manifest)
  kecuali pemilik menetapkan lain; geometri portrait `tempur-sinematik`
  berlaku untuk beat kontak.
- **Keluaran wajib:** keputusan jalur tertulis, style bible dan model
  sheet terkunci ber-hash, tangga eskalasi kuasa, destruction ledger,
  manifest lolos checker dengan field Bagian 9, prompt hasil render per
  klip, pilot risiko terbesar, QC frame Bagian 8, final terakit bila
  episode, laporan format AGENTS.md. Pilot gagal sistemik = batch berhenti
  sampai manifest/prompt diperbaiki di hulunya.
- **Larangan mutlak:** meniru atau mendekati tokoh, siluet, kostum, rambut
  khas, jurus bernama, dialog, logo, atau musik franchise anime mana pun —
  termasuk menyebut nama tokoh franchise sebagai referensi gaya di prompt;
  tokoh wajib orisinal dan `ip_status` wajib `orisinal` (Bagian 8). Juga
  dilarang: slideshow pengganti klip generate, aura yang menutup aksi
  sebagai jalan pintas, klaim setara anime profesional sebelum pemilik
  menilai pilot, mengulang generate yang ditolak 403/kuota pada giliran
  sama.
- **Gerbang lolos/gagal:** tiga vonis saja. **LOLOS** = 0 cacat fatal dan
  semua gate Bagian 8 hijau. **PERINGATAN** = 0 fatal tetapi cacat mayor
  tertulis satu per satu di laporan dan pemilik menerima risikonya.
  **GAGAL** = 1 cacat fatal atau lebih (model drift, energi bertukar
  warna, cadence patah tak disengaja, aura menutup kontak, anatomi rusak
  di frame kunci, IP tidak orisinal): retake penyederhanaan satu variabel,
  maks 2 per scene, lalu eskalasi. Vonis akhir "lolos/setara referensi"
  hanya pemilik.

## 1. Dua jalur — dipilih satu, dikunci di manifest

| Jalur | `anime_track` | Janji visual | Risiko terbesar |
|---|---|---|---|
| Anime murni | `anime_murni` | gambar 2D bergaya anime utuh: garis, cel shading, ekspresi, cadence | wajah/model berubah antar-frame, jari, lip-sync |
| Anime-ke-live-action | `anime_live_action` | manusia/realistis + VFX energi gaya anime: aura, beam, kehancuran | aura menelan badan/kontak, warna energi drift, fisika ngaco |

Kriteria pilih, ditulis alasannya di manifest:

1. Penonton harus percaya ini **kartun anime** (ekspresi dilebihkan,
  bentuk disederhanakan, dunia digambar) → `anime_murni`. Penonton harus
  percaya ini **manusia nyata berkekuatan mustahil** →
  `anime_live_action`.
2. Dialog dan ekspresi wajah adalah mesin cerita → murni. Dampak fisik,
  debu, puing, dan skala kehancuran adalah mesin cerita → live-action.
3. Tokoh anak/remaja bergaya gambar, mascot, chibi, atau deformasi komedi
  → murni; generator live-action akan melawannya. Petarung dewasa, arena
  gurun/kota, duel energi dua tokoh → live-action.
4. Ragu = pilot satu klip risiko terbesar di jalur yang dipilih pemilik;
  jangan mencampur dua jalur dalam satu episode tanpa beat transformasi
  tertulis yang disengaja (mis. dunia nyata masuk dunia gambar) dan
  gate-nya sendiri.

Jalur terpilih mengalahkan saran gaya umum; hukum kontak, dialog di luar
kontak, identitas, dan IP tidak pernah kalah.

## 2. Style bible dan model sheet terkunci

Tidak ada generate sebelum kunci ini ada dan ber-hash di manifest (pola
`bible-master` + character lock):

- **Style bible satu halaman:** keluarga garis (tebal-tipis, warna garis),
  cara shading (cel 2 tingkat / 3 tingkat / painterly), palet dunia 5–7
  warna ber-nama, cara menggambar mata, hidung, mulut, rambut (massa dan
  helai kunci), latar (detail vs flat), dan tiga larangan gaya (mis. tanpa
  gradien foto, tanpa garis sketsa ganda, tanpa tekstur 3D). Satu kalimat
  gaya yang sama dipakai persis di semua prompt; sinonim gaya per klip
  adalah penyebab drift.
- **Model sheet per tokoh:** turnaround depan–samping–belakang, proporsi
  kepala-ke-badan tertulis angka, siluet yang tetap dikenali hitam-putih,
  kostum dengan titik warna tetap, aksesori yang tidak boleh
  hilang/bertambah.
- **Expression sheet per tokoh:** minimal netral, marah, terkejut, tekad,
  sakit/terdesak, lega — bentuk mata, alis, dan mulut tiap ekspresi
  digambar, bukan kata sifat. Ekspresi di prompt dirujuk namanya dari
  sheet, bukan dideskripsikan ulang bebas.
- **Palette sheet per tokoh:** warna kulit, rambut, kostum utama/aksen,
  dan warna energi (Bagian 6) sebagai swatch ber-nama; warna energi tidak
  boleh sama keluarga dengan kostum lawan.
- **Kunci drift:** sheet yang sama menjadi referensi tiap klip; prompt
  menyebut peran referensi eksplisit (sheet menentukan wajah/kostum saja,
  plate arena menentukan ruang saja). Model berubah = cacat fatal, bukan
  variasi.

Jalur live-action memakai kunci yang sama dalam bentuk bible tokoh
realistis: wajah, rambut, kostum, warna energi, dan bentuk aura per
tingkat kuasa digambar/difoto sebagai sheet.

## 3. Cadence dan timing eksplisit

Cadence adalah keputusan, bukan kecelakaan generator. Tulis per beat di
manifest `cadence` dan di prompt dengan kata yang sama:

- **Ones** (gambar baru tiap frame): hanya ledakan gerak singkat — sakuga
  impact, putaran kamera, beam menyapu. Ones terus-menerus = mahal dan
  melelahkan; maks satu ledakan ones per klip kecuali klip klimaks.
- **Twos** (gambar ditahan 2 frame): baku gerak anime — berjalan,
  bertarung terbaca, gestur dialog hidup.
- **Threes / hold** (ditahan 3 frame atau lebih): dialog statis, tatapan,
  napas, ketegangan sebelum ledakan. Hold wajib punya kehidupan kecil:
  kedip, rambut/kain bergerak, napas, atau kamera bergerak pelan — hold
  mati total terbaca patah, bukan tegang.
- **Hold–snap:** pola tanda tangan pack — tahan pose/ekspresi 0,4–1,0
  detik, lalu gerak meledak dalam 2–4 frame ke pose berikutnya (ancang
  kecil berlawanan arah sebelum snap). Spacing tidak rata: lambat masuk,
  cepat lewat, lambat berhenti (ease), tidak pernah linear metronom.
- **Sakuga beat:** satu momen gambar terbaik per klip yang dirancang
  seperti poster — siluet ekstrem, garis kecepatan, perspektif dilebihkan,
  impact frame. Ditanam di manifest sebagai beat bernama; klip tanpa
  sakuga beat di jalur murni adalah klip hemat, bukan klip anime.
- Cadence berubah hanya di batas beat tertulis. Cadence yang berubah di
  tengah gerak tanpa sebab = patah = mayor; berulang = fatal.

Jalur live-action: cadence diterjemahkan jadi ritme gerak dan cut (hold
tatapan, snap serangan, slow aksen 0,3 detik di satu impact) mengikuti
`tempo-gerak-aksi`; jangan meminta manusia nyata bergerak patah-patah
seperti gambar ditahan.

## 4. Routing kelas shot

| Kelas shot | Isi | Cadence/kamera | Aturan |
|---|---|---|---|
| `dialog_statis` | dua tokoh bicara, reaksi | threes/hold hidup, kamera diam atau push sangat pelan | ekspresi dari sheet, lip-sync Bagian 5, latar sederhana |
| `reaksi` | wajah menerima kabar/dampak | hold lalu snap ekspresi | satu perubahan ekspresi terbaca, tanpa dialog tumpang |
| `aksi` | pertukaran, kejar, beam | twos, ones di impact | hukum kontak `tempur-sinematik`, geografi dulu |
| `sakuga` | momen poster klip | ones singkat atau impact frame ditahan | satu per klip, dibayar dari tangga kuasa |
| `geografi` | arena dan posisi | hold lebar | menetapkan sisi, jarak, kerusakan saat ini |
| `klimaks_aura` | kuasa naik tingkat | hold–snap, aura membesar | hanya bila tangga kuasa membayarnya (Bagian 6) |

Shot dialog statis tidak dipaksa jadi aksi dan shot aksi tidak dibebani
dialog panjang: pisahkan klipnya. Vertikal 9:16: susun tokoh diagonal
kedalaman untuk duel, wajah besar untuk reaksi, aura vertikal memanfaatkan
tinggi frame — jangan memotong kaki/kepala di beat kontak demi close-up.

## 5. Voice-first: suara menentukan durasi

1. Naskah dialog dikunci dan direkam/diestimasi **sebelum** shot list
  final; durasi klip mengikuti ucapan + reaksi, bukan sebaliknya. Baris
  tempur maks 8 kata di jeda napas (hukum tempur); baris dialog statis
  boleh lebih panjang hanya di kelas `dialog_statis` dan tetap lulus uji 5
  pintu `narasi-micro-drama`.
2. **Lip-sync jalur murni:** mulut mengikuti kelas bunyi (tertutup,
  terbuka kecil, terbuka lebar, bulat) per suku kata kunci, bukan mengejar
  tiap fonem; mulut diam saat tokoh lain bicara; teriakan jurus/tekad
  adalah bunyi terpisah dari dialog dan tidak menimpa kontak.
3. Paspor suara per tokoh beda kelas (umur, gender, tekstur, tempo),
  pembicara terlihat mengucapkan, yang lain diam menoleh — pola kejelasan
  pembicara `tempur-sinematik`.
4. Audio energi berlapis dan konsisten per tokoh: dengung aura bernada
  khas tokoh, charge naik sebelum lepas, impact sub + crack + ekor puing,
  hening 0,3–0,5 detik sebelum dampak terbesar. Warna energi yang sama =
  bunyi yang sama keluarga; penonton mengenali tokoh dari telinga sebelum
  mata.

## 6. Eskalasi kuasa, warna energi, aura klimaks

- **Satu warna energi per tokoh, selamanya.** Ditulis di palette sheet dan
  manifest `energy_color` per tokoh; dua petarung wajib beda keluarga
  warna yang terbaca dalam 1 detik (mis. emas melawan ungu, cyan melawan
  merah). Energi bertukar warna, menyatu jadi warna ketiga tanpa beat
  tertulis, atau mengikuti warna latar = fatal.
- **Tangga kuasa 3 tingkat tertulis sebelum generate:** tingkat 1
  kemampuan dasar (aura tipis di tangan/kaki), tingkat 2 jurus tanda
  tangan (aura badan, arena bereaksi), tingkat 3 klimaks (aura penuh,
  lingkungan berubah, harga terlihat: napas habis, kostum robek, tanah
  retak). Tiap tingkat: pemicu emosi, bentuk aura, bunyi, harga. Naik
  tingkat tanpa pemicu dan harga = inflasi kuasa, dilarang.
- **Aura klimaks terbayar:** ditanam kecil di klip awal (kilau warna di
  mata/tangan saat emosi naik), dibayar terbesar sekali di klimaks, lalu
  turun dan menyisakan akibat. Aura penuh di setiap klip = tidak ada
  klimaks. Aura tidak pernah menutup wajah, tangan kontak, atau arah
  serangan; aura adalah bingkai aksi, bukan penggantinya.
- **Beam/ledakan energi:** asal jelas dari tubuh tokoh, jalur lurus atau
  melengkung tertulis, target dan akibat terlihat, sisa energi memudar —
  bukan cahaya memenuhi layar tanpa sebab-akibat. Dua beam beradu: titik
  temu bergerak mengikuti siapa unggul, dan pergeserannya adalah cerita.
- Transformasi bentuk (rambut, mata, tanda di kulit) hanya bila model
  sheet tingkat kuasa sudah digambar terkunci; transformasi karangan
  generator di tengah klip = drift fatal.

## 7. Destruction ledger — kehancuran yang menumpuk

Arena mengingat. Ledger per episode di manifest, monoton naik, tidak
pernah reset diam-diam:

| Field | Isi |
|---|---|
| `destruction_state` | tingkat kerusakan arena saat klip mulai (utuh/retak/runtuh sebagian/hancur) |
| `destruction_delta` | yang hancur di klip ini, oleh siapa, akibat jurus apa |
| `debris_anchor` | puing/kawah/retakan khas yang wajib terlihat klip berikut |
| `cost_state` | harga di tubuh/kostum tiap tokoh (luka, robek, lelah) monoton |

Aturan: kehancuran sebanding tingkat kuasa (tingkat 1 tidak meruntuhkan
gunung); gurun retak → kawah → tebing runtuh adalah tangga, bukan
lompatan; puing menjadi senjata/pijakan hanya bila sudah ada di ledger;
klip berikut membuka dengan kerusakan warisan terlihat di shot geografi.
Kerusakan yang hilang antar-klip = mayor, berulang = fatal kontinuitas.

## 8. Gate khusus anime dan QC frame

Di atas QC `tempur-sinematik` dan `standar-produksi-video`, periksa frame
awal, hold, snap, kontak/impact, aura terbesar, dan pose akhir:

1. **Model tidak drift:** wajah, rambut, proporsi, kostum, aksesori sama
  dengan model sheet di semua frame kunci.
2. **Cadence disengaja:** ones/twos/threes sesuai manifest per beat; hold
  hidup, snap terbaca, tidak ada gerak patah acak atau meluncur seperti
  interpolasi halus di jalur murni.
3. **Energi konsisten:** warna, bentuk aura, dan bunyi per tokoh sesuai
  palette dan tangga kuasa; tidak bertukar.
4. **Aura klimaks terbayar:** tanam awal ada, bayar terbesar sekali, harga
  terlihat sesudahnya; aura tidak menutup wajah/kontak/arah serangan di
  frame mana pun.
5. **Anatomi anime:** jari lengkap dan tidak menyatu (tangan
  mengepal/terbuka dari sheet), mata sejajar keluarga bentuk, leher dan
  bahu masuk akal, kaki menapak atau melayang karena beat terbang
  tertulis.
6. **Ekspresi dan lip-sync:** ekspresi dari sheet dan berubah karena
  sebab; mulut sinkron kelas bunyi, diam saat bukan giliran; pembicara
  bisa ditunjuk penonton baru.
7. **`ip_status`:** manifest menyatakan `ip_status: orisinal` dan tidak
  ada kemiripan tokoh/kostum/jurus bernama dengan franchise mana pun; ragu
  kemiripan = GAGAL sampai desain diubah menjauh dan dicatat alasannya.
8. **Ledger utuh:** destruction dan cost state klip ini sama dengan
  warisan klip sebelumnya ditambah delta tertulis.

Risiko generator dan mitigasi satu variabel: wajah anime berubah
antar-frame (kunci sheet + kurangi tokoh per frame + shot lebih lebar),
jari rusak (tangan mengepal, jauh dari kamera, atau tertutup energi di
tepi frame — bukan di kontak), aura menutup aksi (aura lebih tipis, di
belakang badan, kontak di depan aura), garis bergetar (latar flat, palet
lebih sedikit), beam jadi cahaya putih polos (sebut warna inti dan tepi,
asal, jalur, akibat), ekspresi datar (rujuk nama ekspresi sheet + reaksi
lawan). Retake mengubah satu variabel itu saja; menambah kata sifat bukan
perbaikan.

## 9. Manifest pack dan field attention

Manifest tetap milik `kompilator-narasi-prompt`; pack ini menetapkan isian
genre-nya:

```yaml
project:
  genre_primary: anime
  genre_secondary: [tempur, superhero]
  format: vertikal_9_16
  anime_track: anime_murni        # atau anime_live_action
  ip_status: orisinal
  attention_gate: true
  attention:
    audience: penonton duel energi vertikal
    promise: dua warna energi beradu, satu aura klimaks terbayar
    hook_type: contradiction
    friction: expectation_gap
    discussion_question: warna siapa yang menang bila harga dibayar penuh
    metric: completion dan komentar pilihan warna
    anchor_line: baris tekad orisinal tokoh utama
    next_episode_title: judul episode berikut
    binary_choice: {a: emas, b: ungu, payoff: aura klimaks}
    anime_hook_visual: frame pertama yang menghentikan scroll
    energy_color_duel: pasangan warna energi dua tokoh
    aura_payoff_beat: beat klimaks yang membayar tanam awal
```

Per klip ditambah: `shot_class`, `cadence`, `energy_color` per tokoh yang
tampil, `power_tier` masuk/keluar, `destruction_state`,
`destruction_delta`, `cost_state`. Field attention baru pack
(`anime_hook_visual`, `energy_color_duel`, `aura_payoff_beat`) adalah
janji yang wajib terbukti di final; janji tidak terbayar = PERINGATAN
berat, dan hook visual yang tidak ada di 2 detik pertama = GAGAL attention
walau gambar bagus.

## 10. Fase 0–10 step by step

0. **Brief dan jalur:** satu kalimat taruhan, jalur dipilih dengan
  kriteria Bagian 1, janji attention ditulis. Gate: pemilik menyetujui
  jalur dan janji.
1. **Bible:** style bible, model/expression/palette sheet, tangga kuasa,
  arena, `ip_status: orisinal` diperiksa. Gate: sheet terkunci ber-hash,
  siluet terbaca, warna energi beda keluarga.
2. **Naskah voice-first:** dialog lulus 5 pintu, durasi dari ucapan, tanam
  aura dan harga ditulis. Gate: tidak ada baris menimpa kontak.
3. **Shot list:** kelas shot, cadence, sakuga beat, geografi, destruction
  ledger per klip. Gate: satu sakuga dan satu klimaks aura per episode
  pendek, tidak lebih.
4. **Manifest dan prompt:** field Bagian 9 lengkap, checker hijau, prompt
  hasil render, hash tercatat. Gate: checker LOLOS; PERINGATAN dicatat,
  GAGAL diperbaiki di hulu.
5. **Pilot risiko terbesar:** klip dengan kontak + aura + ekspresi
  tersulit, bukan klip pembuka termudah. Gate: vonis pemilik; gagal
  sistemik = batch berhenti.
6. **Generate batch** dalam kuota, rantai dependen berurutan, state dan
  ledger diwariskan tiap klip. Gate: kuota dan berhenti 403 dipatuhi.
7. **QC mentah per klip:** gate Bagian 8 frame demi frame, transkrip dan
  lip-sync, vonis LOLOS/PERINGATAN/GAGAL. Gate: fatal = retake satu
  variabel maks 2 per scene.
8. **Rakit dan finishing:** edit mengikuti cadence dan bunyi energi,
  subtitle dari audio terucap, loudness kontrak. Gate: `finishing-film`
  dan gerbang audio hijau.
9. **QC final berangka:** durasi/resolusi ffprobe, hook 2 detik pertama,
  aura payoff terbayar, ledger utuh, rubrik episode. Gate: janji attention
  terbukti atau dilaporkan jujur belum terbayar.
10. **Paket posting dan bible:** thumbnail dari sakuga/impact frame, judul
  dari binary choice, bible diperbarui dengan state akhir dan pelajaran.
  Gate: paket lengkap sebelum dinyatakan selesai.

Kegagalan kembali ke fase pemiliknya: drift model ke fase 1, cadence patah
ke fase 3, energi bertukar ke fase 4, aura menutup aksi ke fase 5/7.
Menambal di edit untuk cacat hulu dilarang.

## 11. Pilot baku 27–45 detik (orisinal)

Tiga sampai lima klip vertikal, dua petarung orisinal di arena sederhana
(gurun retak atau atap kota senja), satu warna energi per tokoh, satu aura
klimaks:

1. **Hook (0–3 dtk):** frame pertama sudah beradu warna — tinju berenergi
  emas berhenti sejengkal dari perisai ungu, retakan tanah menyebar;
  anchor line tekad satu baris.
2. **Geografi dan tanam (3–10 dtk):** shot lebar sisi dan jarak jelas,
  dialog statis dua baris sebab-akibat, kilau warna di mata tokoh utama
  saat lawan menyebut harga.
3. **Pertukaran (10–25 dtk):** dua pertukaran tuntas twos, sakuga beat
  satu, destruction delta pertama (kawah kecil, puing jadi pijakan), kuasa
  bergeser terlihat dari posisi.
4. **Klimaks aura (25–40 dtk):** hold tatapan, snap aura tingkat 3
  membesar tanpa menutup wajah, beam atau pukulan penentu, hening sebelum
  dampak, arena berubah tingkat.
5. **Harga dan janji berikut (40–45 dtk):** aura turun, napas habis,
  kostum robek, lawan mengakui atau bangkit dengan warna lebih pekat;
  binary choice dilempar ke penonton.

Pilot dinyatakan lolos hanya bila pemilik menilai model stabil, cadence
terasa disengaja, warna energi tidak pernah ragu milik siapa, dan aura
klimaks terasa dibayar — bukan sekadar besar. Hasil pilot menentukan
batch; tanpa pilot lolos, tidak ada klaim pack ini bekerja di generator
kita.

## 12. Batas verifikasi

Belum terverifikasi di generator kita sampai pilot dinilai pemilik:
kepatuhan cadence ones/twos/threes yang diminta lewat prompt, stabilitas
model sheet anime antar-klip, lip-sync kelas bunyi bahasa Indonesia, aura
berwarna konsisten tanpa menutup kontak, dan beam dua warna dengan titik
temu bergerak. Pack ini menaikkan peluang dan membuat kegagalan terukur
per gate; ia tidak menjanjikan hasil setara studio anime. Pelajaran
lapangan sesudah pilot pertama ditulis sebagai amendemen bertanggal yang
menandai aturan lama, bukan menumpuk aturan baru di atasnya.

## Jalur live-action: energi membumi (v1.17.0, vonis pilot pemilik)

Anime-ke-live-action wajib terasa pertempuran asli:
energi memantulkan cahaya ke kulit/pakaian/tanah, debu
dan kerikil beterbangan, kamera bergetar, motion blur,
efek berkedip tidak bersih. Energi bersih mengkilap =
tempelan game = gagal. Dialog sambil meluncur/berputar/
menangkis dengan tempo tempur; tokoh diam bicara dilarang
(gate `vfx_realism` + `action_continues`).
