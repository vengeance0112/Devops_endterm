# Verification evidence

These black PNGs capture actual Ubuntu WSL pseudo-terminal sessions in a terminal emulator at 2× resolution. Captures marked **recorded** show saved output read in the terminal. The submission ZIP contains both the session output and the original transcripts.

| Capture | Verification | Source |
|---|---|---|
| [01 · Environment](terminal/01-environment.png) | Ubuntu, WSL kernel, systemd and installed packages | Live |
| [02 · Deployment](terminal/02-deployment.png) | Service identity, file modes, nginx configuration, listeners and HTTP 200 | Live |
| [03 · Network security](terminal/03-network-security.png) | Effective SSH settings, UFW and DNS | Live |
| [04 · SSH authentication](terminal/04-ssh-authentication.png) | Successful key login and rejected password-only attempt | Recorded |
| [05 · Proxy recovery](terminal/05-proxy-recovery.png) | 502, working direct upstream and recovery to 200 | Live repeat |
| [06 · Monitoring](terminal/06-monitoring.png) | Timer, healthy metrics and controlled warnings | Live |
| [07 · Clean installation](terminal/07-clean-install.png) | Clean setup, restart and installer rerun | Recorded |
| [08 · Git delivery](terminal/08-git-delivery.png) | Commits, release tag and merged PRs | Live Git plus recorded GitHub results |
| [09 · Git conflict](terminal/09-git-conflict.png) | Conflict in README.md and the resolution commit | Recorded |

[Assignment flowchart](assignment-flowchart.png) covers the path from preparing Ubuntu to releasing and submitting the project.
