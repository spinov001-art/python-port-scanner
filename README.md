# 🔍 Python Port Scanner

Scan open ports on any host. Multi-threaded, identifies common services.

**Zero dependencies — pure Python stdlib. Educational tool for learning networking.**

## Usage

```bash
# Scan common ports
python port_scanner.py localhost

# Specific ports
python port_scanner.py 192.168.1.1 --ports 80,443,8080,3306

# Port range
python port_scanner.py example.com --range 1-1024
```

## Output

```
🔍 Scanning localhost (20 ports)...

  🟢    22/tcp  open  SSH
  🟢    80/tcp  open  HTTP
  🟢   443/tcp  open  HTTPS
  🟢  5432/tcp  open  PostgreSQL

  Scanned 20 ports in 0.3s
  Open: 4 | Closed: 16
```

## Features

- Multi-threaded (50 concurrent connections)
- Identifies 20 common services (HTTP, SSH, MySQL, etc.)
- Custom port lists or ranges
- Configurable timeout

## Note

This is an educational tool. Only scan hosts you own or have permission to scan.

## License

MIT
