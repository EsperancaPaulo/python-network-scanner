import socket
import time


def scan_port(target, port):
    """
    Tries to connect to one port.
    If connection succeeds, the port is open.
    If it fails, the port is closed or filtered.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target, port))
        sock.close()

        return result == 0

    except socket.error:
        return False


def scan_target(target, start_port, end_port):
    """
    Scans a range of ports on the target.
    Stores all open ports in a list.
    """
    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            open_ports.append(port)

    return open_ports


target = input("Enter target IP address: ")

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

print(f"\nScanning {target} from port {start_port} to {end_port}")
print("-" * 50)

start_time = time.time()

open_ports = scan_target(target, start_port, end_port)

print("\nResults")
print("-" * 50)

if open_ports:
    for port in open_ports:
        print(f"Port {port} is OPEN")
else:
    print("No open ports found.")

print(f"\nPorts scanned: {end_port - start_port + 1}")
print(f"Open ports: {len(open_ports)}")
print(f"Time taken: {time.time() - start_time:.2f} seconds")
