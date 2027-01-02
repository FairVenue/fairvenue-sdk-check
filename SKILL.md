---
name: fairvenue-sdk-check
description: "Check Python, the FairVenue TS2 SDK and its four pinned dependencies offline. Use for crypto_unavailable or a version check before running a TS2 bot."
---

# FairVenue SDK Check

Compare an environment with the [FairVenue Agent Kit requirements for `fairvenue-schema6-agent` 0.4.15](https://github.com/FairVenue/fairvenue-agent-kit/blob/6373a93960ae5e2461dd229d81678ebfd608bc16/experimental/native-testnet/pyproject.toml). Check Python 3.11+ and the exact installed versions of the SDK and its four core dependencies. The optional `bot` extra adds `pydantic` and `websockets`. Both fall outside this check.

## Run the check

Run the [standard-library script](scripts/example.py) from this folder. It works with Python 3.10+.

- **Worked example** — Run `python3 scripts/example.py`. Synthetic Python 3.12.0 meets the minimum. The SDK and three dependencies match and `cffi` reports 2.0.0 against the required 2.1.1. The example exits with code 0.
- **Local environment** — Run `python3 scripts/example.py --local` with the same interpreter that launches the SDK. If the bot runs in a virtual environment, use its Python executable. The script reads package metadata only. Exit code 0 means Python, the SDK and all four dependency versions match. Code 1 flags rows for review.

For machine-readable output, add `--json`. A bot checking its own environment should run `python3 scripts/example.py --local --json` and require exit code 0, `mode` equal to `local` and `match` equal to true. Use `checks` to list the differences. Running with `--json` alone prints a synthetic demonstration.

Keep this check offline. Leave packages unchanged and avoid importing the SDK, wallets or the packages under test. Never request credentials, sign messages or submit orders.

## Report the result

Label the mode and target SDK version. Give the Python version and the expected and installed versions for each package. A `missing` row means the interpreter found no distribution metadata.

For a difference, identify the affected rows and point the user to the [Agent Kit environment setup](https://github.com/FairVenue/fairvenue-agent-kit/blob/6373a93960ae5e2461dd229d81678ebfd608bc16/experimental/native-testnet/README.md#pin-and-install) for their reviewed revision. Recheck with the same interpreter after the environment is updated.

If every row matches and `crypto_unavailable` persists, confirm the bot uses that interpreter and review the [SDK imports and startup self-test](https://github.com/FairVenue/fairvenue-agent-kit/blob/6373a93960ae5e2461dd229d81678ebfd608bc16/experimental/native-testnet/fairvenue_schema6/crypto.py). Matching metadata alone cannot confirm those runtime checks.
