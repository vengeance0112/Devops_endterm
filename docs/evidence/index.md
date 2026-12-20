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

## Checkpoints

| Checkpoint | What to show | Terminal captures |
|---|---|---|
| 1 · Prepare and deploy | WSL, installed packages, service user, file modes, nginx, HTTP 200 | [01](terminal/01-environment.png), [02](terminal/02-deployment.png) |
| 2 · Verify and secure | UFW, DNS, key login and password rejection | [03](terminal/03-network-security.png), [04](terminal/04-ssh-authentication.png) |
| 3 · Break, isolate and recover | Proxy failure, direct upstream test, recovery and monitor warning | [05](terminal/05-proxy-recovery.png), [10](terminal/10-monitor-recovery.png) |
| 4 · Monitor and reproduce | Threshold warnings, timer, clean WSL test and installer rerun | [06](terminal/06-monitoring.png), [07](terminal/07-clean-install.png) |
| 5 · Review and release | Commit history, pull requests, tag and README conflict | [08](terminal/08-git-delivery.png), [09](terminal/09-git-conflict.png) |

[Deployment architecture](deployment-architecture.png) shows the running components. The archival terminal sessions and original transcripts accompany the report in the evidence ZIP. Capture 10 is a live repeat of the proxy drill with the monitor running during the fault and after recovery.

[Live landing page](live-application.png)
