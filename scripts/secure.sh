#!/usr/bin/env bash
set -euo pipefail
trap 'printf "Security setup failed at line %s\n" "$LINENO" >&2' ERR

if (( EUID != 0 )) || [[ $# != 1 || ! -r $1 ]]; then
    echo "Usage: sudo bash scripts/secure.sh /path/to/ssh-key.pub" >&2
    exit 2
fi
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
ssh-keygen -l -f "$1" >/dev/null
getent passwd devopslab >/dev/null || useradd --create-home --user-group --shell /bin/bash devopslab
install -d -m 0700 -o devopslab -g devopslab /home/devopslab/.ssh
install -m 0600 -o devopslab -g devopslab "$1" /home/devopslab/.ssh/authorized_keys
install -d -m 0755 /run/sshd
install -m 0644 "$root/config/00-devops-hardening.ssh.conf" /etc/ssh/sshd_config.d/00-devops-hardening.conf
sshd -t
systemctl enable --now ssh
systemctl reload ssh

ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable
ufw status verbose
