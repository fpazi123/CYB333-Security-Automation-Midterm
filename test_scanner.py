"""Simulated network failure tests; no external traffic is generated."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import socket
import port_scanner


class ScannerTests(unittest.TestCase):
    def test_unreachable_host(self):
        output = io.StringIO()
        with patch('sys.argv', ['port_scanner.py', 'scanme.nmap.org', '80']), \
                patch('socket.gethostbyname', side_effect=socket.gaierror('Simulated DNS failure')), \
                redirect_stdout(output):
            port_scanner.main()
        print(output.getvalue(), end='')
        self.assertIn('Host resolution failed', output.getvalue())

    def test_network_unreachable(self):
        output = io.StringIO()
        with patch('sys.argv', ['port_scanner.py', 'localhost', '80']), \
                patch('socket.socket', side_effect=OSError('Simulated network unreachable')), \
                redirect_stdout(output):
            port_scanner.main()
        print(output.getvalue(), end='')
        self.assertIn('UNKNOWN', output.getvalue())


if __name__ == '__main__':
    unittest.main()
