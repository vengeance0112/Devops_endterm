# DevOps End-Term Project

This project deploys a small Python web application on a Windows laptop using Ubuntu 24.04 on WSL 2. It demonstrates service management, a reverse proxy, SSH and firewall configuration, monitoring and repeatable installation.

## Architecture

```text
Windows curl / browser → WSL localhost forwarding → nginx :80
                                                        ↓
                                       Gunicorn 127.0.0.1:8000
                                       systemd unit: devops-app
                                       Linux user: devopsapp

Windows SSH → WSL localhost forwarding → OpenSSH :22 (devopslab)
systemd timer → monitor checks /health through nginx and samples Linux metrics
```

## Setup on a fresh Ubuntu WSL 2 distribution

Use a dedicated Ubuntu 24.04 distribution with systemd. This lab replaces the nginx default site, limits SSH to the lab account, and sets a default-deny incoming firewall policy. Run it on a clean distribution reserved for the assignment. Run one instance of the lab at a time to avoid competing hosts for the same ports. In Windows PowerShell, check the distro version with `wsl -l -v`. Inside Ubuntu, `ps -p 1 -o comm=` should print `systemd`. If needed, set `systemd=true` under `[boot]` in `/etc/wsl.conf` and restart the distribution.

1. Generate an SSH key on Windows with `ssh-keygen -t ed25519`. Choose a new filename if you already have a key. Keep the private key on Windows.
2. Clone this repository with your authorized GitHub account. From Ubuntu, change into the clone. If the clone is on the Windows desktop, access it using the corresponding path under `/mnt/c`.
3. Run `sudo bash setup.sh /path/to/windows-key.pub`. Use a Linux path and quote it if it contains spaces. The script installs packages, deploys the app and monitoring, configures key-only SSH, and allows inbound TCP ports 22, 80 and 443. It preserves existing app and monitor environment files on reruns.
4. From Windows, run `curl.exe -i http://127.0.0.1/health`. Expect HTTP 200 and a JSON status of ok. Try `ssh -i <private-key-path> devopslab@127.0.0.1`. Verify the host key against Ubuntu's `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` before accepting it.

## Verification

After a clean setup or restart, confirm Windows can reach /health and check the timestamped monitoring log after a scheduled run.

| Check | Command inside Ubuntu |
|---|---|
| Services | `systemctl is-active devops-app nginx ssh devops-monitor.timer` |
| nginx config | `sudo nginx -t` |
| TCP listeners | `sudo ss -lntp` |
| Firewall | `sudo ufw status verbose` |
| DNS example | `dig +short example.com` |
| Monitoring | `sudo systemctl start devops-monitor.service` then `sudo tail -n 8 /var/log/devops-endterm/monitor.log` |

The app listens only on Ubuntu's loopback interface. The firewall permits HTTPS on port 443 under the rubric, while the local demo serves HTTP on port 80. WSL's Windows-localhost path and the Linux ingress firewall are different parts of the network path. Windows curl verifies the former and UFW status shows the Linux rules.

## Files and configuration

- `app/web.py` provides the home page and JSON health endpoint.
- `config/` contains deployment, SSH and monitoring configurations.
- `setup.sh` installs the project. `scripts/secure.sh` installs the lab public key and configures OpenSSH and UFW.
- `scripts/monitor.sh` checks disk, available memory, sampled CPU utilization and the nginx health response. It logs OK or WARN with timestamps and exits 0 for healthy, 1 for warnings, or 2 for a check error.
- `/etc/devops-endterm/app.env` and `/etc/devops-endterm/monitor.env` hold deployment settings.
- `docs/` includes the [requirements checklist](docs/requirements.md) and [troubleshooting write-up](docs/troubleshooting.md).

## Submission evidence

See the [verification evidence index](docs/evidence/index.md) for nine black WSL terminal captures and the assignment flowchart. The [verification record](docs/verification.md) summarizes the observed pass and warning results.
