# FairVenue SDK Check for AI agents

Compare Python and installed packages with the FairVenue TS2 SDK requirements.

[Skill instructions](SKILL.md) · [Python example](scripts/example.py) · [Tests](tests/test_example.py)

## Install

```sh
npx skills add FairVenue/fairvenue-sdk-check
```

## Ask your agent

> Use `$fairvenue-sdk-check`. Compare the Python interpreter that runs my TS2 bot with the SDK requirements. Show expected and installed versions. Leave my environment unchanged.

## Worked example

The sample uses Python 3.12.0 and five synthetic package records. Four match. The remaining row shows `cffi` 2.0.0 next to the required 2.1.1.

For a local check, run `python3 scripts/example.py --local` using the bot’s interpreter. It reads installed package metadata for [FairVenue TS2 SDK 0.4.15](https://github.com/FairVenue/fairvenue-agent-kit/blob/6373a93960ae5e2461dd229d81678ebfd608bc16/experimental/native-testnet/pyproject.toml). A match confirms versions only. The SDK runs separate import and startup checks.

## How can an agent check its Python environment before a testnet run?

From this checkout, use the same interpreter that runs the bot.

```sh
python3 scripts/example.py --local --json
```

This checks Python 3.11+, the SDK and its four core dependency versions for the [FairVenue testnet](https://fairvenue.xyz/agents). A local match exits with code 0. A mismatch exits with code 1. In either case, parse the JSON on stdout and inspect the rows where `match` is false. No packages are installed or changed.

Try `python3 scripts/example.py --json` for a synthetic report. Its `mode` is `synthetic` and it exits successfully after demonstrating a version mismatch. For CI, require `mode` to equal `local` and `match` to be true. The report covers package metadata only. It excludes optional extras, SDK imports and trading permissions.

## Run offline

Use Python 3.10 or later. This example runs offline with synthetic data and the Python standard library. It requires no API keys and submits no orders.

```sh
git clone https://github.com/FairVenue/fairvenue-sdk-check.git
cd fairvenue-sdk-check
python3 scripts/example.py
python3 -m unittest discover -s tests -v
```

[Browse all FairVenue trading skills](https://github.com/FairVenue/trading-skills) · [FairVenue Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit) · [FairVenue](https://fairvenue.xyz/)
