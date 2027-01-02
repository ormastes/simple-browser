# Public HTTPS downloads

Use a trusted absolute path to the [SimpleOS download CLI](https://github.com/ormastes/simple-os/pull/756).
Set SIMPLE_PROJECT_ROOT to the absolute Simple release/1.0.0 checkout with
runtime sources and install a self-hosted Simple compiler. Build the standalone
Browser queue adapter with `sh tools/downloads/build.sh`. Both programs use
the same private local downloads directory as their working directory.

```sh
browser="$PWD/browser-downloads"
provider="$HOME/consumer-tools/bin/download"
cd "$HOME/Downloads"
job=$("$browser" "$provider" submit "$PUBLIC_HTTPS_URL" archive.bin "$TRUSTED_SHA256")
"$browser" "$provider" status "$job"
"$provider" run "$job"
"$browser" "$provider" status "$job"
```

Use `"$browser" "$provider" --gui` with Zenity 4 to submit or check a job.
Save its ID. Submitting twice creates two requests. Use the original ID and
the provider's retry command for interrupted jobs. Only the provider runs
transfers and owns the queue. This adapter has no background worker.

The Browser source entry accepts the same arguments after `downloads`.
BrowserDownloadManager.enqueue_public and refresh_public keep the provider
ID and reflect verification as in-progress. Byte counters are unavailable.
The built-in text download actions remain local and reject shared IDs.
Web pages cannot select the executable. Supply only public URLs with no
credentials or private path data. Query strings and fragments are rejected.
No cookies or authorization headers are transferred. Neither Tor nor private
browsing profiles are connected to this adapter.

Use a SimpleOS provider with queue controls (5adf7bee or later) for the
pause, resume and cancellation integration test. Browser reports these
states for the same ID. Issue the controls through download.

Run `python3 tools/downloads/test_queue.py ./browser-downloads /absolute/download`
with OpenSSL installed to exercise an isolated loopback HTTPS download.
