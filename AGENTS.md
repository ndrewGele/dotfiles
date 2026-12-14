# Agent notes

- Dotfiles are managed with dotdrop; `config.yaml` is the source of truth.
- Always pass `-p <profile>` (`linux` or `macbook`). Do not rely on hostname fallback.
- Prefer dotfile keys over paths for `install`, e.g. `dotdrop install -p linux f_settings_json`.
  `dotdrop update` can use destination paths.
- Shared files are listed in both profiles; `pi/agent/settings.json` is shared.
- `dotfiles/pi/agent/settings.json` is a template:
  - preserve `{{@@ pi_theme @@}}`
  - do not track `lastChangelogVersion` / `extensionChangelogVersions`
  - edit the tracked file, then `dotdrop install -p <profile> f_settings_json`
- pi-guard's "Permanently allow" writes only to live `~/.pi/agent/settings.json`.
  Before installing `f_settings_json`, copy live `guard` changes into
  `dotfiles/pi/agent/settings.json` (preserving `{{@@ pi_theme @@}}`), commit,
  then install on each profile.
- To verify the other profile without touching live files:
  `dotdrop install -p macbook -t f_settings_json`
- Never import or track `~/.env.local`.
- Do not commit `~/.pi/agent/themes/noctalia.json`.
- After edits, check `dotdrop compare -p <profile> -L`, check `git status`, and
  stage only intended files.
