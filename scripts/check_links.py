import json
import os


def check_links(paths):
    broken = []
    for p in paths:
        if not os.path.exists(p):
            broken.append(p)
    return broken
