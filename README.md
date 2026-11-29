<div align="center">

# BadgeMaxxer

**Discord badge leveling: Go Live stream time, game time and game variety.**

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9%2B-EDCB40?style=for-the-badge&logo=python&logoColor=white&labelColor=1a1a1a" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-EDCB40?style=for-the-badge&labelColor=1a1a1a" alt="Windows | Linux" />
  <img src="https://img.shields.io/badge/dependencies-websockets%20%7C%20davey-C9A40E?style=for-the-badge&labelColor=1a1a1a" alt="websockets | davey" />
  <a href="https://github.com/yuuslokrobjakkroval/BadgeMaxxer/stargazers">
    <img src="https://img.shields.io/github/stars/yuuslokrobjakkroval/BadgeMaxxer?style=for-the-badge&logo=github&logoColor=white&color=EDCB40&labelColor=1a1a1a" alt="GitHub stars" />
  </a>
</p>

</div>

---

## Badge lineup

| Badge | Suggested script name | Current implementation |
|---|---|---|
| HypeSquad | `hypesquad.py` | `HypeSquad/HypeSquad_Picker.py` |
| Quest | `quest.py` | Planned |
| Orb | `orb.py` | Planned |
| Last Meadow | `last_meadow.py` | Planned |
| Game Time | `game_time.py` | Menu option in `BadgeMaxxer.py` with limited badge progress |
| Game Variety | `game_variety.py` | Menu option in `BadgeMaxxer.py` |
| Streaming | `streaming.js` | `Streamer/Streamer.js` |
| Account Age | `account_age.py` | Planned |
| Gifting | `gifting.py` | Planned |

## Features

- **Game Time** (patched by Discord): few titles, long sessions. Defaults to 3 games for 10h each. Discord stopped counting these sessions in November 2026, so progress will most likely not move. The option stays in case that changes.
- **Game Variety**: the whole detectable catalog, short sessions. Defaults to all titles for 1h each.
- **Streaming**: real Go Live with `Streamer/assets/video.mp4` if you put a video there, otherwise a generated test video, run by `Streamer/Streamer.js` (Node.js) in its own window. It streams for the minutes you enter there, or until you stop it.
- **Level up all**: asks for all three up front, then runs them in order. Game Time is skipped unless you include it.
- **Inspect Profile**: lists the badges currently on your account.
- **HypeSquad Picker**: joins or leaves a HypeSquad house (Bravery, Brilliance, Balance) with the same account.

## Requirements

- Python 3.9 or newer
- Windows or Linux (the fingerprint option is Windows only)
- On Linux: `curl` or `wget`, and Python with `venv` (on Debian and Ubuntu: `python3-venv`). `wl-copy`, `xclip` or `xsel` (on KDE Plasma the built-in Klipper also works) are optional, for copying the token snippet and the GitHub login code and for pasting with Ctrl+V in the token prompts. `secret-tool` is recommended so tokens go to the desktop keyring instead of a plaintext file (Debian and Ubuntu: `libsecret-tools`, Arch and Fedora: `libsecret`).
- `websockets` and `davey` for the Watcher (voice and stream connection with DAVE encryption). The installers and BadgeMaxxer install them for you if missing.
- `truststore` (Python 3.10 or newer, optional): certificates are checked through the system like in a browser. The installers add it.
- For Streaming: Node.js 22.18 or newer with `npm`, and a release build of `ffmpeg` on PATH (development builds with a version like `N-129150` break the stream). BadgeMaxxer offers to install Node.js and ffmpeg if they are missing, and installs the two npm packages from `Streamer/package.json` into `Streamer/` on first use.

## Quick run

These commands require a published release with installer assets.

PowerShell:

```powershell
irm https://github.com/yuuslokrobjakkroval/BadgeMaxxer/releases/latest/download/install.ps1 | iex
```

This downloads BadgeMaxxer, the Watcher, the streamer and the HypeSquad picker into `%USERPROFILE%\BadgeMaxxer`, installs the Python packages that are missing (packages you already have are skipped), and starts it. Your `session.json` is never overwritten.

Linux:

```sh
curl -fsSL https://github.com/yuuslokrobjakkroval/BadgeMaxxer/releases/latest/download/install.sh | sh
```

This downloads BadgeMaxxer, the Watcher, the streamer and the HypeSquad picker into `~/BadgeMaxxer`, installs the Python packages that are missing into a virtual environment at `~/BadgeMaxxer/.venv` (packages already there are skipped), and starts it. Your `session.json` is never overwritten. On Debian and Ubuntu it first installs missing system packages (`python3-venv`, `curl`, `nodejs`, `npm`, `ffmpeg`) with `sudo apt-get`. The Watcher opens in your desktop's terminal, set `TERMINAL` to use another one.

### Verified installs

The installer pins to a release tag, downloads that release's `SHA256SUMS`, and checks every file against it before saving. A mismatch aborts the install and nothing is written.

Replace `YOUR_RELEASE_TAG` with a published tag in this repository to pin an exact version or inspect the installer before running it.

```powershell
$env:BADGEMAXXER_TAG = "YOUR_RELEASE_TAG"
irm https://github.com/yuuslokrobjakkroval/BadgeMaxxer/releases/download/YOUR_RELEASE_TAG/install.ps1 -OutFile install.ps1
notepad install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

On Linux:

```sh
curl -fsSLO https://github.com/yuuslokrobjakkroval/BadgeMaxxer/releases/download/YOUR_RELEASE_TAG/install.sh
less install.sh
BADGEMAXXER_TAG=YOUR_RELEASE_TAG sh install.sh
```

## Usage

```bash
python BadgeMaxxer.py
```

On Linux, run it with the Python from the installer's virtual environment:

```sh
~/BadgeMaxxer/.venv/bin/python ~/BadgeMaxxer/BadgeMaxxer.py
```

On first run it asks for your account token and a cookie (pasted, or fetched automatically), then saves them to `session.json` next to the script. Use **Refresh Credentials & Cookie** in the menu to update them later.

| Menu option | What it does |
|---|---|
| Level up all | Game Variety and Streaming in one run, Game Time only if you include it |
| Game Time (patched by Discord) | Long sessions on a few games, progress will most likely not move |
| Game Variety | Short sessions across many games |
| Streaming | Headless Go Live in a voice channel |
| Start Watcher | Opens the Watcher on an alt account in a new window |
| HypeSquad Picker | Joins or leaves a HypeSquad house |
| Inspect Discord Profile & Badges | Shows the badges on your profile |
| Refresh Credentials & Cookie | Updates cookie and analytics token |
| Configure Executable Fingerprint | Optional, Windows only |
| Exit | Quit |

## Streaming requirements

For stream time to count:

1. A second account or a friend must sit in the voice channel. Streaming alone in an empty channel is not counted.
2. **Use data to personalize my Discord experience** must be on (User Settings > Data & Privacy).

## Files

| File | Purpose |
|---|---|
| `BadgeMaxxer.py` | The main tool and menu |
| `lib/secret_store.py` | Keeps tokens out of plaintext: Windows DPAPI, Linux desktop keyring, and the masked token prompt. The `lib/` folder must sit next to `BadgeMaxxer.py` |
| `lib/auto_install.py` | Installs Node.js and ffmpeg for Streaming when they are missing |
| `HypeSquad/HypeSquad_Picker.py` | The HypeSquad house picker, started from the menu |
| `Watcher/stream_watcher.py` | Watcher entry point, for an alt account |
| `Watcher/watcher_voice.py` | Watcher voice websocket with UDP discovery and DAVE |
| `Watcher/watcher_common.py` | Watcher constants, redacted debug log, token storage |
| `Streamer/Streamer.js` | The Go Live streamer that Streaming opens in a new window |
| `Streamer/package.json` | Node packages for the streamer, with exact versions |
| `requirements.txt` | Python packages: `websockets`, `davey`, `truststore` |
| `session.json` | Token, cookie, fingerprint and totals (created on first run) |
| `Watcher/watcher_session.json` | Alt account token for the Watcher (created on first Watcher run) |
| `Watcher/watcher_support.json` | Remembers that the Watcher's account already joined the help server |
| `Streamer/streamertoken2.json` | Account token for the streamer, only when you start `Streamer.js` yourself (Streaming in BadgeMaxxer passes its own token) |
| `Streamer/streamer_stats.json` | Hours and sessions streamed, read by the Streaming menu |
| `data/games.json` | Cached games catalog from `cdn.discordapp.com/detectables/games.json`. Delete it to refresh. |

## Notes

- Badge progress usually syncs within 24 to 48 hours.
- `session.json` and `Watcher/watcher_session.json` keep the Discord tokens, cookie, analytics token, GitHub token and fingerprint encrypted with Windows DPAPI (tied to your Windows user) or in the Linux desktop keyring (needs `secret-tool` from libsecret). On Windows the files are also locked to your user with an ACL. Without `secret-tool` on Linux they fall back to plaintext with mode 0600 and a warning. Old plaintext files are migrated on the next start. This does not stop a program already running as you from asking for the secrets. Never share or commit these files.
- The GitHub login is only used to check your star and follow, and requests no scopes (public read only). To revoke it, remove the app under GitHub Settings > Applications.
- `Watcher/watcher_session.json`, `Watcher/watcher_debug.log` and `Watcher/watcher_support.json` are git-ignored. Do not commit them.
- `Streamer/streamertoken2.json` holds the streamer's token in plaintext (mode 0600 on Linux). Streaming from BadgeMaxxer does not create it: BadgeMaxxer leaves its token in `Streamer/streamertoken_handoff.json`, which `Streamer.js` reads and deletes on start (BadgeMaxxer removes it after two minutes, or when it exits, if the streamer never started). Both are git-ignored, never share or commit them.
- After the first login, BadgeMaxxer and the Watcher each join the BadgeMaxxer help server once per account (a captcha may open in the browser). Both fetch current Discord client properties from `cordapi.dolfi.es`.
- `CERTIFICATE_VERIFY_FAILED` on Windows: open https://github.com once in your browser so Windows downloads the missing root certificate, run the installer again to get `truststore`, or turn off HTTPS scanning in your antivirus.
- If the stream keeps restarting or the streamer stops with "the stream ended within a minute 5 times in a row", check the `[ffmpeg]` lines and run `ffmpeg -version`: a development build (version `N-...`) is the usual cause, install a release build.
- The Watcher needs all three files in `Watcher/`. `Streamer/Streamer.js` and `Streamer/package.json` must also be in the release. A release must contain every installed file in `SHA256SUMS`, or the installers stop with "no checksum listed".

## Disclaimer

This tool uses a user token and sends generated telemetry and streaming activity, which violates Discord's Terms of Service. Accounts using it can be banned. Use a throwaway account, at your own risk. This project is not affiliated with Discord.

## Contributors

<div align="center">
<table>
  <tr>
    <td align="center" width="140">
      <a href="https://discord.com/users/1065604516399026176"><img src="https://cdn.discordapp.com/avatars/1065604516399026176/43d51cebe305c472263d01a60a37b9a6.webp?size=1536" width="100" height="100" alt="literally.shadow"></a><br>
      <sub><b>literally.shadow</b></sub>
    </td>
    <td align="center" width="140">
      <a href="https://discord.com/users/722068753617125466"><img src="https://cdn.discordapp.com/avatars/722068753617125466/8560f8b26a5f59636a9e3d465a865fa1.webp?size=1280" width="100" height="100" alt="rockykln"></a><br>
      <sub><b>rockykln</b></sub>
    </td>
    <td align="center" width="140">
      <a href="https://discord.com/users/1003968507517607976"><img src="https://cdn.discordapp.com/avatars/1003968507517607976/fd40a69b246901bd7b68dc37a8612745.webp?size=1280" width="100" height="100" alt="wept"></a><br>
      <sub><b>wept</b></sub>
    </td>
  </tr>
</table>
</div>

<div align="center">

<sub>Made by <a href="https://github.com/ItzMeShadow999">ItzMeShadow999</a></sub>

</div>

<sub><sub><sub><sub><sub><b>Credits</b></sub></sub></sub></sub></sub>
<br>
<sub><sub><sub><sub><sub>BadgeMaxxer is built on the discord-badge-spoofer by revere-group</sub></sub></sub></sub></sub>
