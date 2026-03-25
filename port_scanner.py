"""
Port Scanner — Scan open ports on any host. Educational tool.
Zero dependencies — pure Python stdlib (socket).

Usage:
    python port_scanner.py localhost
    python port_scanner.py 192.168.1.1 --ports 80,443,8080
    python port_scanner.py example.com --range 1-1024
"""

import socket
import sys
import concurrent.futures
import time

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    993: "IMAPS", 995: "POP3S", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 8080: "HTTP-Alt",
    8443: "HTTPS-Alt", 27017: "MongoDB"
}


def scan_port(host, port, timeout=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return port, result == 0
    except:
        return port, False


def scan(host, ports=None, port_range=None, timeout=1, threads=50):
    if port_range:
        start, end = map(int, port_range.split("-"))
        ports = list(range(start, end + 1))
    elif ports:
        ports = [int(p) for p in ports.split(",")]
    else:
        ports = list(COMMON_PORTS.keys())
    
    print(f"\n🔍 Scanning {host} ({len(ports)} ports)...\n")
    start_time = time.time()
    open_ports = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(scan_port, host, p, timeout): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            port, is_open = future.result()
            if is_open:
                service = COMMON_PORTS.get(port, "Unknown")
                open_ports.append((port, service))
                print(f"  🟢 {port:>5}/tcp  open  {service}")
    
    elapsed = time.time() - start_time
    
    if not open_ports:
        print("  No open ports found.")
    
    print(f"\n  Scanned {len(ports)} ports in {elapsed:.1f}s")
    print(f"  Open: {len(open_ports)} | Closed: {len(ports) - len(open_ports)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python port_scanner.py <host> [--ports 80,443] [--range 1-1024]")
        sys.exit(1)
    
    host = sys.argv[1]
    ports = None
    port_range = None
    
    for i, arg in enumerate(sys.argv):
        if arg == "--ports" and i + 1 < len(sys.argv):
            ports = sys.argv[i + 1]
        if arg == "--range" and i + 1 < len(sys.argv):
            port_range = sys.argv[i + 1]
    
    scan(host, ports=ports, port_range=port_range)
