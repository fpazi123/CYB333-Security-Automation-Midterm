"""Local TCP client for the CYB333 midterm."""
import socket
from datetime import datetime

HOST, PORT = '127.0.0.1', 5000


def log(message):
    print(f'{datetime.now():%Y-%m-%d %H:%M:%S} | {message}', flush=True)


def main():
    try:
        # The timeout prevents a connection or response from hanging forever.
        with socket.create_connection((HOST, PORT), timeout=5) as client:
            log(f'Connected to {HOST}:{PORT}')
            with client.makefile('rb') as reader:
                while True:
                    message = input('Message (quit to disconnect): ')
                    client.sendall((message + '\n').encode('utf-8'))
                    log(f'Sent: {message}')
                    response = reader.readline()
                    if not response:
                        log('Server closed the connection.')
                        break
                    log(f'Received: {response.decode("utf-8").strip()}')
                    if message == 'quit':
                        client.shutdown(socket.SHUT_WR)
                        break
        log('Client disconnected cleanly.')
    except ConnectionRefusedError:
        log('Connection refused. Start the server first.')
    except (OSError, UnicodeError) as error:
        log(f'Client error: {error}')
    except (KeyboardInterrupt, EOFError):
        log('Client stopped by user.')


if __name__ == '__main__':
    main()
