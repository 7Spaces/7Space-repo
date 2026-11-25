# TLS & Certificates

- Inspect remote cert expiry: `openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | openssl x509 -noout -dates`
- Automate renewal via ACME (`certbot` or Caddy).
