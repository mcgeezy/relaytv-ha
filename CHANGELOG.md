# Changelog

## 0.7.0

- Add config-flow and options-flow translations across all nine RelayTV
  languages (`en`, `es`, `de`, `fr`, `pt-BR`, `pt`, `ja`, `pl`, `ar`, and `he`).
- Add `config.abort` translations (`already_configured`, `reauth_successful`,
  and `reconfigure_successful`) across `strings.json` and all locale catalogs.
- Add automated BCP-47 filename, key-tree, and placeholder parity checks in
  `tests/test_translations.py`.

## 0.6.1

- Redact IP camera and NVR credential query parameters (`user`, `username`,
  `usr`, `pass`, `passwd`, `password`, `pwd`) in addition to embedded userinfo
  on `rtsp://`, `rtsps://`, and `http(s)://` media URLs, staying in sync with
  RelayTV server redaction rules.
- Document a `relaytv.play_temporary` RTSP camera/doorbell interruption example
  with automatic playback resume.

## 0.6.0

- Add native `media_player.play_media` support for URLs and local media-source
  files, including announcements, enqueue modes, and playlist clearing.
- Add `relaytv.enqueue`, `relaytv.clear_queue`, `relaytv.cancel_temporary`, and
  `relaytv.jump_to_live` services, plus playlist and preserve-current playback
  options for existing services.
- Insert play-next items using their stable queue IDs and honor announcement
  and enqueue options for local uploads.
- Expose provider, live-stream, DVR, and server-version metadata, identify
  provider media when playback URLs are omitted, and publish DVR-only updates.
- Clear stale metadata after playback stops and align overlay positions with
  the RelayTV server.
- Redact Plex tokens from media URLs and reject malformed base URL hosts and
  ports safely.

## 0.5.0

- Prefer RelayTV's versioned local WebSocket for media-player state updates.
- Fall back automatically to the compatible SSE stream and then adaptive
  `/status` polling when WebSocket connectivity is unavailable.
- Refresh authoritative state after sequence gaps or reconnects, including
  server restarts that reset the process-local sequence.
- Retire stale transports during unload, reconfiguration, and server changes
  so an old connection cannot update the replacement entry.
- Advertise the integration as `local_push` while retaining compatibility with
  RelayTV servers that do not expose realtime capability discovery.

## 0.4.0

- Remove credentials from media-player state and stored resume keys, migrate
  legacy resume data, and cap the resume store at 500 entries.
- Add optional RelayTV bearer-token configuration, setup validation,
  reauthentication, and reconfiguration flows.
- Report connection, authentication, and server errors instead of silently
  treating failed actions as successful.
- Prevent an invalid explicit service target from falling back to a different
  RelayTV server and preserve the selected sidebar target during startup.
- Add native mute support, accurate zero-valued media properties, stable
  Home Assistant device metadata, and quieter idle-state event handling.
- Add a pinned Home Assistant 2026.7 test environment and GitHub Actions CI.

Security note: older Home Assistant recorder rows can retain media identifiers
written by an earlier integration release. Rotate any affected upstream media
API credentials and purge the RelayTV entity's old recorder history if those
identifiers contained secrets.

## 0.3.12

- Fix the HACS release archive layout so `manifest.json` installs directly
  under `/config/custom_components/relaytv/`.

## 0.2.3

- Fix HA seek bar by providing media_position_updated_at.
- Add entity_picture support (thumbnail) when RelayTV status includes artwork fields.
- Improve seek/volume command payload compatibility.

## 0.2.2
- Fix `relaytv.smart_url` behavior: prefer enqueue/smart endpoints and avoid replacing current playback when possible.
## v0.2.1
- Fix OptionsFlow crash (`config_entry` is a read-only property in recent Home Assistant versions)

## v0.2.0
- Add `media_player.relaytv` entity backed by RelayTV HTTP API
- Add `relaytv.smart_url` service for automations / Companion App sharing

## v0.1.0
- Initial HACS-ready release of **RelayTV Panel**
- Adds a sidebar iframe panel pointing to a configurable RelayTV base URL
