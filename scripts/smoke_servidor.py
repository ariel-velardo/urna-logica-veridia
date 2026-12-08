"""Smoke HTTP de produção; inicia e encerra somente seu próprio subprocesso."""
from __future__ import annotations

import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen


def main() -> None:
    raiz = Path(__file__).resolve().parent.parent
    with socket.socket() as livre:
        livre.bind(("127.0.0.1", 0))
        porta = livre.getsockname()[1]
    ambiente = dict(os.environ, VERIDIA_ENV="production", PORT=str(porta),
                    VERIDIA_STORAGE_SECRET=secrets.token_urlsafe(48),
                    PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
    processo = subprocess.Popen(
        [sys.executable, "-m", "veridia.interface.app", "--sem-navegador"],
        cwd=raiz, env=ambiente, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8",
    )
    try:
        limite = time.monotonic() + 30
        while True:
            if processo.poll() is not None:
                raise RuntimeError("Servidor encerrou antes do health check.")
            try:
                with urlopen(f"http://127.0.0.1:{porta}/health", timeout=2) as resposta:
                    assert resposta.status == 200 and json.load(resposta) == {"status": "ok"}
                break
            except (OSError, URLError):
                if time.monotonic() >= limite:
                    raise
                time.sleep(0.2)
        with urlopen(f"http://127.0.0.1:{porta}/", timeout=5) as resposta:
            assert resposta.status == 200 and "nicegui" in resposta.read().decode("utf-8").lower()
        print(json.dumps({"health": 200, "raiz": 200, "ambiente": "production"}))
    finally:
        processo.terminate()
        try:
            saida, _ = processo.communicate(timeout=8)
        except subprocess.TimeoutExpired:
            processo.kill()
            saida, _ = processo.communicate(timeout=5)
        if "Traceback" in saida:
            print(saida, file=sys.stderr)


if __name__ == "__main__":
    main()
