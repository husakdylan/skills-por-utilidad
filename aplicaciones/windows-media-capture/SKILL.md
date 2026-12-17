---
name: windows-media-capture
description: "Build a Windows desktop app that captures screen, windows, camera or audio and encodes video with hardware acceleration, keeping frames on the GPU. Use for Windows capture, recording or streaming apps."
---

# Windows Media Capture

Use when building a Windows desktop app that captures screen, windows,
camera or audio, or encodes video with hardware acceleration.

## Keep frames on the GPU

- Capture with Windows.Graphics.Capture and compose with Direct3D 11 so
  frames stay as GPU textures from capture to preview to encoder.
- Avoid copying frames through system memory; a CPU round-trip per frame
  is usually the difference between smooth and unusable.
- On hybrid-GPU laptops, log which adapter capture, composition and the
  encoder land on. A cross-adapter copy can silently ruin performance.

## Encode with hardware first

- Prefer the hardware H.264 encoder (NVENC on NVIDIA, QuickSync on Intel,
  AMF on AMD) through Media Foundation, with software encoding only as a
  fallback, and tell the user which one is active.
- Encode once and fan the same stream out to every destination and to
  local recording; never re-encode per destination.
- Verify with a real capture test on the target machine: adapter, real
  fps, CPU, RAM and errors logged, before building UI on top.

## Isolate unsafe platform code

- Keep FFI and `unsafe` in one platform module behind a safe API; the
  rest of the app should not need `unsafe` at all.
- Enumerate cameras and microphones through the OS (Media Foundation /
  WASAPI) instead of assuming device names or models.
