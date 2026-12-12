#!/usr/bin/env python3
"""
Mandatory Render Quality & Optical-Flow Audit Script for saas-motion-video-director (v5.1).
Uses 1-frame stride (30fps) so real 6-10f whip transitions register accurately without rewarding
background-grid jitter or fake logo wiper doors.

Usage:
  python3 scripts/audit_render.py <video.mp4> --module <module_id> [--out-dir audit_out]
"""
import argparse
import json
import os
import sys
import cv2
import numpy as np

MODULE_THRESHOLDS = {
    "micro_interaction_loop": {"max_static_pct": 25.0, "min_active_pct": 30.0, "min_p99_px_s": 1400.0, "min_burst_ratio": 4.0},
    "enterprise_sizzle":      {"max_static_pct": 30.0, "min_active_pct": 22.0, "min_p99_px_s": 1200.0, "min_burst_ratio": 4.0},
    "agentic_workspace":      {"max_static_pct": 52.0, "min_active_pct": 10.0, "min_p99_px_s": 800.0,  "min_burst_ratio": 3.0},
    "mobile_editorial_dark":  {"max_static_pct": 48.0, "min_active_pct": 18.0, "min_p99_px_s": 1000.0, "min_burst_ratio": 3.5},
    "event_kinetic_teaser":   {"max_static_pct": 35.0, "min_active_pct": 22.0, "min_p99_px_s": 1000.0, "min_burst_ratio": 3.5},
}


def audit(video_path: str, module: str, out_dir: str) -> int:
    os.makedirs(out_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"ERROR: Could not open {video_path}", file=sys.stderr)
        return 2

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # 1. Check Frame 0 non-black / non-blank
    ok, f0 = cap.read()
    if not ok:
        print("ERROR: Could not read frame 0", file=sys.stderr)
        return 2
    f0_gray = cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY)
    f0_mean = float(np.mean(f0_gray))
    f0_std = float(np.std(f0_gray))
    f0_is_dead_black = (f0_mean < 4.0 and f0_std < 3.0)

    # 2. Generate 24-frame contact sheet (4x6) for mandatory visual inspection
    idxs = np.linspace(0, max(0, total_frames - 1), 24, dtype=int)
    tiles = []
    for idx in idxs:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(idx))
        ok_t, frm = cap.read()
        if not ok_t:
            frm = np.zeros((270, 480, 3), dtype=np.uint8)
        else:
            frm = cv2.resize(frm, (480, 270))
        t_s = idx / fps
        cv2.rectangle(frm, (0, 0), (138, 28), (0, 0, 0), -1)
        cv2.putText(frm, f"{t_s:05.2f}s (f{idx})", (6, 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.52, (0, 255, 180), 1, cv2.LINE_AA)
        tiles.append(frm)
    sheet = np.vstack([np.hstack(tiles[r * 4:(r + 1) * 4]) for r in range(6)])
    sheet_path = os.path.join(out_dir, "audit_sheet.jpg")
    cv2.imwrite(sheet_path, sheet, [int(cv2.IMWRITE_JPEG_QUALITY), 88])

    # 3. Optical flow (240x135, 1-frame stride, scaled to 1080p px/s)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    ok, prev = cap.read()
    prev_g = cv2.cvtColor(cv2.resize(prev, (240, 135)), cv2.COLOR_BGR2GRAY)
    mags = []
    scale_to_1080 = 1080.0 / 135.0
    while True:
        ok, frm = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(frm, (240, 135)), cv2.COLOR_BGR2GRAY)
        flow = cv2.calcOpticalFlowFarneback(prev_g, g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        mag = np.sqrt(flow[..., 0] ** 2 + flow[..., 1] ** 2)
        mags.append(float(np.mean(mag) * scale_to_1080 * fps))
        prev_g = g
    cap.release()

    arr = np.array(mags) if mags else np.array([0.0])
    static_pct = float(np.mean(arr < 15.0) * 100.0)
    active_pct = float(np.mean(arr > 80.0) * 100.0)
    median_px_s = float(np.median(arr))
    p90_px_s = float(np.percentile(arr, 90))
    p99_px_s = float(np.percentile(arr, 99))
    burst_ratio = float(p99_px_s / max(median_px_s, 1.0))

    thresh = MODULE_THRESHOLDS[module]
    failures = []
    if f0_is_dead_black:
        failures.append(f"DEAD_BLACK_FRAME_0 (mean={f0_mean:.1f}, std={f0_std:.1f})")
    if static_pct > thresh["max_static_pct"]:
        failures.append(f"TOO_STATIC ({static_pct:.1f}% > max {thresh['max_static_pct']}%)")
    if active_pct < thresh["min_active_pct"]:
        failures.append(f"TOO_LITTLE_ACTIVE_MOTION ({active_pct:.1f}% < min {thresh['min_active_pct']}%)")
    if p99_px_s < thresh["min_p99_px_s"]:
        failures.append(f"WEAK_WHIP_VELOCITY (p99={p99_px_s:.1f} px/s < min {thresh['min_p99_px_s']} px/s)")
    if burst_ratio < thresh["min_burst_ratio"]:
        failures.append(f"FLAT_MOTION_NO_WHIP_CONTRAST (p99/median={burst_ratio:.1f}x < min {thresh['min_burst_ratio']}x; avoid uniform Ken Burns creep or moving grid backgrounds)")

    result = {
        "video": video_path,
        "module": module,
        "resolution": f"{width}x{height}",
        "fps": round(fps, 2),
        "duration_s": round(total_frames / fps, 2),
        "frame_0_mean_luma": round(f0_mean, 2),
        "frame_0_std_luma": round(f0_std, 2),
        "static_pct": round(static_pct, 1),
        "active_pct": round(active_pct, 1),
        "median_px_s": round(median_px_s, 1),
        "p90_px_s": round(p90_px_s, 1),
        "p99_px_s": round(p99_px_s, 1),
        "burst_ratio_p99_over_median": round(burst_ratio, 1),
        "contact_sheet": sheet_path,
        "manual_visual_checklist": [
            "Zero background graph-paper / matrix grids",
            "Zero repeating branded logo wiper doors between scenes",
            "Zero overlapping text/layers or mobile notch collisions",
            "Focal coss ui Particles occupy 55%-85% of viewport width"
        ],
        "status": "PASS" if not failures else "FAIL",
        "failures": failures,
    }
    print(json.dumps(result, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("video", help="Path to rendered MP4")
    p.add_argument("--module", required=True, choices=list(MODULE_THRESHOLDS.keys()))
    p.add_argument("--out-dir", default="audit_out")
    args = p.parse_args()
    sys.exit(audit(args.video, args.module, args.out_dir))
