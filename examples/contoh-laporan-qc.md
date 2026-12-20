# Contoh Laporan QC (tersanitasi, angka ilustrasi format)

Laporan QC wajib berisi angka hasil ukur, bukan kesan. Format ini
yang dipakai di laporan pengiriman (AGENTS.md Bagian 7).

## Identitas file
- File: `episode1-v4-final.mp4` — 60,00 dtk, 720×1280, 24 fps
  (ffprobe, sesuai ekspektasi brief: LULOS)

## Gerbang terukur (`tools/qc_video.py --genre drama`)
| Cek | Hasil ukur | Ambang | Vonis |
|---|---|---|---|
| Hitam/beku/flash | 0 / 0 / 0 | 0 | LULOS |
| Sunyi interior ≥0,5 dtk | 0 | 0 | LULOS |
| Loudness | −14,16 LUFS | sekitar −14 | LULOS |
| True peak | −1,60 dBTP | ≤ −1 | LULOS |
| Mean volume per segmen | −13,1 s.d. −18,7 dB | −18 s.d. −13, gagal < −20 | LULOS DENGAN PERINGATAN (segmen terpelan −18,7) |
| Jeda antar-kata terpanjang | 3,89 dtk (akhir klip 1, beat reaksi terisi musik) | disebut eksplisit | PERINGATAN |

## QC klip mentah (sebelum musik/subtitle)
- Transkrip faster-whisper: 12/12 baris dialog terucap, kedua baris
  cliffhanger persis naskah. Baris hilang/negasi hilang: tidak ada.
- Frame 1 fps (Bagian 19): entrance tepat cue di 6/6 klip; eyeline
  ke lawan bicara; tidak ada tatap kamera; tidak ada hilang-muncul.
- Identitas frame 1/3/5/7/9: kostum/rambut/posisi konsisten 6/6 klip.

## Kekurangan jujur
- Nama tokoh di 2 baris terdengar mirip kata lain oleh transkripsi;
  subtitle memakai naskah penuh di titik itu (override terdokumentasi).

## Vonis
LULOS DENGAN PERINGATAN. Tidak diklaim setara referensi/film mahal
sebelum pemilik menilai.
