#!/usr/bin/env python3
"""Inspect a small, fixed set of TCP services on this computer only."""

from __future__ import annotations

import argparse
import json
import socket
from dataclasses import asdict, dataclass
from typing import Iterable

LOCAL_HOST = "127.0.0.1"
DEFAULT_TIMEOUT = 0.4

# Common local development and database services. The target is deliberately
# fixed to loopback; this tool does not accept remote hosts or address ranges.
COMMON_SERVICES = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3000: "Development server",
    3306: "MySQL",
    5000: "Development server",
    5432: "PostgreSQL",
    8000: "Development server",
    8080: "HTTP alternate",
}


@dataclass(frozen=True)
class PortResult:
    port: int
    service: str
    status: str


def check_port(port: int, timeout: float = DEFAULT_TIMEOUT) -> PortResult:
    """Check whether a TCP service accepts connections on 127.0.0.1."""
    service = COMMON_SERVICES[port]
    try:
        with socket.create_connection((LOCAL_HOST, port), timeout=timeout):
            status = "open"
    except (ConnectionRefusedError, TimeoutError, OSError):
        status = "closed or unavailable"
    return PortResult(port=port, service=service, status=status)


def scan_localhost(ports: Iterable[int] = COMMON_SERVICES, timeout: float = DEFAULT_TIMEOUT) -> list[PortResult]:
    """Check only the predefined local service ports."""
    selected_ports = sorted(set(ports))
    unknown = [port for port in selected_ports if port not in COMMON_SERVICES]
    if unknown:
        raise ValueError(f"Unsupported port(s): {unknown}")
    return [check_port(port, timeout) for port in selected_ports]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check a fixed list of common TCP services on this computer (127.0.0.1)."
    )
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    parser.add_argument(
        "--timeout", type=float, default=DEFAULT_TIMEOUT,
        help=f"connection timeout in seconds (default: {DEFAULT_TIMEOUT})",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if not 0.05 <= args.timeout <= 3.0:
        parser.error("--timeout must be between 0.05 and 3.0 seconds")

    results = scan_localhost(timeout=args.timeout)
    if args.json:
        print(json.dumps({"target": LOCAL_HOST, "results": [asdict(item) for item in results]}, indent=2))
        return 0

    print(f"NetScan — local service check for {LOCAL_HOST}\n")
    print(f"{'PORT':<8}{'SERVICE':<25}STATUS")
    print("-" * 55)
    for item in results:
        print(f"{item.port:<8}{item.service:<25}{item.status}")
    print("\nOnly this computer's loopback interface was checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
