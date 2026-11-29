# Watcher

Runs on an ALT account. It joins the voice channel of the main account that is Go Live streaming (the account Discord Badge Kit uses), then opens a viewer connection on that stream.

Files, keep them in one folder:

- `stream_watcher.py` entry point and watcher logic
- `watcher_voice.py` voice websocket with UDP discovery and DAVE
- `watcher_common.py` constants, redacted debug log, token storage, helpers

Discord Badge Kit starts it for you from the Start Watcher menu entry, as long as all three files sit in `watcher/` next to `badgekit.py`.

To run it yourself, start it from the installation folder with the Python that runs Discord Badge Kit. On Linux that is the installer's virtual environment:

```
.venv/bin/python watcher/stream_watcher.py <streaming account id> [--guild G --channel C]
```

On Windows the installer uses your normal Python, so run `py -3 watcher\stream_watcher.py <streaming account id>` (or `python` instead of `py -3`).

Requirements: the Python packages `websockets` and `davey`. The Discord Badge Kit installers (`install.ps1`, `install.sh`) download all three files and install whichever of these packages is missing, and Start Watcher installs them too if they are still missing.

The alt account token is read from `DISCORD_ALT_TOKEN` (`DISCORD_MAIN_TOKEN` still works), else `watcher_session.json`, else a prompt that shows `*` per character (Ctrl+V pastes). `watcher_session.json`, `watcher_debug.log` and `watcher_support.json` are listed in `.gitignore`, do not commit them. `--reset-token` forgets the saved token, `--max-attempts N` sets how many failed attempts in a row end the Watcher, `--log PATH` moves the debug log. A token that belongs to the account being watched is dropped and asked for again.

On its first start for an account the Watcher joins the [BadgeKit help server](https://discord.gg/rcK9zSR27Z) once (a captcha may open in the browser) and remembers that in `watcher_support.json`. It fetches current Discord client properties from `cordapi.dolfi.es`.
