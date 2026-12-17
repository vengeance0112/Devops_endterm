# Verification evidence index

The evidence package contains 14 lossless browser captures. Captures 01–12 show selected lines from recorded commands, rendered at 2× resolution. Captures 13–14 show the live application and health endpoint. "Original" identifies evidence recorded during implementation. "Follow-up" identifies checks repeated on the running lab or GitHub for the revised report. The full transcripts are in the accompanying evidence ZIP.

| Capture | What it verifies | Source |
|---|---|---|
| [01 · WSL and packages](screenshots/01-wsl-and-packages.png) | WSL version, Ubuntu version, PID 1 and installed packages | Follow-up, 08-host-and-services.txt |
| [02 · Service identity and permissions](screenshots/02-service-identity-and-permissions.png) | Service account, systemd state, file modes and matching backend settings | Follow-up, 08-host-and-services.txt |
| [03 · nginx and health](screenshots/03-nginx-and-health.png) | Windows HTTP 200, JSON response and Linux listeners | Follow-up, 09-network-and-timer.txt |
| [04 · Key-only SSH](screenshots/04-ssh-key-only.png) | Effective SSH settings and key/password test results | Original, 02-security.txt |
| [05 · UFW and DNS](screenshots/05-ufw-and-dns.png) | DNS lookup and active default-deny inbound policy | Follow-up, 09-network-and-timer.txt |
| [06 · Proxy failure](screenshots/06-proxy-failure.png) | Baseline, 502, direct upstream check, refused connection and recovery | Original, 03-troubleshooting.txt |
| [07 · Monitor warnings](screenshots/07-monitor-warnings.png) | Healthy and warning runs with timestamps and exit status | Original, 04-monitoring.txt |
| [08 · Timer](screenshots/08-systemd-timer.png) | Scheduled run and latest log | Follow-up, 09-network-and-timer.txt |
| [09 · Installer rerun](screenshots/09-setup-idempotence.png) | Rule reuse and successful post-setup HTTP check | Original, 06-setup-rerun.txt |
| [10 · Clean setup and reboot](screenshots/10-clean-setup-and-restart.png) | Fresh distro installation and recovery after WSL restart | Original, 07-clean-setup.txt |
| [11 · Git conflict](screenshots/11-git-conflict.png) | README merge conflict and resolution commit | Original, 05-git-conflict.txt |
| [12 · GitHub delivery](screenshots/12-commits-prs-release.png) | Phase commits, both merged pull requests and published release | Follow-up, 10-release-and-history.txt |
| [13 · Live app](screenshots/13-live-application.png) | Home page served through nginx | Live capture, Windows localhost |
| [14 · Live health](screenshots/14-live-health.png) | JSON payload served through nginx | Live capture, Windows localhost |

Additional transcripts in the evidence ZIP include the manual package deployment, ownership setup and actual Windows HTTP response. The rubric checklist in the repository maps the checks to all five grading components.
