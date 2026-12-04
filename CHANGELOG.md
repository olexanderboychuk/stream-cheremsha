# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.25.0] - 2026-12-04

### Added

- Icon-only buttons are a control of their own: quiet at rest, a surface box on hover and when the tool is selected, a red hairline on destructive actions, a visible ring on keyboard focus, tooltips, and sizes 30/32/40 for toolbars, cards and the layout editor.
- Destructive buttons (`Видалити` / `Delete`) read as a red label with a red hairline on a neutral surface, never as a red slab.
- The widget editor's footer and preview labels follow the app language: Reset, Copy URL, Save and apply, Show preview.

### Changed

- One button language everywhere: the Donations service cards and their history page, Soundpad (add, modal footer, empty state, library retry), Actions (rules, actions, editor footer, copy/delete), Widgets (gallery create, layout save, instance copy/open), Docks, the universal widget editor, the source cards and the service card all use the shared controls. Labels are centered, the radius is 6, the height is 34, hover steps the surface (the amber CTA never brightens), the press compresses to 0.98, and every button is Tab-reachable with the focus ring visible.
- The kebab (⋮) menu button on source cards is a real control with keyboard focus and a matching SVG glyph.

### Fixed

- The amber CTA label sat off-centre and drew a dark edge along the fill; the label is now centered in the fill with the dark ink glyph.
- Card buttons collapsed to their padding, so the platform connection rows overlapped and clipped their labels (`Sign in with browser`, `Sign in with Google (viewer)`, `Forge saved Google client JSON…`).
- The refresh action on the service history page rendered with no glyph: the dark-ink variant of the icon was missing.

## [0.24.5] - 2026-10-15

### Fixed

- Edge TTS synthesis failed with HTTP 403 on every request: Microsoft's readaloud endpoint now rejects the Sec-MS-GEC v1 token at the WebSocket handshake. `edge-tts` is raised to `>=7.3.1`, which sends the v2 token and fixes locale-dependent server date parsing. `list_voices` kept working (plain HTTPS GET, no token), which made the failure look like a voice-selection problem.

## [0.24.4] - 2026-10-06

### Added

- Balloon Hunter overlay widget (TikTok gifts): balloons float upward continuously, each carrying a real gift from the bundled catalog. Spawn rarity follows five coin-value tiers (cheap gifts often, legendary rarely); a gift event pops the matching balloon via a homing projectile comet (squeeze → flash → confetti → gift/value/sender popup) with combo effects and tiered pop SFX (normal/gold/epic). Full editor settings: balloon count, spawn interval, float speed, gold/epic coin thresholds, combo window, particle caps.
- Chat widget themes: seven chat bubble themes (`classic`, `inferno`, `abyss`, `imperial`, `cyber`, `frost`, `bloodmoon`) selectable in settings.
- Universal font picker in the widget editor: a compact trigger showing the current font rendered in itself; clicking opens a modal dialog with search, live preview, and the full system font list. Font family fields are now editable across widget types.
- Battle Royale overlay: epic animated background — drifting nebula blobs in team colors, twinkling stars, and light streaks.

## [0.24.3] - 2026-10-02

### Fixed

- Windows Defender flagged `CheremshaUpdater.exe` as `Trojan:Win32/Wacatac.H!ml` (ML heuristic false positive). Three hardening changes to lower the score:
  - Both shipped `.exe` files now embed a full Windows version resource (company, product, file/product version, description, copyright).
  - Authenticode verification no longer spawns `powershell Get-AuthenticodeSignature`; signature + publisher checks run in-process via `WinVerifyTrust`/crypt32 (`updates/signature.py`).
  - The updater builds as a Nuitka `--standalone` folder (`CheremshaUpdater.dist/`) instead of a `--onefile` self-extractor; the launcher stages and runs it from a temp copy outside the install dir.
- Fixed a release version mismatch: `__init__.py` lagged `pyproject.toml` (`0.24.1` vs `0.24.2`); both are now `0.24.3` as CI requires.

## [0.24.2] - 2026-10-02

### Changed

- Widget gallery: removed placeholder cards for widget types with no instances. The gallery now lists only user-created widget instances; an empty gallery shows a localized "No widgets yet" hint with a pointer to the create tile.
- Gallery stats now count only stored instances (no more phantom "active" placeholders for unused types).

## [0.24.1] - 2026-10-01

### Fixed

- Soundpad HOLD hotkeys stalled ~2s: pynput's XRecord full-stream monitor delivered key events late. Hotkeys now prefer per-combo XGrabKey passive grabs (server-side delivery) with pynput as a per-combo fallback.
- Soundpad HOLD behaves like RESTART-with-repeat: a fresh press stops strays and starts instantly (no cooldown gate), the loop repeats while held, release cuts promptly.
- Soundpad press path does no blocking I/O (in-memory audio cache, deferred stats persist, silent SFX warmup).
- Log spam: disabled aiohttp access logging (OBS poll flood), silenced httpx update-checker lines, ffmpeg stderr now decodes as text instead of byte-repr.

## [0.24.0] - 2026-09-29

### Added

- Stream Info overlay widget: new standalone widget type showing stream info, split out of the social rotator (`social_rotator` is now social-only), with editor, preview, and layout support.
- Per-platform chat message filters in the Chat widget settings.
- Battle Royale: DRAW banner and localized toast when a battle ends without a winner.

### Changed

- Battles end as a draw when the series is exhausted (no team has a majority after the configured best-of rounds).

## [0.23.7] - 2026-09-27

### Added

- Gift Rush: opt-in sound effects (`sound_enabled`, off by default) played through a small QMediaPlayer pool so overlapping SFX do not hijack TTS audio or race during backend construction.
- Gift Rush: live preview patch — config saves now apply to the running overlay preview in real time via pubsub.

### Removed

- Gift Rush: ribbon effects removed from the burst effect set.

## [0.23.6] - 2026-09-26

### Added

- Guard tests: every widget type is present in the layout whitelist and in the layout browser.

### Fixed

- Gift Rush: template braces (f-string style `{{ }}`) are now collapsed before rendering, so CSS/JS render correctly; SVG fills use inline styles so CSS variables resolve; gift text no longer wraps; concurrent gifts are jittered so bursts do not stack in the same spot.
- Gift Rush: gift icons fall back to the bundled 451-gift catalog when a live event carries no icon, and to the generic SVG when the image fails to load.
- Layouts: `battle` and `gift_rush` are now in `SUPPORTED_LAYOUT_WIDGETS` (they were silently dropped from layouts on save).

## [0.23.5] - 2026-09-26

### Added

- Casino-style Battle overlay moments: JACKPOT flash on big gifts and wins, gold round-spin glow at new round start, "no winner" badge for drawn rounds, animated idle coin, and chip-styled event log.

### Fixed

- Battle widget stuck on round 1: drawn (0-0) rounds now advance to the next round instead of replaying round 1 endlessly.

## [0.23.4] - 2026-09-25

### Added

- Added battle overlay widget: full-width 3-column grid, score bar, gift prompt, and winner screen.
- Added battle engine with event reactions and settings-tab lazy warm-up.

### Fixed

- Fixed battle tick and live overlay rendering.

## [0.23.3] - 2026-09-23

### Fixed

- Fixed TTS playback and refactored TTS queue logic.

## [0.23.0] - 2026-09-15

### Added

- Added action message placeholders with preview and validation in the Actions editor.
- Added per-action SFX volume control in the audio sink.
- Added settings section icons (general, AI, music, OBS, Telegram, updates).

### Changed

- Improved music player queue handling and yt-dlp stream URL resolving.
- Reworked social rotator overlay (rotation logic, controller, layout handling).
- Enhanced Actions and Widgets views, widget editor controls, and main window navigation.
- Extended localization strings.

## [0.22.0] - 2026-09-11

### Fixed

- Fixed WebSocket event delivery for non-main widget instances: all widget instances in layouts and standalone browser sources now properly receive stream events (chat, activity, stream goals, online viewers, likes, pet updates, etc.).
- Fixed live reload of widget settings when saving custom instances in the UI.
- Fixed layout preview to trigger preview events for specific widget instances present in the layout.

### Changed

- Redesigned Docks and UI components with enhanced layouts, activity dock, and navigation styling.

## [0.21.0] - 2026-09-11

### Added

- Added a standalone Windows updater executable that waits for Cheremsha to exit before launching the installer.
- Added visible updater progress, cancellation, localized status messages, and updater startup error handling.

### Changed

- Windows update downloads now use atomic `.part` files, report progress, support cancellation, and validate the downloaded artifact before installation.
- Windows builds package the independent updater alongside the main application.
- AppImage creation no longer passes the unsupported `--mksquashfs-opt` option.

## [0.20.0] - 2026-09-10

### Added

- New layouts navigation with migration support for legacy scenes.
- Redesigned layouts editor controls and visual presentation.
- Refreshed Actions, Widgets, Docks, and service-card UI with new assets.

### Changed

- Updated TikTokLive dependency and refreshed related Actions UI.

## [0.19.1] - 2026-09-08

### Fixed

- Windows silent auto-update no longer installs a second copy when the app lives in a custom folder: the updater passes the running install dir explicitly via `/D=...` instead of relying only on the registry.
- NSIS installer registry moved to a dedicated `...-Setup` key (the old shared key collides with `QSettings`, which is case-insensitive on Windows); legacy `InstallDir` is read as fallback and migrated, `/D` always wins, uninstall no longer wipes user settings.

## [0.19.0] - 2026-09-07

### Added

- Platforms page redesign to match the reference dashboard: dual headers with LIVE badge and stream clock, ~37/63 column split with breathing room around the center divider, expanded Twitch card, side-by-side TikTok/Twitch analytics with metric tiles, event feeds with per-row avatars and a full-log action.
- Real user avatars in analytics event feeds (TikTok/YouTube/Kick where the source provides them) with circular Canvas crop and initial-letter fallback; TikTok gift events show the gift icon, falling back to the bundled 451-item gift catalog (which is now actually loaded).
- Subtle entrance animation for newly arrived feed events.
- Overlay controllers publish patches synchronously instead of scheduling loop tasks.

### Fixed

- Collapsed platform cards: toggle switch no longer overflows the card boundary (bounded content container, flexible text cell, fixed-size controls; collapsed height 82px with bottom padding).
- Platform/metric icons use layout-safe sizes instead of implicit raster sizes.

## [0.18.1] - 2026-09-07

### Fixed

- Downgraded PySide6 to 6.11.0 (the 6.11.2 update regressed the desktop UI).

## [0.18.0] - 2026-09-07

### Added

- **CAM // LINK — Live Webcam Frame** overlay (`/overlay/webcam_frame`): a decorative animated cyberpunk HUD frame for surrounding a webcam/browser-source area in OBS. The center stays fully transparent for the camera; all effects (layered neon rails, unique corners, perimeter energy flow, breathing glow, rare light sweep, micro-glitch, sparks, boot/shutdown sequences) live on the border only.
- 6 theme presets (Neon Cyber, Synthwave, Toxic System, Ice, Amber Core, Critical), 3 effect intensities, and per-effect toggles (energy flow, breathing glow, light sweep, micro glitch, sparks, CRT, status indicator, boot/shutdown animation), plus scale % and a custom cam label — all editable from the Widgets editor.
- Respects `prefers-reduced-motion` and keeps particle/glitch effects bounded for long-running streams.

## [0.17.0] — 2026-09-04

### Added

- **Universal Social Rotator** overlay (`/overlay/social_rotator`): rotating cyberpunk social HUD with platform hero, NEXT countdown, secondary platform cards, and a bottom stats strip (latest follower, donations, stream time, top donator, online).
- Widgets editor for platforms (add/remove/reorder), rotation interval, transition presets, themes, effect toggles, background opacity, and per-stat visibility.
- Ukrainian / English strings for Social Rotator and Stream Goal overlays and their widgets settings (driven by the app UI locale).

### Fixed

- Social Rotator stream timer no longer stays at `00:00:00` after TikTok connect resets the session.
- Social Rotator HUD fills the browser source area more reliably and keeps text readable on short/wide layouts.

## [0.16.0] — 2026-09-04

### Added

- **Live Leaderboard** overlay (`/overlay/live_leaderboard`): rotating cyberpunk broadcast ranking show for this TikTok stream (likes, gifts, shares, comments, weighted contributors).
- Presentation scenes: Hall of Fame, Arena, and Energy Network; Python-owned rotation timeline with browser transitions; widgets editor for sources, scenes, sequence, scale, and animation options.
- Ukrainian / English overlay strings driven by the app UI locale.

## [0.15.0] — 2026-09-03

### Added

- **Stream Goal** overlay (`/overlay/stream_goal`): cyberpunk digital-core goal tracker for follows, likes, gifts, shares, and comments.
- Progress-driven core animation tiers (idle → critical → CORE BREACH), per-event reactions, skins/themes, accent color, milestones/combo, and in-widget **scale %** (resizes content inside the overlay box without zoom overflow).
- Widgets editor settings for goal type, target values, skin, accent, scale, animation intensity, and reset behavior.

## [0.14.3] — 2026-09-02

### Added

- TTS username whitelist in Audio settings: when non-empty, only listed chat users are spoken.

### Fixed

- TTS whitelist now also matches TikTok `unique_id` / `@handle`, not only the display nickname shown in chat.

## [0.14.2] — 2026-09-01

### Added

- Trigger event handling for Kick, Twitch, YouTube, and TikTok in the Actions view, with platform-aware event types and merge logic when switching platforms.

## [0.14.1] — 2026-08-31

### Added

- Kick platform support, including chat, OAuth sign-in, analytics, viewer counts, messages, and action triggers.
- Automatic Kick OAuth token refresh with rotated credentials persisted to the OS keyring.

### Changed

- Kick OAuth client secrets are optional in the PKCE flow and can be embedded into release builds.
- Overlay tunnel configuration and SSL certificate renewal are handled more reliably at runtime.

### Fixed

- Kick sign-in errors no longer run a nested Qt event loop inside an asyncio task.
- Kick actions display the correct platform icon.

## [0.14.0] — 2026-08-27

### Added

- Kick sign-in: build-time embedding of `STREAM_CHEREMSHA_KICK_CLIENT_ID` / `STREAM_CHEREMSHA_KICK_CLIENT_SECRET` via `cheremsha-build`; GitHub Release CI reads them from repository secrets (values are compiled into the binary, so users no longer need to set env vars to sign in to Kick).
- Kick token auto-refresh: the app now refreshes the OAuth access token via the refresh-token grant (Kick rotates refresh tokens; the new pair is persisted to the OS keyring), so long sessions keep working without re-signing in.

### Changed

- Kick OAuth client secret is optional: the flow only sends it when configured (PKCE is always used). Note: Kick currently requires the secret even with PKCE, so keep it set.

### Fixed

- Kick sign-in error dialogs no longer run a nested Qt event loop from inside the asyncio task, which previously produced `RuntimeError: Cannot enter into task ... while another task is being executed` and noisy crash logs.
- Actions view now recognizes `kick_*` action trigger keys so Kick actions show the correct platform icon.

## [0.13.1] — 2026-08-26

### Fixed

- Kick sign-in: default redirect URI changed from `http://localhost/callback` to `http://localhost:8080/callback` so it matches the registered Kick OAuth app and PKCE sign-in completes successfully.
- Actions view: added the missing `modelData` declaration to the QML `ListView` delegate so action items render correctly.

## [0.13.0] — 2026-08-25

### Added

- **Kick platform** support:
  - Realtime chat via Kick's Pusher WebSocket (outbound — no public URL or tunnel required)
  - Official REST + OAuth 2.1 (PKCE) sign-in with a local callback server; tokens stored in the OS keyring
  - Kick Connections card, analytics panel, footer/status routing, per-platform TTS, and auto-start
  - Viewer counts and message sending via the official Kick API
  - Action triggers for Kick chat, follows, subscriptions, gift subscriptions, and KICKS gifts
  - Kick presence in chat/activity/online docks and the Online overlay

## [0.12.0] — 2026-08-25

### Added

- **Community World** overlay (`/overlay/community_world`): a live Ukrainian-village that grows with chat — follows build houses, likes fill the well, shares build bridges, gifts unlock monuments and towers, and level-ups unlock the castle. Includes live quest board (4 quest slots), XP/levels, recognition feed, viewer passports with badges, all-time village elders (SQLite), and animated celebrations (confetti, new-building pop-ins). Configurable themes (pixel / fantasy / cyber / ukrainian), **compact vertical layout** for narrow widgets under the chat on vertical streams (the village stays as a live background scene), quiet mode, XP weights, quest targets, and display toggles in the Widgets editor.

## [0.11.2] — 2026-07-23

### Changed

- Release workflow: temporarily disable VirusTotal scan so publish no longer waits on that job.

## [0.11.1] — 2026-06-26

### Fixed

- VirusTotal CI upload: include API key headers on the file upload POST request.

## [0.11.0] — 2026-06-26

### Added

- **Stream Pet** overlay: interactive on-stream companion with evolution, presets, localized phrases, and session persistence.
- Big Picture **analytics** and **platform cards** panels (QML components).
- VirusTotal scanning of release artifacts in the GitHub Actions release workflow (`scripts/ci/virustotal_scan.py`).

### Changed

- Connections view refactored into reusable QML components (`ConnTheme`, `ConnPillButton`, `PlatformCardsPanel`, etc.).
- Widgets view expanded for Stream Pet configuration and overlay management.
- Top gifters and top likers overlays updated for consistency with the new overlay stack.

## [0.10.0] — 2026-06-16

### Changed

- Chat popout: replace Minimize with Close; independent font settings persisted in QSettings; own message view synced from history instead of sharing the main chat document.
- Chat popout: top-level window (no Qt parent) so Windows does not minimize it with the main window; closes when the main window exits.

## [0.9.0] — 2026-06-16

### Changed

- YouTube integration: explicit CA bundle for httplib2 in standalone (Nuitka) builds; invalidate and rebuild the Data API client after SSL/runtime errors.
- YouTube chat supervisor restarts after poll/fallback cycles instead of exiting (fixes UI toggle snapping off in Nuitka builds).
- Nuitka build: bundle `googleapiclient`, `httplib2`, `chat_downloader`, and related packages for YouTube.

## [0.8.0] — 2026-06-16

### Added

- **Points economy** for song requests: viewers earn balance from likes, shares, follows, watch time, and TikTok gifts; configurable costs and rates in a new Points settings dialog.
- **TikTok ↔ Telegram linking** via a one-time word code typed in live chat, with anti-abuse cooldowns for follow/share farming.
- SQLite persistence for points balances, ledger, and cross-stream cooldowns.
- TTS speech rate control in Audio settings (50–200%, 100% = normal). Applies natively for Edge voices and via ffmpeg `atempo` (pitch-preserving) for Google, persisted between runs.
- Tests for points domain, SQLite store, settings dialog, TikTok link challenge, TTS rate, and YouTube Data API runner.

### Changed

- TikTok chat source: engagement events feed the points ledger; gift coin totals stored for conversion.
- Telegram bot: points balance checks and TikTok link flow for song requests.
- YouTube chat source refactored for clearer Data API polling.

### Removed

- Bundled RVC voice model assets (Stalker bandit `.pth` / index files).

## [0.7.3] — 2026-06-15

### Fixed

- Linux AppImage build: set `APPIMAGE_EXTRACT_AND_RUN=1` when invoking appimagetool.
- Linux release CI: add `libfuse2` so AppImages run on systems without FUSE3.

## [0.7.2] — 2026-06-14

### Fixed

- Linux AppImage build: correct path when copying `cheremsha.desktop` into the AppDir.

### Added

- `scripts/ci/cheremsha.desktop` for AppImage desktop integration (name, icon, categories).

## [0.7.1] — 2026-06-14

### Added

- Normalized keystroke and mouse button tags in actions simulation for consistent recognition across input backends.

### Changed

- CI and release workflows: disable Microsoft and Azure apt repositories before installing PySide6 system libraries on Linux.

### Removed

- Audio backend test suite (normalization and settings tests).

## [0.7.0] — 2026-06-13

### Added

- YouTube Super Chat, Super Sticker, and Member events for actions and donations UI.
- Cloudflare tunnel provider for overlay URLs (embedded credentials, cloudflared install prompts).
- Linux AppImage release job in GitHub Actions.
- RVC voice model assets (Stalker bandit) bundled for release builds.
- Tests for Cloudflare tunnel, tunnel secrets, embedded build config, and YouTube quota fallback.

### Changed

- Actions engine and QML views extended for new YouTube event types and placeholders.
- Overlay tunnel API and Connections UI: Cloudflare alongside ngrok.
- Release workflow: AppImage build, `latest.json` generation, NSIS version injection.
- README: Cloudflare tunnel setup instructions.

## [0.6.0] — 2026-06-12

### Added

- qasync-safe asyncio helpers (`asyncio_qt.py`) to prevent task re-entry issues in the Qt event loop.
- Runtime diagnostics (`diagnostics/runtime.py`) for asyncio and thread failures, with optional heavy diagnostics.
- Overlay UI locale helper (`ui_locale.py`) for localized overlay strings.
- Tests for asyncio helpers, runtime diagnostics, and audio backend.

### Changed

- Battle Royale and King of Live overlays: localization support.
- Main window: asyncio/Qt integration and error-handling improvements.

## [0.5.0] — 2026-05-31

### Added

- **Battle Royale** TikTok overlay: event PvP by gifts (HP, crit hits, timer, fatality FX), manual/auto start from Widgets, hall of fame on KING overlay, VIP gold chat nick for winners.
- Overlay tunnel: ngrok integration for public overlay URLs (install, domain config, QML API).
- Twitch EventSub/Helix: profile picture handling for chat and overlay display.
- Battle Royale wins persistence (SQLite) and expanded TikTok gifts catalog support.

### Changed

- Dependencies: `pyngrok` for overlay tunnel support.
- Activity dock, YouTube discovery, TTS sanitization, and actions engine updates for Battle Royale flow.
- README: overlay URL and ngrok configuration instructions.

### Fixed

- Windows: suppress console window flash for `ffprobe` and `mpv` subprocesses during audio playback.

## [0.4.0] — 2026-05-15

### Added

- MusicBrainz integration to screen artists linked to Russia during song requests (Telegram / moderation flow).
- Actions: cross-platform keystroke simulation (`pynput`, Windows `interception-python`).
- TikTok chat source: stable user identification key for downstream logic.

### Changed

- Dependencies: `pynput`, `interception-python` for input simulation.
- Localization strings for song-filter / moderation messages.

### Fixed

- CI: validate Genius token before using `lyricsgenius`; module-level imports for reliable test setup.

## [0.3.0] — 2026-05-13

### Added

- TikTok Live: optional Genius.com lyrics screening before going live (ruleset, UI, Telegram notices).
- Dependencies: `lyricsgenius` for lyrics lookup.

### Changed

- YouTube/TikTok chat sources, OBS control, music player, and connections UI updates supporting the new flow.

## [0.2.0] — 2026-05-08

### Added

- GitHub Releases auto-update flow (manifest generation and update client/downloader).
- Pre-commit configuration.

### Changed

- Audio playback: Qt sink improvements and engine/playback hardening.

## [0.1.8] — 2026-05-07

### Added

- Ukrainian localization module (`l10n`) and UI localization improvements.
- YouTube download resolver based on `yt-dlp`.
- Music settings editor improvements.

### Changed

- Actions editor: improved Random MyInstants UA workflow, including word filters and UI layout.
- Actions engine: dispatcher updates and validation hardening.

### Fixed

- UI: avoid autosave focus loss while editing `skip_words`.
- TikTok gifts: small refactor for readability.

## [0.1.3] — 2026-05-07

### Added

- OpenAI-based moderation module and tests.
- TTS text sanitization pipeline and tests.
- `paths` helper and related coordinator, UI, and actions updates.

### Changed

- Release (Nuitka) CI: `cheremsha-build` runs with `--low-memory` and a single job for more reliable GitHub Actions builds.

### Other

- Comment and formatting consistency in several modules after merging PR #5.

[0.13.1]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.13.0...v0.13.1
[0.13.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.11.2...v0.12.0
[0.11.2]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.11.1...v0.11.2
[0.11.1]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.11.0...v0.11.1
[0.11.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.7.3...v0.8.0
[0.7.3]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.7.2...v0.7.3
[0.7.2]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.1.8...v0.2.0
[0.1.8]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.1.7...v0.1.8
[0.1.3]: https://github.com/olexanderboychuk/stream-cheremsha/compare/v0.1.2...v0.1.3
