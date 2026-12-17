# Verification record

The installation was tested in Ubuntu 24.04 on WSL 2. The primary distribution was used for the manual deployment and failure drill. A second clean distribution was used to test setup.sh and restart behavior.

| Check | Observed result |
|---|---|
| Windows curl to nginx /health | HTTP 200 with JSON status ok |
| Linux listeners | nginx on TCP 80 and Gunicorn on 127.0.0.1:8000 |
| App and config permissions | App file 0644 root:root and environment file 0640 root:devopsapp |
| OpenSSH | Windows key login succeeded as devopslab; password-only attempt was denied |
| UFW | Active, default-deny incoming, allow rules for TCP 22, 80 and 443 |
| Proxy failure drill | nginx returned 200 → 502 → 200; direct upstream check stayed 200 |
| Monitoring | Normal checks logged OK; a forced threshold and HTTP 404 logged WARN with exit 1 |
| Setup rerun | Existing firewall rules were reused and the HTTP check still passed |
| Fresh setup | nginx and devopsapp were absent before installation; setup completed and /health returned 200 after restart |

The separate submission report includes selected command output and screenshots. The original command transcripts are in the desktop evidence folder.
