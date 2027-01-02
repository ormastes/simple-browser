# Verify and launch an external Tor Browser on Linux

This standalone Simple entry accepts a local Linux release archive, detached
signature and independently enrolled signing key. It does not change Simple
Browser routing or send a URL, profile or cookies to the external application.
It makes no anonymity, connectivity, current-version or anti-rollback claim.

## Build

Use a self-hosted Simple compiler and set SIMPLE_PROJECT_ROOT to an absolute
Simple release/1.0.0 checkout containing src/runtime. From the simple-browser
source package, build and run the offline fixture as an ordinary user.

```sh
sh tools/tor/build.sh
python3 tools/tor/smoke.py ./browser-tor
```

The Linux x86-64 fixture used rc.85 with SDK source
69a8847290c0c4dccd97c0367067a2ec9939378a, gpgv 2.4.8, coreutils, tar and xz.
The smoke additionally requires GnuPG and Python 3. It creates a disposable
signer and harmless executable desktop stand-in, checks its working directory
and rejects a tampered archive, mismatched fingerprint, missing keyring,
empty signature, shared workspace and URL arguments. No real Tor Browser
session, upstream release or network route was qualified.

## Use

Follow the [Tor Project verification instructions](https://support.torproject.org/tor-browser/getting-started/verifying-tor-browser/)
to authenticate the Tor Browser signing key independently. Review current
revocation and expiry information before use. Export the authenticated key
to a dedicated binary OpenPGP keyring using `gpg --export`. Use its primary
40-character uppercase fingerprint with no spaces. Never take the trust
anchor from the downloaded archive.

Set KEYRING, ARCHIVE and SIGNATURE to absolute paths. Set PIN to the
independently checked primary fingerprint. Use an executable local filesystem
and a trusted unprivileged desktop environment. Ensure sufficient space for
both the compressed copy and extracted browser.

```sh
tool="$PWD/browser-tor"
mkdir -m 700 "$HOME/tor-installations"
cd "$HOME/tor-installations"
"$tool" verify "$KEYRING" "$PIN" "$ARCHIVE" "$SIGNATURE"
"$tool" launch "$KEYRING" "$PIN" "$ARCHIVE" "$SIGNATURE"
```

Each launch independently checks the copied files with gpgv and requires
one matching VALIDSIG primary fingerprint. Only that private archive is
extracted. A fresh installation remains under tor-install.*/install.
The entry starts tor-browser/start-tor-browser.desktop with no arguments.
The tool waits for the desktop entry to return. A successful exit does
not establish a Tor connection. Retained installations may contain profile
data. Review failed or interrupted staging directories before cleanup.

Exit codes are 0 for success, 2 for usage, 3 for workspace or staging
failure, 4 for signature or signer rejection, 5 for extraction or invalid
layout and 6 for desktop failure.
