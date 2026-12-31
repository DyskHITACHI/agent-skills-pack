---
name: colab-operator
description: Manage Google Colab cloud GPUs/TPUs (including 96GB G4 RTX PRO 6000 Blackwell) across multiple Google accounts via google-colab-cli and colab-acc running on Linux server (192.0.2.15).
---

# Google Colab CLI (`colab-acc` on Linux server)

Use this skill whenever the user wants to run heavy AI/ML, video generation, rendering, fine-tuning, or GPU jobs on Google Colab GPUs (`T4`, `L4`, `G4` 96GB, `A100`, `H100`) or TPUs (`V5E1`, `V6E1`).

## Where it runs
- **Linux host**: native `<LOCAL_BIN>/colab` (`google-colab-cli 0.8.1`) + multi-account wrapper `<LOCAL_BIN>/colab-acc`.
- **Windows PC (PowerShell/CMD)**: shims `colab` (default account) and `colab-acc` (any account) located in `<HOME_DIR>\.t3\bin\`, which automatically execute on `Linux server` via SSH (no WSL needed).
- **Profiles**: stored isolated in `~/.colab-accounts/<profile>/` (`pro1`, `pro2`, `pro3`, `free1`, `free2`, ...). Headless keyring uses `keyrings.alt.file.PlaintextKeyring` with `0700`/`0600` permissions. Never read, print, or copy token files.

## Multi-account commands & automatic failover
- `colab run ...` / `colab new ...` — **auto-failover enabled by default**: on quota/limit, GPU unavailable, auth error, or any runtime error, automatically sets a cooldown on the failed account (`quota/limit`: 60m, `auth`: 6h, `error`: 5m), switches to the next logged-in account (preferring `pro*` before `free*`), and updates `default` to the winning account. Add `--no-failover` (or `COLAB_NO_FAILOVER=1`) to pin to one account.
- **Session routing**: sessions created with `colab new -s <name>` or `colab run --keep -s <name>` are tracked in `sessions.json`, so `colab exec/upload/download/status/log/stop -s <name>` automatically route to the owning account.
- `colab-acc list` — show all profiles, `logged-in` / `not-logged-in` status, and active cooldowns
- `colab-acc status-all` — check compute-unit balance (`colab usage`) on all logged-in profiles
- `colab-acc sessions-all` / `colab-acc stop-all` — list or stop sessions across all logged-in profiles
- `colab-acc cooldowns` / `colab-acc reset-cooldown [profile]` — inspect or clear cooldowns
- `colab-acc auto <command...>` — force auto-failover for any Colab command
- `colab-acc use <profile>` — set default profile (used by plain `colab ...`) and clear its cooldown
- `colab-acc login <profile>` — interactive copy-paste Google OAuth login (run by the **human** in a terminal, never by an agent)
- `colab-acc logout <profile>` — clear token for one profile
- `colab-acc <profile> <command...>` — run any Colab CLI command pinned to `<profile>` (no failover)

## Core GPU/TPU commands
- `colab usage` — show CU balance & burn rate (always check before allocating `G4`/`H100`/`A100`)
- `colab sessions` — list active sessions (auto-prunes stale entries)
- `colab new -s <name> --gpu G4` — allocate 96GB G4 (~10.05 CU/h; ~20h on 200 CU Pro plan!)
- `colab new -s <name> --gpu T4|L4|A100|H100` — other GPUs (`--tpu V5E1|V6E1`, `--high-mem`)
- `colab run --gpu G4 script.py [args...]` — preferred for one-shot jobs (`new` + `exec` + `stop`, self-cleans even on error!)
- `colab exec -s <name> -f script.py` — run Python script or `.ipynb` notebook on an existing session
- `colab ssh -s <name> -- <cmd>` — run shell command on the Colab VM
- `colab upload -s <name> <local> <remote>` / `colab download -s <name> <remote> <local>` — transfer files
- `colab status -s <name>` / `colab log -s <name> -n 20` — inspect health/logs
- `colab stop -s <name>` (or `colab stop --all`) — terminate runtime immediately!

## Safety rules (CRITICAL)
1. **Never leave a GPU session running idle** — `G4` consumes ~10.05 compute units/hour continuously whether busy or idle. Always prefer `colab run` or run `colab stop -s <name>` when finished.
2. **Never run `colab-acc login`, `colab auth`, `colab drivemount`, `colab repl`, or bare `colab ssh` interactively from an agent** — they need a human at the terminal.
3. **Never copy or extract OAuth tokens** from Antigravity/T3 Code or other apps into Colab profiles; each Google account signs in once with `colab-acc login <profile>`.
4. Note for Windows local files: `colab` executes on `Linux server`, so transfer local Windows files to `Linux server` via `scp` first (or keep job scripts in `<HOME_DIR>/...` on `Linux server`).

