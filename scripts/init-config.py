"""Initialize local build inputs without replacing existing configuration."""

import base64
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def create_if_missing(path, contents):
    if path.exists():
        return
    with NamedTemporaryFile(dir=path.parent) as tmp:
        tmp.write(contents)
        tmp.flush()
        try:
            os.link(tmp.name, path)
        except FileExistsError:
            return
    print(f"Created {path}")


create_if_missing(Path("rooms.yaml"), Path("rooms.example.yaml").read_bytes())
key = base64.b64encode(os.urandom(32))
create_if_missing(Path("secrets.yaml"), b'api_key: "' + key + b'"\n')
