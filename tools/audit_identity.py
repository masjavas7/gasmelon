#!/usr/bin/env python3
"""Audit identitas wajah tokoh fiktif terhadap sheet canon.

Memakai YuNet+SFace (OpenCV) bila model tersedia di
--model-dir (face_detection_yunet.onnx, face_recognition_sface
.onnx); tanpa model, vonis UNVERIFIABLE (exit 2), bukan lolos
palsu. Menghitung drift per tokoh vs anchor, frame terburuk,
dan cast collision antar-anchor. Hanya untuk tokoh fiktif
produksi sendiri, bukan identifikasi orang nyata.

Contoh:
  python3 tools/audit_identity.py --anchor REF-A=sheet.webp \
      --frame K06-05s.webp --model-dir models/
"""
import argparse
import itertools
import json
import sys
from pathlib import Path


def load_models(model_dir):
    import cv2
    det_path = Path(model_dir) / "face_detection_yunet.onnx"
    rec_path = Path(model_dir) / "face_recognition_sface.onnx"
    if not det_path.exists() or not rec_path.exists():
        return None, None
    detector = cv2.FaceDetectorYN.create(
        str(det_path), "", (320, 320), 0.6, 0.3, 5000)
    recognizer = cv2.FaceRecognizerSF.create(str(rec_path), "")
    return detector, recognizer


def embed(detector, recognizer, image_path):
    import cv2
    img = cv2.imread(str(image_path))
    if img is None:
        return None
    h, w = img.shape[:2]
    detector.setInputSize((w, h))
    _, faces = detector.detect(img)
    if faces is None or len(faces) == 0:
        return None
    # wajah terbesar = subjek utama frame audit
    face = max(faces, key=lambda f: f[2] * f[3])
    aligned = recognizer.alignCrop(img, face)
    return recognizer.feature(aligned)


def cosine(recognizer, a, b):
    import cv2
    return float(recognizer.match(
        a, b, cv2.FaceRecognizerSF_FR_COSINE))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--anchor", action="append", required=True,
                    help="REF-ID=path sheet canon")
    ap.add_argument("--frame", action="append", default=[],
                    help="frame klip untuk diaudit")
    ap.add_argument("--model-dir", default="models")
    ap.add_argument("--drift-threshold", type=float, default=0.363,
                    help="ambang cosine SFace; kalibrasi dari pilot")
    ap.add_argument("--collision-threshold", type=float,
                    default=0.50)
    args = ap.parse_args(argv)
    detector, recognizer = load_models(args.model_dir)
    if detector is None:
        print(json.dumps({
            "verdict": "UNVERIFIABLE",
            "reason": "model YuNet/SFace tidak ada di "
                      f"{args.model_dir}; unduh dari OpenCV Zoo "
                      "lalu jalankan ulang"}, indent=2))
        return 2
    anchors = {}
    for item in args.anchor:
        ref, _, path = item.partition("=")
        feat = embed(detector, recognizer, path)
        if feat is None:
            print(json.dumps({"verdict": "UNVERIFIABLE",
                              "reason": f"wajah anchor {ref} "
                                        "tidak terdeteksi"}))
            return 2
        anchors[ref] = feat
    collisions = []
    for a, b in itertools.combinations(sorted(anchors), 2):
        sim = cosine(recognizer, anchors[a], anchors[b])
        if sim >= args.collision_threshold:
            collisions.append({"pair": [a, b], "similarity": sim})
    frames = []
    worst = None
    for frame in args.frame:
        feat = embed(detector, recognizer, frame)
        if feat is None:
            frames.append({"frame": frame,
                           "verdict": "UNVERIFIABLE"})
            continue
        sims = {ref: cosine(recognizer, feat, feat_a)
                for ref, feat_a in anchors.items()}
        best = max(sims, key=sims.get)
        entry = {"frame": frame, "best_match": best,
                 "similarity": sims[best],
                 "verdict": "PASS" if sims[best]
                 >= args.drift_threshold else "DRIFT"}
        frames.append(entry)
        if worst is None or sims[best] < worst["similarity"]:
            worst = entry
    verdict = "MERAH" if collisions or any(
        f["verdict"] == "DRIFT" for f in frames) else "HIJAU"
    print(json.dumps({"verdict": verdict,
                      "cast_collisions": collisions,
                      "frames": frames, "worst_frame": worst},
                     indent=2, ensure_ascii=False))
    return 1 if verdict == "MERAH" else 0


if __name__ == "__main__":
    sys.exit(main())
