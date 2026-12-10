"""Вспомогательные функции для документации."""


def build_url(host: str, path: str = "/") -> str:
    """Собирает адрес ресурса из имени хоста и пути."""
    host = host.strip("/")
    if not path.startswith("/"):
        path = "/" + path
    return f"https://{host}{path}"


def read_config(path: str) -> dict:
    """Читает простой конфигурационный файл вида key=value."""
    result = {}
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, _, value = line.partition("=")
            result[key] = value
    return result


if __name__ == "__main__":
    unused_variable = 42
    print(build_url("example.com", "/docs"))
