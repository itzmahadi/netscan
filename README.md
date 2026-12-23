# NetScan

[![Tests](https://github.com/itzmahadi/netscan/actions/workflows/tests.yml/badge.svg)](https://github.com/itzmahadi/netscan/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-brightgreen)

**NetScan** is a small Python command-line project for checking whether a fixed set of common TCP services are accepting connections on your own computer.

> **Scope and safety:** NetScan is intentionally limited to 127.0.0.1 (localhost). It does not accept hostnames, remote IP addresses, IP ranges, or arbitrary port lists. Use it to learn about services running on your own machine.

## Features

- Checks a predefined list of common local service ports
- Shows each port's service label and whether a connection was accepted
- Supports readable terminal output and JSON output
- Uses only Python's standard library
- Includes unit tests with mocked socket connections
- Runs automated tests on Python 3.10–3.13 with GitHub Actions

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run it

```bash
git clone https://github.com/itzmahadi/netscan.git
cd netscan
python netscan.py
```

Print machine-readable JSON:

```bash
python netscan.py --json
```

Adjust the connection timeout (allowed range: 0.05–3 seconds):

```bash
python netscan.py --timeout 0.8
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

The tests mock the connection function, so they do not contact other computers or require any service to be running.

## How to interpret results

- **open** — a TCP connection to that local port was accepted.
- **closed or unavailable** — no connection was established. The service may be stopped, the port may be closed, or the connection may have timed out.

An open port does not prove that a service is secure or vulnerable. This tool is a basic learning and troubleshooting aid, not a security audit.

## Project structure

```text
netscan/
├── .github/workflows/tests.yml
├── docs/ROADMAP.md
├── tests/test_netscan.py
├── .gitignore
├── CONTRIBUTING.md
├── SECURITY.md
├── README.md
└── netscan.py
```

## Project status

This is an early-stage learning project. See [the roadmap](docs/ROADMAP.md) for planned improvements, [contribution guidelines](CONTRIBUTING.md), and the [security policy](SECURITY.md).

## License

No license has been added. All rights remain with the repository owner unless a license is added later.
