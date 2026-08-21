from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse


def add_query_params(url: str, params: dict[str, str | int | float]) -> str:
    parsed = urlparse(url)
    existing = dict(parse_qsl(parsed.query, keep_blank_values=True))
    for k, v in params.items():
        existing[k] = str(v)
    new_query = urlencode(existing)
    return urlunparse(parsed._replace(query=new_query))


def strip_fragment(url: str) -> str:
    return urlunparse(urlparse(url)._replace(fragment=""))
def is_http_url(url: str) -> bool:
    parsed = urlparse(url.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
