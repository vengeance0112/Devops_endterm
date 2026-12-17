#!/usr/bin/env bash
set -euo pipefail
trap 'printf "Setup failed at line %s. Review the command output above.\n" "$LINENO" >&2' ERR

if (( EUID != 0 )) || [[ $# != 1 || ! -r $1 ]]; then
    echo "Usage: sudo bash setup.sh /path/to/ssh-key.pub" >&2
    exit 2
fi
if [[ $(ps -p 1 -o comm=) != systemd ]]; then
    echo "Enable systemd in WSL before running setup." >&2
    exit 2
fi

key=$(realpath -- "$1")
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd "$repo"
ssh-keygen -l -f "$key" >/dev/null

apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y nginx gunicorn curl openssh-server ufw dnsutils git

getent passwd devopsapp >/dev/null || useradd --system --user-group --no-create-home --shell /usr/sbin/nologin devopsapp
install -d -m 0755 /opt/devops-endterm/app
install -d -m 0750 -o root -g devopsapp /etc/devops-endterm
install -m 0644 app/web.py /opt/devops-endterm/app/web.py
if [[ ! -f /etc/devops-endterm/app.env ]]; then
    install -m 0640 -o root -g devopsapp config/app.env.example /etc/devops-endterm/app.env
fi
if [[ ! -f /etc/devops-endterm/monitor.env ]]; then
    install -m 0640 config/monitor.env.example /etc/devops-endterm/monitor.env
fi
install -m 0644 config/devops-app.service config/devops-monitor.service config/devops-monitor.timer /etc/systemd/system/
install -m 0755 scripts/monitor.sh /usr/local/bin/devops-monitor

install -m 0644 config/devops-endterm.nginx.conf /etc/nginx/sites-available/devops-endterm
if [[ -L /etc/nginx/sites-enabled/default ]]; then
    unlink /etc/nginx/sites-enabled/default
fi
ln -sfn /etc/nginx/sites-available/devops-endterm /etc/nginx/sites-enabled/devops-endterm
nginx -t

systemctl daemon-reload
systemctl enable devops-app nginx
systemctl restart devops-app nginx
bash scripts/secure.sh "$key"
systemctl enable --now devops-monitor.timer
curl --fail --silent --show-error --retry 7 --retry-delay 1 --retry-all-errors --max-time 5 http://127.0.0.1/health
systemctl is-active devops-app nginx ssh devops-monitor.timer
echo "Setup complete."
