import errno
import unittest

from local_network_scanner import scan_localhost


class FakeSocket:
    def __init__(self, family, socket_type, outcomes, addresses):
        self.outcomes = outcomes
        self.addresses = addresses
        self.timeout = None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def settimeout(self, timeout):
        self.timeout = timeout

    def connect_ex(self, address):
        self.addresses.append(address)
        return self.outcomes[address[1]]


class LocalNetworkScannerTests(unittest.TestCase):
    def test_reports_open_closed_and_unconfirmed_ports_on_loopback(self):
        outcomes = {80: 0, 81: errno.ECONNREFUSED, 82: errno.ETIMEDOUT}
        addresses = []

        def socket_factory(family, socket_type):
            return FakeSocket(family, socket_type, outcomes, addresses)

        results = scan_localhost((80, 81, 82), timeout=0.2, socket_factory=socket_factory)

        self.assertEqual(
            [(result.port, result.state) for result in results],
            [(80, "open"), (81, "closed"), (82, "unconfirmed")],
        )
        self.assertEqual(addresses, [("127.0.0.1", 80), ("127.0.0.1", 81), ("127.0.0.1", 82)])

    def test_rejects_invalid_ports_before_opening_sockets(self):
        def forbidden_socket_factory(*args):
            self.fail("No socket should be opened for an invalid port")

        with self.assertRaises(ValueError):
            scan_localhost((0,), socket_factory=forbidden_socket_factory)
        with self.assertRaises(ValueError):
            scan_localhost((65536,), socket_factory=forbidden_socket_factory)

    def test_rejects_timeout_above_two_seconds(self):
        with self.assertRaises(ValueError):
            scan_localhost((80,), timeout=2.1)


if __name__ == "__main__":
    unittest.main()
