import unittest
from unittest.mock import patch

import netscan


class NetScanTests(unittest.TestCase):
    @patch("netscan.socket.create_connection")
    def test_open_local_service(self, create_connection):
        class FakeConnection:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

        create_connection.return_value = FakeConnection()
        result = netscan.check_port(3000)
        self.assertEqual(result.status, "open")
        create_connection.assert_called_once_with(("127.0.0.1", 3000), timeout=netscan.DEFAULT_TIMEOUT)

    @patch("netscan.socket.create_connection", side_effect=ConnectionRefusedError)
    def test_closed_local_service(self, _create_connection):
        result = netscan.check_port(8080)
        self.assertEqual(result.status, "closed or unavailable")

    def test_rejects_ports_outside_fixed_list(self):
        with self.assertRaises(ValueError):
            netscan.scan_localhost([1])

    def test_scan_uses_only_supported_ports(self):
        with patch("netscan.check_port") as check:
            netscan.scan_localhost([3000, 80, 3000])
        self.assertEqual([call.args[0] for call in check.call_args_list], [80, 3000])


if __name__ == "__main__":
    unittest.main()
