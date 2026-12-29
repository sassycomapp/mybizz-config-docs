---
title: "2026-12-15-housekeeping-backup-disk-space"
doc-id: "mb-ddd63f32"
updated: "2026-12-15"
type: record
aliases: ["mb-ddd63f32"]
---
# Session 2026-12-15 — Housekeeping: temporary folders, Google Drive sync, backup, disk space

Workspace: `Projects-Global` (cross-project).

## What was done, with evidence

- **Proof tests (task 1):** closed without a copy. The governance proof test's home stays `claude-code-reference.md`, section "Governance proof test".
- **Temporary folders (task 2):** `C:\tmp` and `C:\temp` emptied. In `C:\mybizz\scripts`: `scope.md` (a duplicate of `claude-files/scope.md`), `wsl-commands/sync-gdrive.txt` and the cache files deleted. `pdlf-library/wip/final-readiness-audit-2026-12-13.md` deleted, with its row in `projects-config.md`. The empty `todo.md` removed from `mb-3-cs-project-library/wip` and the project template, and both wip `README.md` files corrected.
- **Docmap (task 3):** `build-docmap.py` kept: its dry run rebuilds all four trees correctly. Sections 5 to 8 of `docmap.md` corrected by hand. A final dry run says "The docmap already matches the folders."
- **Google Drive sync removed:** `mybizz-git-google-drive-sync-explainer.md` and `~/gdrive_sync` deleted. Google AI Studio's access to Drive removed by David. The mirror folders deleted from `G:\My Drive`, leaving only `mybizz-backups`.
- **Backup redesigned:** one weekly job in `MorningTasks` saves to `G:\My Drive\mybizz-backups`: `database` (five dumps), `files` (`C:\data-mybizz-mgt`, `C:\mybizz`, `C:\dev`, `C:\pdlf`) and `wsl\video_explainer`. Removed: the daily copy, the GBrain export, the WSL dump copy and the monthly Ubuntu export (20 GB, larger than Drive's free 15 GB). The test run on 2026-12-15 logged OK for every step, and Drive showed all three folders. Old backup folders on C: deleted; `C:\backup-gbrain` and `C:\backup-wsl` remain.
- **access-info:** David renamed `credentials` to `access-info`. `.gitignore` now ignores `/access-info/` (verified with `git check-ignore`). The file holds no secrets, is in the Drive backup, and Claude may read it.
- **Disk space:** a new suite in `operating-procedures/disk-space/`. `MorningTasks` warns below 50 GB free with HAND TO CLAUDE, and empties the `pip`/`npm` caches weekly. Storage Sense runs daily. `optimise-windows-plan.md` deleted. The script parses with 0 errors; C: had 65 GB free.
- **Settings:** `~/.claude/settings.json` now allows `cmd.exe` and `powershell.exe` (outside the sandbox, approved per command), and lets Claude write to `~/.config/opencode/skills`, `C:\tmp` and `C:\temp`. The credentials blocks were removed.

## Decisions David set

- Claude runs every command itself, with David's approval. Only `commit-all.sh` and putting `CLAUDE.md` files in place stay with David (CLAUDE.md rule 6a).
- Google Drive is used only for the `MorningTasks` backup.
- The disk space warning limit is 50 GB.

## Documents written or changed

`morning-tasks.ps1`, `weekly-backup.sh`, `register-morning-tasks.ps1`; `daily-backup.ps1` deleted. `morning-tasks-explainer.md`, `daily-ops.md`, `mybizz-os-explainer.md`, `postgresql-config.md`, `postgresql-reference.md`, `gbrain-config.md`, `mybizz-scope-list.md`, `docmap.md`, `projects-config.md`, `projects-reference.md`, `developers-duties.md`, `social-media-config.md`, `master-task-list.md` (item 11 under David's own actions), and the `mb-memory-system-diagnostic` skill, reference and config. Both `CLAUDE.md` copies were placed by David.

## Quirks

- WSL's `/mnt/g` must be mounted by hand (`sudo mount -t drvfs G: /mnt/g`) before Claude can read Google Drive.
- In this session, Windows programs failed inside the sandbox (a socket error). The settings change takes effect from the next session.

## Open

- David: switch on Storage Sense, set to run every day.
- David: run the proof test again in each project workspace (`master-task-list.md`, David's own actions, item 11).
