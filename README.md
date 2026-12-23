<div align="center">

# NetScan

**A small, localhost-only TCP service checker built with Python.**

[![Tests](https://github.com/itzmahadi/netscan/actions/workflows/tests.yml/badge.svg)](https://github.com/itzmahadi/netscan/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-2E8B57)
![Status](https://img.shields.io/badge/status-learning%20project-blue)

</div>

---

## Overview

NetScan is a Python command-line project for checking whether a fixed set of common TCP services are accepting connections on your own computer.

> **Scope and safety:** NetScan is intentionally limited to `127.0.0.1` (localhost). It does not accept hostnames, remote IP addresses, IP ranges, or arbitrary port lists. Use it to learn about services running on your own machine.

## Features

- Checks a predefined list of common local service ports.
- Shows each port's service label and connection result.
- Supports readable terminal output and JSON output.
- Uses only Python's standard library.
- Includes unit tests with mocked socket connections.
- Runs automated tests on Python 3.10–3.13 with GitHub Actions.

## Quick start

**Requirements:** Python 3.10 or newer. No third-party packages.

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

## Understanding the results

| Result | Meaning |
|---|---|
| **Open** | A TCP connection to that local port was accepted. |
| **Closed or unavailable** | No connection was established; the service may be stopped, the port may be closed, or the connection may have timed out. |

An open port does not prove that a service is secure or vulnerable. NetScan is a basic learning and troubleshooting aid, not a security audit.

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

This is an early-stage learning project. See the [roadmap](docs/ROADMAP.md), [contribution guidelines](CONTRIBUTING.md), and [security policy](SECURITY.md).

## License

No license has been added. All rights remain with the repository owner unless a license is added later.
