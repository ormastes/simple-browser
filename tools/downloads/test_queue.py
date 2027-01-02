"""Pass absolute or relative paths to browser-downloads and download."""
import hashlib
import os
from pathlib import Path
import re
import ssl
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

bridge, provider = (str(Path(p).resolve()) for p in sys.argv[1:])
payload = bytes(range(256)) * 1024
digest = hashlib.sha256(payload).hexdigest()


class Peer(BaseHTTPRequestHandler):
    def do_GET(self):
        assert self.path == "/fixture"
        assert "Cookie" not in self.headers and "Authorization" not in self.headers
        self.send_response(200)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("ETag", '"public"')
        self.end_headers()
        self.wfile.write(payload)


with tempfile.TemporaryDirectory() as tmp, HTTPServer(("127.0.0.1", 0), Peer) as peer:
    os.chdir(tmp)
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                    "-days", "1", "-subj", "/CN=localhost", "-addext",
                    "subjectAltName=IP:127.0.0.1", "-keyout", "key", "-out", "cert"],
                   check=True, stderr=subprocess.DEVNULL)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain("cert", "key")
    peer.socket = ctx.wrap_socket(peer.socket, server_side=True)
    threading.Thread(target=peer.serve_forever, daemon=True).start()
    os.environ["SSL_CERT_FILE"] = os.path.abspath("cert")
    os.environ["NO_PROXY"] = "127.0.0.1"
    url = f"https://127.0.0.1:{peer.server_port}/fixture"

    def browser(*args, expected=0):
        result = subprocess.run([bridge, provider, *args], capture_output=True,
                                text=True, timeout=10)
        assert result.returncode == expected, result
        return result.stdout.strip()

    for bad in [url + "?token=secret", "https://user@localhost/a", "http://localhost"]:
        browser("submit", bad, "file", digest, expected=3)
    browser("submit", url, "../file", digest, expected=3)
    browser("status", "../job", expected=3)
    assert not Path(".simple-downloads").exists()
    job = browser("submit", url, "fixture.bin", digest)
    assert re.fullmatch("[0-9a-f]{32}", job), job
    assert browser("status", job) == "queued"
    for action, state in [("pause", "paused"), ("resume", "queued")]:
        subprocess.run([provider, action, job], timeout=5, check=True)
        assert browser("status", job) == state
    other = browser("submit", url, "cancel.bin", digest)
    subprocess.run([provider, "cancel", other], timeout=5, check=True)
    assert browser("status", other) == "cancelled"
    assert not Path("cancel.bin").exists()
    subprocess.run([provider, "run", job], timeout=15, check=True)
    assert browser("status", job) == "published"
    assert Path("fixture.bin").read_bytes() == payload
    peer.shutdown()
