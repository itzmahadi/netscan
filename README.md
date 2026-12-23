# NetScan

**NetScan** is a small Python command-line project for checking whether a fixed set of common TCP services are accepting connections on your own computer.

> **Scope and safety:** NetScan is intentionally limited to 127.0.0.1 (localhost). It does not accept hostnames, remote IP addresses, IP ranges, or arbitrary port lists. Use it to learn about services running on your own machine.

## Features

- Checks a short, predefined list of common local service ports
- Shows each port's service label and whether a connection was accepted
- Supports readable terminal output and JSON output
- Uses only Python's standard library
- Includes unit tests that mock socket connections; tests do not scan a network

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run it

Clone the repository and enter its directory:

```bash
git clone https://github.com/itzmahadi/netscan.git
cd netscan
```

Run the local check:

```bash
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

## Current scope and possible improvements

This first version deliberately checks only localhost and a fixed list of ports. Possible next steps include clearer platform-specific guidance, structured logging, and additional unit tests.

## License

No license has been added. All rights remain with the repository owner unless a license is added later.
