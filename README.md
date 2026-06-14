# Python Port Scanner

## Overview

A simple Python-based Port Scanner that scans a target IP address and checks whether ports are open or closed using socket programming.

This project was built to strengthen networking and cybersecurity fundamentals, including IP addresses, ports, sockets, and TCP connections.

## Features

* Scan a target IP address
* Detect open and closed ports
* Uses Python socket programming
* Timeout support for faster scanning
* Beginner-friendly cybersecurity project

## Technologies Used

* Python
* Socket Module
* Networking Fundamentals

## How It Works

1. User enters a target IP address.
2. The scanner loops through a range of ports.
3. A socket connection attempt is made for each port.
4. If the connection succeeds, the port is marked as OPEN.
5. Otherwise, the port is marked as CLOSED.

## Example Output

```text
WELCOME TO PORT SCANNER

Enter IP Address: 127.0.0.1

Port 7995 is CLOSED
Port 7996 is CLOSED
Port 7997 is CLOSED
Port 8000 is OPEN
Port 8001 is CLOSED
```

## How to Run

```bash
python scanner.py
```

Enter the target IP address when prompted.

## Future Improvements

* Custom port ranges
* Service name detection
* Multithreading
* Export results to TXT/CSV
* GUI using Tkinter

## Author

Madhumita Bhunya
