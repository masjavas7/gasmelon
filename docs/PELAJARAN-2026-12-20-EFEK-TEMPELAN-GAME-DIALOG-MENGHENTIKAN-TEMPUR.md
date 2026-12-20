# Pelajaran 2026-12-20 — Efek Tempelan Game, Dialog Menghentikan Tempur

Vonis owner 20:42–20:44 WIB atas pilot komedi-laga dan
anime-laga 10 detik Omni Flash: **gagal realisme**. Efek
pertempuran terasa tempelan game/kartun, tidak realistis,
padahal referensi Facebook owner (pertempuran superhero
live-action; manusia karet tinju karet komedi) terasa adegan
asli nyata. Pilot superhero gagal kebijakan Flow, kredit
refund (saldo 872) — bukan vonis kualitas.

## Diagnosis jujur

1. Contoh manifest komedi/anime masih `realism_mode:
   stilisasi` dan style_lock memerintahkan "cartoon physics"
   / jalur anime — model menaati frasa itu. Jalur realistis
   tidak pernah dikunci mesin.
2. Keyframe "wow bersih": efek energi/lengan elastis bersih
   mengkilap, tanpa cahaya memantul ke kulit/pakaian/tanah,
   tanpa debu/kerikil/angin, tanpa getaran kamera dan motion
   blur — terbaca tempelan game.
3. Beat dialog terpisah dari beat aksi: tokoh berhenti
   bicara, lalu bertarung. Dialog menghentikan tempur,
   melanggar skill tempur + tempo (dialog kilat): dalam
   10 detik dialog harus disampaikan **dengan** kecepatan
   tempur, sambil bergerak/bertarung di micro-jeda napas,
   kontak membingkai baris, bukan tokoh diam berhadapan.

## Perbaikan v1.17.0

- Gate mesin `vfx_realism` (project `vfx_realism_gate`, atau
  episode baru fotorealistik genre tempur): mode
  `live_action` + `light_interaction`, `debris_wind`,
  `camera_reaction`, `motion_blur`, `imperfect_effects`,
  `keyframe_documentary` wajib true. Frasa "cartoon
  physics"/"fisika kartun"/"game render" terlarang di jalur
  realistis.
- Dialog-tempur simultan ditegakkan: `combat_dialogue_
  continuous: true`, beat berdialog wajib
  `action_continues: true`, min 4 kontak/dampak per klip
  tempur berdialog, kontak tidak menimpa jendela dialog
  ±0,2 dtk. Estimator timing dan face-to-face tetap.
- Contoh komedi/anime/superhero didesain ulang: manusia
  asli, lengan karet = kulit manusia meregang berberat/
  bayangan/keringat, energi berinteraksi fisik, 3 baris
  dialog sambil menghindar/menarik/meluncur, lolos checker
  0 error. Tes `test_vfx_realism_gate.py`.
- Skill tempur, tempo, realisme, komedi-laga, anime,
  superhero, kompilator diperbarui sejalan.

Generate ulang pilot menunggu vonis owner; revisi ini tidak
membakar kredit.
