# Systemd Service Notes

- Use `Restart=on-failure` and `RestartSec=5s` for resilient background services.
- Reload unit changes with `sudo systemctl daemon-reload`.
