"""Проверка ссылок в документации."""

import os


def check_links(paths: list[str]) -> list[str]:
    """Возвращает список путей, которых нет на диске."""
    broken = []
    for path in paths:
        if not os.path.exists(path):
            broken.append(path)
    return broken


if __name__ == "__main__":
    print(check_links(["docs/index.md"]))
