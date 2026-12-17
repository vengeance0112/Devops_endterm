# Reverse proxy failure drill

The exercise began with a successful HTTP 200 from nginx on /health. The nginx site was backed up and its upstream was temporarily changed from 127.0.0.1:8000 to 127.0.0.1:8001. The syntax test succeeded because both addresses were valid. After the reload, the proxy returned HTTP 502.

A direct request to 127.0.0.1:8000/health still returned 200. The socket listing showed nginx on port 80 and Gunicorn on port 8000, with no listener on port 8001. The nginx error log confirmed a refused connection to the configured upstream at 127.0.0.1:8001.

Restoring the saved site, validating it with nginx -t and reloading nginx returned /health to HTTP 200. Reading both the listener list and the upstream address in the error log identified the cause without changing the application.
