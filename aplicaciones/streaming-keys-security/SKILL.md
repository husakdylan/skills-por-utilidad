---
name: streaming-keys-security
description: "Store and send stream keys, RTMP URLs and similar live-platform credentials safely: never in code, repo or logs, encrypted locally, independent reconnection per destination. Use in streaming apps that handle platform keys."
---

# Streaming Keys Security

Use when an app stores or sends stream keys, RTMP URLs or similar
credentials for live platforms.

## Treat keys as passwords

- Never put a stream key in source code, a repository, a screenshot, a
  log line or an error message. Mask it in the UI by default.
- Store keys locally, encrypted with the OS credential protection
  (DPAPI on Windows), never in a plain-text config file.
- Send a key only to the platform it belongs to, over RTMPS when the
  platform supports it.

## Fail per destination, not globally

- Give each destination its own connection, queue and reconnect loop, so
  one platform dropping does not interrupt the others or the recording.
- Reconnect with backoff and show per-destination status; do not retry
  in a tight loop against a platform that rejected the key.
- When a key is rejected, say so plainly and stop, instead of hiding the
  failure behind endless retries.
