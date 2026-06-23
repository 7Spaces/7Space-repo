# Linux Troubleshooting

- `ss -tulpn` — inspect listening sockets and owning processes
- `lsof -i :8080` — check what is bound to a port
- `df -h` / `du -sh *` — disk usage breakdown
- `journalctl -u <service> -n 100` — recent systemd logs
