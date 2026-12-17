# DevOps End-Term Project

A Python web app deployed on a Windows laptop using Ubuntu 24.04 on WSL 2. The project covers Linux service management, reverse proxying, SSH and firewall configuration, monitoring, and reproducible setup. The server runs locally. GitHub holds the source, pull requests, and release.

[Setup](#setup) · [Architecture](#architecture) · [Verification](#verification) · [Operations](#operations) · [Evidence](#submission-evidence)

## Architecture

```mermaid
flowchart LR
    subgraph Windows["Windows laptop"]
        Client["Browser or curl.exe"]
        SSHClient["Windows SSH client"]
    end

    subgraph Ubuntu["Ubuntu 24.04 on WSL 2"]
        Nginx["nginx reverse proxy · TCP 80"]
        Gunicorn["Gunicorn · 127.0.0.1:8000"]
        App["Python WSGI app · / and /health"]
        OpenSSH["OpenSSH · TCP 22 · devopslab"]
        Timer["systemd timer · every 5 minutes"]
        Monitor["Monitor · disk, memory, CPU, HTTP"]
        Log["Timestamped monitor log"]

        Nginx -->|"Proxy to Linux loopback"| Gunicorn
        Gunicorn --> App
        Timer --> Monitor
        Monitor -->|"GET /health"| Nginx
        Monitor --> Log
    end

    Client -->|"WSL localhost forwarding · HTTP"| Nginx
    SSHClient -->|"WSL localhost forwarding · key login"| OpenSSH
```

| Component | Runtime configuration | Role |
|---|---|---|
| nginx | TCP `80`, site config under `/etc/nginx/sites-available/` | Receives HTTP requests and passes them to the local Gunicorn listener |
| Gunicorn and Python | `127.0.0.1:8000`, `devops-app.service`, Linux user `devopsapp` | Serves the home page and JSON health endpoint |
| OpenSSH | TCP `22`, key-only login for `devopslab` | Provides a separate lab login |
| UFW | Default-deny incoming, allows TCP `22`, `80`, and `443` | Applies the Linux ingress policy. Port 443 is permitted by policy and has no TLS listener in this HTTP demo |
| Monitor | `devops-monitor.timer`, `devops-monitor.service` | Samples the Linux host and checks the app through nginx |

**Request path.** Windows connects to `127.0.0.1:80` over TCP. WSL forwards that connection to nginx, which makes a second connection to Ubuntu loopback port `8000`. The Python app returns the response through Gunicorn and nginx. A literal IP requires no DNS lookup. The separate `dig` check demonstrates how a hostname can resolve to an IP.

## Setup

> [!IMPORTANT]
> Use a clean Ubuntu WSL 2 distribution dedicated to the lab. The installer replaces the default nginx site if present, restricts SSH to the lab user, and enables UFW. Run one copy of the lab at a time so port 80 and port 22 resolve to the intended distribution.

| Prerequisite | Why it is needed |
|---|---|
| Ubuntu 24.04 on WSL **2**, with systemd | Runs the app, proxy, SSH service, and monitor timer |
| Git on Windows and authorized access to this private repository | Clones the project onto the laptop |
| Windows OpenSSH client | Generates the key pair and verifies login from Windows |
| Internet access during installation | Downloads Ubuntu and the Linux packages |

### 1. Prepare a dedicated Ubuntu distribution

In **Windows PowerShell**, list the installed distributions. If needed, install a dedicated distro named `DevOps-Lab` and open it. The configured project on the original laptop uses `DevOps-Endterm` instead.

```powershell
wsl -l -v
wsl --install -d Ubuntu-24.04 --name DevOps-Lab --web-download --no-launch
wsl -d DevOps-Lab
```

In **Ubuntu**, confirm that systemd is PID 1.

```bash
ps -p 1 -o comm=
```

If the result is different, add `systemd=true` under the existing `[boot]` section in `/etc/wsl.conf`, preserving any other settings. From PowerShell, run `wsl --terminate DevOps-Lab` and reopen the distribution with `wsl -d DevOps-Lab`. Repeat the check and expect `systemd`.

### 2. Generate a key and clone the repository

In **PowerShell**, choose a new key filename. Keep the private key on Windows and give the installer only the file ending in `.pub`.

```powershell
$keyDir = Join-Path $env:USERPROFILE ".ssh"
New-Item -ItemType Directory -Force -Path $keyDir | Out-Null
$key = Join-Path $keyDir "devops_endterm_lab"
ssh-keygen -t ed25519 -f $key

Set-Location ([Environment]::GetFolderPath("Desktop"))
git clone https://github.com/vengeance0112/Devops_endterm.git
```

Use your authorized GitHub account when Git prompts. If the key filename already exists, choose another filename before generating a key. This lab SSH key is for the Ubuntu service and is separate from your GitHub sign-in.

### 3. Install from Ubuntu

Open the clone from **Ubuntu**. Replace `<Windows-user>` with the actual Windows profile directory. If your desktop is redirected, use the actual clone path as mounted under `/mnt/c`. Keep quotes around paths containing spaces.

```bash
cd "/mnt/c/Users/<Windows-user>/Desktop/Devops_endterm"
sudo bash setup.sh "/mnt/c/Users/<Windows-user>/.ssh/devops_endterm_lab.pub"
```

| Installer step | Expected result |
|---|---|
| Install packages and deploy the app | `devopsapp` runs Gunicorn under systemd using `/etc/devops-endterm/app.env` |
| Configure nginx | `nginx -t` passes and the proxy uses port `8000` |
| Configure SSH and UFW | The lab public key is installed for `devopslab` and the inbound port rules are active |
| Enable monitoring and check health | The timer is active, the app returns `{"status": "ok"}`, and the installer prints `Setup complete.` |

The installer preserves existing app and monitor environment files on reruns. The supplied public key becomes the authorized key for the dedicated `devopslab` account.

### 4. Verify from Windows

Leave the Ubuntu terminal open for the demo. Use **PowerShell** for the two HTTP routes.

```powershell
curl.exe -i http://127.0.0.1/
curl.exe -i http://127.0.0.1/health
```

The home page should return HTTP `200`. The health route should return HTTP `200` and `{"status": "ok"}`. Before accepting a new SSH host key, print the server fingerprint in Ubuntu with `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`, then compare it with the Windows client's prompt.

```powershell
$key = Join-Path $env:USERPROFILE ".ssh\devops_endterm_lab"
ssh -o IdentitiesOnly=yes -i $key devopslab@127.0.0.1
ssh -o BatchMode=yes -o PubkeyAuthentication=no -o PreferredAuthentications=password devopslab@127.0.0.1
```

Expect a shell for the first SSH command and `Permission denied (publickey)` for the second. Exit the first SSH session before running the second command.

## Verification

| Check | Command | Expected result |
|---|---|---|
| Service state | `systemctl is-active devops-app nginx ssh devops-monitor.timer` | Four `active` lines |
| nginx config | `sudo nginx -t` | Syntax check succeeds |
| Linux listeners | `sudo ss -lntp` | nginx on TCP 80, SSH on TCP 22, and Gunicorn on `127.0.0.1:8000` |
| Linux firewall | `sudo ufw status verbose` | Active with default-deny incoming and allow rules for 22, 80, 443 |
| DNS | `dig +short example.com` | DNS address records. Values may vary |
| Monitor | `sudo systemctl start devops-monitor.service` | One check runs. Inspect the log for the result |
| Monitor schedule | `systemctl list-timers devops-monitor.timer` | A scheduled monitor run appears |

To test a restart, exit Ubuntu, run `wsl --terminate DevOps-Lab` from PowerShell, and reopen the distro. Check the four units again and repeat the Windows `/health` request. Localhost reachability and the Linux ingress rules are verified separately.

## Operations

| File | Purpose |
|---|---|
| [setup.sh](setup.sh) | Ubuntu installation and health verification |
| [app/web.py](app/web.py) | Home page and health route |
| [config/](config/) | nginx, systemd, OpenSSH, and example environment files |
| [scripts/secure.sh](scripts/secure.sh) | Key-only OpenSSH and UFW setup |
| [scripts/monitor.sh](scripts/monitor.sh) | Disk, memory, CPU, and HTTP health checks |
| `/etc/devops-endterm/app.env` | Installed app name and bind address |
| `/etc/devops-endterm/monitor.env` | Installed warning thresholds, health URL, and log path |
| `/var/log/devops-endterm/monitor.log` | Timestamped monitoring results |

```bash
sudo systemctl start devops-monitor.service
sudo tail -n 8 /var/log/devops-endterm/monitor.log
sudo journalctl -u devops-app -n 20 --no-pager
```

Monitoring defaults to **80% disk**, **80% memory**, and **85% CPU**. The script returns `0` when healthy, `1` when a warning threshold or health check fails, and `2` for a check error. The [troubleshooting write-up](docs/troubleshooting.md) records the controlled nginx upstream mismatch and its HTTP **200 → 502 → 200** recovery.

## Submission evidence

- [Requirements and grading checklist](docs/requirements.md)
- [Verification results](docs/verification.md) and [black WSL terminal captures](docs/evidence/index.md)
- [Assignment workflow from setup to submission](docs/evidence/assignment-flowchart.png)
- [Git workflow and documented merge conflict](docs/git-workflow.md)
- [Monitoring PR #1](https://github.com/vengeance0112/Devops_endterm/pull/1), [reproducible setup PR #2](https://github.com/vengeance0112/Devops_endterm/pull/2), and [v1.0 release](https://github.com/vengeance0112/Devops_endterm/releases/tag/v1.0)

The six-page submission report covers architecture, the request path, security and recovery, monitoring, the clean WSL test, and Git evidence.
