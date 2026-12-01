"""Local TCP server for the CYB333 midterm."""
import socket
from datetime import datetime

HOST, PORT = '127.0.0.1', 5000


def log(message):
    print(f'{datetime.now():%Y-%m-%d %H:%M:%S} | {message}', flush=True)


def main():
    try:
        # A TCP socket bound to localhost accepts only local connections.
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen(1)
            log(f'Server listening on {HOST}:{PORT}')
            connection, address = server.accept()
            with connection:
                connection.settimeout(30)
                log(f'Client connected: {address}')
                # Read complete newline-delimited messages rather than assuming
                # that one TCP receive operation contains one whole message.
                with connection.makefile('rb') as reader:
                    for raw in reader:
                        message = raw.decode('utf-8').rstrip('\r\n')
                        log(f'Received: {message}')
                        if message == 'quit':
                            connection.sendall(b'Goodbye!\n')
                            break
                        connection.sendall(f'Server received: {message}\n'.encode('utf-8'))
                log('Client disconnected; connection closing.')
        log('Server shut down cleanly.')
    except (OSError, UnicodeError) as error:
        log(f'Server error: {error}')
    except KeyboardInterrupt:
        log('Server stopped by user.')


if __name__ == '__main__':
    main()
