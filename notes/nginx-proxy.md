# Nginx Reverse Proxy

- Pass `X-Real-IP`, `X-Forwarded-For`, and `X-Forwarded-Proto` headers upstream.
- Set `proxy_read_timeout` explicitly for long-polling or streaming endpoints.
