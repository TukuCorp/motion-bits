"""Sequential video-clip player for build_anim.py "clips" entries.

A clip entry plays a short Flow/video segment in place of the pose
panel for a time span (config "clips": [{"src": ..., "start": s,
"dur": d, "speed": x, "src_start": 0}] — "start"/"dur" are shot
seconds, "speed" is source seconds consumed per shot second,
optional "src_start" is the source offset in seconds). The clip
frame enters the normal frame loop before warps/camera/overlays, so
it receives exactly the same treatment as a pose drawing.

Frames are pulled with a monotonic cursor (the shot loop is
sequential), so only one frame is held in memory. The whole clip is
aligned once, globally, by registering its first frame to the panel
(ORB homography, same guardrails as pose registration in
build_anim.py) and applying that one transform to every frame —
per-frame registration would jitter. If registration is rejected the
clip plays unaligned.
"""
import cv2
import numpy as np


class ClipPlayer:
    def __init__(self, src, width, height, fps, panel_bgr=None,
                 src_start=0.0, speed=1.0, register_fn=None):
        self.width = int(width)
        self.height = int(height)
        self.fps = float(fps)
        self.speed = float(speed)
        self.cap = cv2.VideoCapture(str(src))
        if not self.cap.isOpened():
            self.cap.release()
            raise FileNotFoundError(f"clip not found: {src}")
        self.src_fps = self.cap.get(cv2.CAP_PROP_FPS) or self.fps
        self.src_start_idx = int(round(float(src_start) * self.src_fps))
        self._next = self.src_start_idx
        self._last = None
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, self._next)
        self.homography = None
        if panel_bgr is not None:
            if register_fn is None:
                from build_anim import register_pose
                register_fn = register_pose
            first = self.frame_at_offset(0)
            _, info = register_fn(panel_bgr, first, label=f"clip {src} first frame")
            if info.get("applied") and info.get("H") is not None:
                self.homography = np.array(info["H"], dtype=np.float64)

    def _advance(self, idx):
        """Read forward until source frame idx; hold last frame at EOF."""
        while self._next <= idx:
            ok, frame = self.cap.read()
            if not ok:
                break
            cur = self._next
            self._next += 1
            if cur == idx:
                self._last = frame
        return self._last

    def frame_at_offset(self, offset_frames):
        """Clip frame for shot offset (frames since the clip started)."""
        idx = self.src_start_idx + int(round(
            float(offset_frames) * self.speed * self.src_fps / self.fps))
        raw = self._advance(idx)
        if raw is None:
            raise RuntimeError("clip produced no frames")
        img = raw
        if img.shape[1] != self.width or img.shape[0] != self.height:
            img = cv2.resize(img, (self.width, self.height),
                             interpolation=cv2.INTER_LANCZOS4)
        if self.homography is not None:
            img = cv2.warpPerspective(
                img, self.homography, (self.width, self.height),
                flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return img.copy()

    def close(self):
        self.cap.release()
