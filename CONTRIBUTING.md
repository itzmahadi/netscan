# Contributing

Thanks for considering a contribution to NetScan.

## Before you start

- Keep the project focused on local development and troubleshooting.
- Do not add remote-host scanning, subnet discovery, stealth features, or arbitrary target support.
- Keep dependencies to the Python standard library unless there is a clear, documented reason otherwise.
- Never commit credentials, private machine data, or personal information.

## Development setup

NetScan requires Python 3.10 or newer and has no third-party runtime dependencies.

Run the tests before opening a pull request:

```bash
python -m unittest discover -s tests -v
```

## Pull requests

Please include:
- A concise explanation of the change
- Tests for new behavior
- Updated documentation when commands or behavior change

Keep changes small and easy to review.
