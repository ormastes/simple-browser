"""Synthetic detached signatures and a harmless desktop stand-in. No network."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def smoke(root, tool):
    def run(*cmd, expected=0):
        result = subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=30)
        if result.returncode != expected:
            raise RuntimeError(f"{cmd[0]} returned {result.returncode}, expected {expected}: "
                               f"{result.stdout} {result.stderr}")
        return result.stdout

    home = root / "gnupg"
    home.mkdir(mode=0o700)
    gpg = ["gpg", "--homedir", str(home), "--batch", "--pinentry-mode", "loopback",
           "--passphrase", ""]
    run(*gpg, "--quick-generate-key", "Disposable test signer", "ed25519", "sign", "1d")
    pin = next(row.split(":")[9] for row in run(*gpg, "--with-colons", "--list-keys")
               .splitlines() if row.startswith("fpr:"))
    run(*gpg, "--output", "trusted.gpg", "--export", pin)
    marker = root / "dispatched"
    os.environ["TEST_MARKER"] = str(marker)
    desktop = root / "tor-browser" / "start-tor-browser.desktop"
    desktop.parent.mkdir()
    desktop.write_text('#!/bin/sh\nset -eu\ntest "$#" -eq 0\ntest -x ./start-tor-browser.desktop\nprintf ok > "$TEST_MARKER"\n')
    desktop.chmod(0o700)
    archive = "browser test.tar.xz"
    signature = "test.asc"
    run("tar", "-cJf", archive, "tor-browser")
    run(*gpg, "--armor", "--detach-sign", "--output", signature, archive)
    args = ["trusted.gpg", pin, archive, signature]
    root.chmod(0o755)
    run(tool, "launch", *args, expected=3)
    root.chmod(0o700)
    run(tool, "verify", *args)
    assert not marker.exists()
    run(tool, "launch", *args, "https://invalid.invalid", expected=2)
    run(tool, "launch", "missing.gpg", *args[1:], expected=3)
    run(tool, "launch", args[0], "0" * 40, archive, signature, expected=4)
    (root / "empty.asc").touch()
    run(tool, "launch", *args[:-1], "empty.asc", expected=4)
    (root / "tampered").write_bytes((root / archive).read_bytes() + b"extra")
    run(tool, "launch", args[0], pin, "tampered", signature, expected=4)
    assert not marker.exists()
    assert not list(root.glob("tor-install.*"))
    run(tool, "launch", *args)
    assert marker.read_text() == "ok"
    assert len(list(root.glob("tor-install.*/install/tor-browser"))) == 1
    print("Signed fixture launch and rejection tests passed")


if __name__ == "__main__":
    os.umask(0o077)
    with tempfile.TemporaryDirectory() as work:
        smoke(Path(work), Path(sys.argv[1]).resolve(strict=True))
