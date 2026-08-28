# Python Network Scanner

A Python-based TCP port scanner created as a cybersecurity learning project.

The scanner allows a user to enter a hostname or IP address, select a port range, and identify open TCP ports and their commonly associated services.

This project was built from scratch as part of my journey toward becoming a Cybersecurity Analyst.

---

## Features

- Scan a custom range of TCP ports
- Accept hostnames or IP addresses
- Resolve hostnames to IP addresses using DNS
- Detect open TCP ports
- Identify common network services
- Validate port numbers
- Handle invalid hostnames
- Handle invalid port input
- Display scan statistics
- Measure scan duration
- Store detected open ports for further processing

---

## Technologies

- Python 3
- Python `socket` library
- Python `time` library
- Git
- GitHub
- macOS Terminal
- Visual Studio Code

---

## How It Works

The scanner follows these steps:

1. The user enters a hostname or IP address.
2. If a hostname is entered, the program uses DNS resolution to obtain its IP address.
3. The user enters a starting and ending port.
4. The program validates that the port numbers are within the valid range of 1–65535.
5. The scanner attempts to establish a TCP connection to each port.
6. `connect_ex()` returns a status code indicating whether the connection was successful.
7. Open ports are stored in a Python list.
8. A Python dictionary is used to match common port numbers with their associated services.
9. The program displays the open ports, services, number of ports scanned, number of open ports, and scan duration.

---

## Common Services

The scanner includes mappings for several commonly used network services:

| Port | Service | Purpose |
|------|---------|---------|
| 21 | FTP | File Transfer Protocol |
| 22 | SSH | Secure Shell |
| 23 | Telnet | Remote access |
| 25 | SMTP | Email transmission |
| 53 | DNS | Domain Name System |
| 80 | HTTP | Web traffic |
| 110 | POP3 | Email retrieval |
| 143 | IMAP | Email retrieval |
| 443 | HTTPS | Secure web traffic |
| 3306 | MySQL | Database service |
| 3389 | RDP | Remote Desktop Protocol |

---

## Example Usage

Run the scanner with:

```bash
python3 src/scanner.py
```

Example:

```text
Enter target hostname or IP address: google.com
Resolved target: google.com -> xxx.xxx.xxx.xxx

Start port: 80
End port: 443

Scanning google.com (xxx.xxx.xxx.xxx)
Ports: 80 - 443
--------------------------------------------------

Results
--------------------------------------------------
Port 80 is OPEN (HTTP)
Port 443 is OPEN (HTTPS)

Ports scanned: 364
Open ports: 2
Time taken: 181.61 seconds
```

The exact IP address and scan results may vary depending on the target's network configuration and DNS resolution.

---

## Error Handling

The scanner includes error handling for invalid hostnames and invalid user input.

For example, if an invalid hostname is entered:

```text
Enter target hostname or IP address: invalid-example.com
Invalid hostname or IP address. Please try again.
```

The program also checks that:

- Ports are between 1 and 65535.
- The starting port is not greater than the ending port.
- Port values entered by the user are valid numbers.

---

## What I Learned

Through this project, I learned and practiced several Python, networking, and cybersecurity concepts.

### Python

- How to define and use functions with `def`
- How to use variables
- How to use lists to store multiple values
- How to use dictionaries with key-value pairs
- How to use `for` loops
- How to use `if` statements
- How to use `try` and `except` for error handling
- How to work with Python libraries
- How to measure program execution time

### Networking

- The difference between IP addresses and ports
- How TCP connections work at a basic level
- What network sockets are
- How DNS resolves hostnames into IP addresses
- The purpose of common network ports
- The difference between open and closed ports
- How services are associated with specific ports
- The concept of attack surface

### Cybersecurity

This project introduced me to basic network reconnaissance.

I learned that an open port does not automatically mean that a system is vulnerable. An open port indicates that a service is accepting connections, which may require further investigation.

I also learned that exposed services can contribute to a system's attack surface, particularly when services are unnecessary, outdated, misconfigured, or improperly secured.

### Version Control

I practiced using Git throughout the development process.

The project was developed through multiple commits so that changes could be tracked individually.

Examples of development stages included:

- Building the initial TCP port scanner
- Adding input validation
- Adding hostname resolution and error handling
- Adding service detection

---

## Development Challenges

One of the challenges I encountered was handling invalid hostnames.

Initially, the scanner expected an IP address. I later added hostname resolution so that users could enter a hostname such as:

```text
google.com
```

instead of having to know its IP address.

Another challenge was handling failed TCP connections without stopping the entire scanner. This led to the use of `connect_ex()` and error handling.

I also learned that scanning ports sequentially can become slow when scanning larger port ranges. This is an area I plan to improve in a future version.

---

## Future Improvements

Planned improvements include:

- Improve scanning speed using concurrency
- Add command-line arguments
- Add more service mappings
- Add service and version detection
- Export scan results to a file
- Add automated tests
- Improve result formatting
- Add logging
- Add configurable timeout values

---

## Security Considerations

An open port is not automatically a vulnerability.

Open ports simply indicate that services are accepting connections. Security professionals can use this information as part of network reconnaissance and attack-surface analysis.

A security assessment would require additional investigation to determine whether an exposed service is necessary, properly configured, securely authenticated, updated, and free from known vulnerabilities.

This project should only be used against systems that you own or have explicit permission to test.

---

## Project Structure

```text
python-network-scanner/
│
├── README.md
├── src/
│   └── scanner.py
├── docs/
├── screenshots/
└── tests/
```

---

## Author

**Esperanca H. Paulo**

Computer Science Student | Aspiring Cybersecurity Analyst

This project is part of my cybersecurity learning journey, where I am developing practical skills in Python, networking, Linux, security tools, and security analysis.
