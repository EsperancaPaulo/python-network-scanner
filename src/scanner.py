import socket
import time


# Common network services
SERVICES = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP"
}


def scan_port(target_ip, port):
    """Check if one TCP port is open."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target_ip, port))
        sock.close()

        return result == 0

    except socket.error:
        return False


def scan_target(target_ip, start_port, end_port):
    """Scan a range of ports and return a list of open ports."""
    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target_ip, port):
            open_ports.append(port)

    return open_ports


# Get target from user
target = input("Enter target hostname or IP address: ")

# Resolve hostname to IP address
try:
    target_ip = socket.gethostbyname(target)
    print(f"Resolved target: {target} -> {target_ip}")

except socket.gaierror:
    print("Invalid hostname or IP address. Please try again.")
    exit()


# Get and validate port range
while True:
    try:
        start_port = int(input("Start port: "))
        end_port = int(input("End port: "))

        if start_port < 1 or end_port > 65535:
            print("Ports must be between 1 and 65535.\n")
            continue

        if start_port > end_port:
            print("Start port cannot be greater than end port.\n")
            continue

        break

    except ValueError:
        print("Please enter valid numbers.\n")


print(f"\nScanning {target} ({target_ip})")
print(f"Ports: {start_port} - {end_port}")
print("-" * 50)

start_time = time.time()

open_ports = scan_target(target_ip, start_port, end_port)

print("\nResults")
print("-" * 50)

if open_ports:
    for port in open_ports:
        service = SERVICES.get(port, "Unknown service")
        print(f"Port {port} is OPEN ({service})")
else:
    print("No open ports found.")

print(f"\nPorts scanned: {end_port - start_port + 1}")
print(f"Open ports: {len(open_ports)}")
print(f"Time taken: {time.time() - start_time:.2f} seconds")

