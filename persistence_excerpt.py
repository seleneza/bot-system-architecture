"""Exact infrastructure helper extracted from the reviewed source. No live bot imports."""
import os
import json
import threading

def _atomic_write_json(path: str, data) -> None:
    directory = os.path.dirname(os.path.abspath(path)) or "."
    tmp_path = os.path.join(
        directory,
        f".{os.path.basename(path)}.{os.getpid()}.{threading.get_ident()}.tmp",
    )
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    finally:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
