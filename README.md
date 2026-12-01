# CYB333 Security Automation – Midterm starter
Student: Filipe Pazi

Python 3; no extra packages. Open Terminal in this folder. Use `python3` on macOS or `py -3` on Windows. The server accepts one client session and then exits. Restart it for each communication test. The programs log local timestamps; for argument errors run `date` immediately before the command (PowerShell: `Get-Date`).

## Test 1: Client/server
Terminal A: `python3 server.py`
Terminal B: `python3 client.py`
Enter `Hello from Filipe`, then `quit`. Capture both terminals showing messages and shutdown. Run the client again without restarting the server; capture the refusal.

## Test 2: Scanner
Run `python3 port_scanner.py 127.0.0.1 80,443,22,21` and capture actual results.
To guarantee a local listening service for a custom range, start `python3 -m http.server 8000 --bind 127.0.0.1` in another terminal. Run `python3 port_scanner.py localhost 7998-8002` and then `python3 port_scanner.py localhost 7990-8010` to compare elapsed times. Stop the HTTP server with Ctrl+C.
For the authorized public host, run once: `python3 port_scanner.py scanme.nmap.org 22,80,443`. Follow https://scanme.nmap.org/ guidelines. Do not repeat unnecessarily.
Invalid input: `date` then `python3 port_scanner.py localhost 70000`.
Unauthorized input: `python3 port_scanner.py invalid.invalid 80` (rejected before networking; this is NOT a true unreachable-host test).
To safely demonstrate an unreachable-host condition without scanning another host, use the simulated error test below. Clearly label the result as simulated, not a live scan.

`python3 -m unittest -v test_scanner.py`

An unsuccessful TCP connection does not always prove a port is closed; UNKNOWN covers timeouts and other errors. The scanner restricts targets, caps public scan size, and pauses between attempts.

## Submission
Upload server.py, client.py, port_scanner.py and optionally test_scanner.py to your own GitHub repository. Capture actual screenshots on your computer, including timestamps. Keep a record of changes you personally make and AI prompts you actually use. Write the reflection yourself, including your actual results, challenges, changes, and ethical considerations. Official testing policy: https://scanme.nmap.org/ (verify for APA citation).

AI disclosure: ChatGPT provided these starter scripts and testing instructions in response to the supplied midterm requirements. Review and understand all code before submission. Local checks in ChatGPT's execution environment are not a substitute for your own screenshots.
