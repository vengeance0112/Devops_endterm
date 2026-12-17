#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C

log_file=${LOG_FILE:-/var/log/devops-endterm/monitor.log}
health_url=${HEALTH_URL:-http://127.0.0.1/health}
disk_limit=${DISK_THRESHOLD:-80}
memory_limit=${MEMORY_THRESHOLD:-80}
cpu_limit=${CPU_THRESHOLD:-85}

for limit in "$disk_limit" "$memory_limit" "$cpu_limit"; do
    if [[ ! $limit =~ ^(0|[1-9][0-9]?|100)$ ]]; then
        echo "Thresholds must be integers from 0 to 100." >&2
        exit 2
    fi
done

exec 3>>"$log_file"
log() {
    printf '%s %s\n' "$(date -Is)" "$*" >&3
}
trap 'log "ERROR unable to complete monitoring checks at line $LINENO"; exit 2' ERR
result=0

check() {
    local label=$1 usage=$2 limit=$3
    if (( usage >= limit )); then
        log "WARN $label usage=$usage% threshold=$limit%"
        result=1
    else
        log "OK $label usage=$usage% threshold=$limit%"
    fi
}

cpu_sample() {
    awk '/^cpu / {print $2+$3+$4+$5+$6+$7+$8+$9, $5+$6; exit}' /proc/stat
}

disk=$(df -P /opt/devops-endterm | awk 'NR == 2 {sub(/%/, "", $5); print $5}')
memory=$(awk '/^MemTotal:/ {total=$2} /^MemAvailable:/ {available=$2}
    END {if (total <= 0 || available <= 0) exit 1; printf "%d", 100*(total-available)/total}' /proc/meminfo)
read -r total_before idle_before < <(cpu_sample)
sleep 1
read -r total_after idle_after < <(cpu_sample)
cpu=$((100 * ((total_after-total_before)-(idle_after-idle_before)) / (total_after-total_before)))

check disk "$disk" "$disk_limit"
check memory "$memory" "$memory_limit"
check cpu "$cpu" "$cpu_limit"

if status=$(curl -sS -o /dev/null --max-time 5 -w '%{http_code}' "$health_url" 2>/dev/null) && [[ $status == 200 ]]; then
    log "OK health HTTP $status"
else
    log "WARN health HTTP ${status:-000} url=$health_url"
    result=1
fi

exit "$result"
