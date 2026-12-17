---
name: low-ram-performance
description: "Make a desktop app run well on modest machines (for example 8 GB of RAM shared with a game or browser): measured memory budget, shared buffers and bounded queues. Use when performance or memory is constrained."
---

# Low-RAM Performance

Use when a desktop app must run well on modest machines, for example
8 GB of RAM shared with a game or a browser.

## Set a budget and measure it

- Write down a memory and CPU budget before building features, and log
  real usage in every test build instead of guessing.
- Test on the weakest machine you claim to support, at the resolution
  and fps you promise, not only on the development machine.

## Spend memory once

- Prefer native UI over an embedded browser when the app is mostly
  controls and a video preview; a webview can cost more RAM than the
  feature it displays.
- Share buffers instead of copying them: one encoded stream for every
  destination, one frame texture for preview and encoding.
- Bound every queue. An unbounded queue between capture, encoder and
  network turns a slow destination into growing memory.
- Pause polling and timers when the window is hidden or minimized.
