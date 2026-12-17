# DevOps End-Term Project

A small web application deployed locally in Ubuntu 24.04 on WSL 2. The project demonstrates service management, a reverse proxy, network checks, monitoring and repeatable installation.

## Architecture

Windows browser or curl → WSL localhost forwarding → nginx on port 80 → app on 127.0.0.1:8000.

## Verification

Verify each clean installation from Windows after running setup.sh and restarting the WSL distribution.
