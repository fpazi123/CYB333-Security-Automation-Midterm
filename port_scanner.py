"""Sequential TCP scanner restricted to the assignment's authorized hosts."""
import argparse
import errno
import socket
import time
from datetime import datetime

ALLOWED_HOSTS = {'localhost', '127.0.0.1', 'scanme.nmap.org'}


def log(message):
    print(f'{datetime.now():%Y-%m-%d %H:%M:%S} | {message}', flush=True)


def parse_ports(value):
    # Accept a comma-separated list or an inclusive range of ports.
    try:
        if '-' in value:
            low, high = map(int, value.split('-'))
            if not 1 <= low <= high <= 65535:
                raise ValueError
            ports = list(range(low, high + 1))
        else:
            ports = list(dict.fromkeys(map(int, value.split(','))))
            if not ports or any(not 1 <= port <= 65535 for port in ports):
                raise ValueError
        return ports
    except ValueError:
        raise argparse.ArgumentTypeError('Use ports 1-65535, e.g. 22,80 or 4998-5002.') from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host')
    parser.add_argument('ports', type=parse_ports)
    args = parser.parse_args()
    host = args.host.lower()
    if host not in ALLOWED_HOSTS:
        log('Host rejected: only localhost, 127.0.0.1 and scanme.nmap.org are authorized.')
        return
    remote = host == 'scanme.nmap.org'
    if remote and len(args.ports) > 10:
        log('Remote test limited to 10 ports per run.')
        return
    try:
        address = socket.gethostbyname(host) if remote else '127.0.0.1'
    except OSError as error:
        log(f'Host resolution failed: {error}')
        return
    log(f'Scanning {host} ({address}); {len(args.ports)} TCP ports')
    started = time.monotonic()
    counts = {'OPEN': 0, 'CLOSED': 0, 'UNKNOWN': 0}
    try:
        for port in args.ports:
            # Close each socket automatically. Never send application data.
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    sock.settimeout(1.0)
                    result = sock.connect_ex((address, port))
                if result == 0:
                    status = 'OPEN'
                elif result == errno.ECONNREFUSED:
                    status = 'CLOSED'
                else:
                    status = 'UNKNOWN'
                log(f'Port {port}: {status} (result {result})')
            except OSError as error:
                status = 'UNKNOWN'
                log(f'Port {port}: {status} ({error})')
            counts[status] += 1
            # Sequential, rate-limited checks; slower for the public test host.
            time.sleep(1.0 if remote else 0.1)
    except KeyboardInterrupt:
        log('Scan stopped by user.')
    finally:
        log(f'Summary: {counts}; elapsed {time.monotonic() - started:.2f} seconds')


if __name__ == '__main__':
    main()
