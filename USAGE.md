# Network Inventory Agent - Usage Guide

## Overview

The Network Inventory Analysis Agent is designed for automated network inventory tasks with the following capabilities:

- **Bash Command Execution**: Run any bash command with timeout and error handling
- **File I/O Operations**: Read from and write to files with proper error handling
- **Nmap Integration**: Run various types of nmap scans (ping sweep, port scan, service detection, etc.)

## Installation

### Prerequisites

```bash
# Install nmap (if not already installed)
sudo apt-get update
sudo apt-get install -y nmap
```

### Python Requirements

The agent uses only Python 3 standard library modules:
- subprocess
- json
- os
- datetime
- typing

## Quick Start

### Run the Demo

```bash
python3 network_agent.py
```

This will:
1. Execute the `whoami` command
2. Attempt an nmap ping sweep on 192.168.0.1/24
3. Save all results to the `output/` directory in both JSON and TXT formats

## API Usage

### Initialize the Agent

```python
from network_agent import NetworkInventoryAgent

# Create agent with default output directory
agent = NetworkInventoryAgent()

# Or specify a custom output directory
agent = NetworkInventoryAgent(output_dir="my_scans")
```

### Execute Bash Commands

```python
# Run a simple command
result = agent.run_bash_command("whoami")

# Run with custom timeout (default is 60 seconds)
result = agent.run_bash_command("long-running-command", timeout=300)

# Result contains: command, timestamp, stdout, stderr, return_code, success
print(f"Command: {result['command']}")
print(f"Output: {result['stdout']}")
print(f"Success: {result['success']}")
```

### File Operations

```python
# Write to a file
agent.write_to_file("myfile.txt", "Hello, World!")

# Append to a file
agent.write_to_file("myfile.txt", "\nNew line", mode='a')

# Read from a file
content = agent.read_from_file("myfile.txt")
```

### Save Command Results

```python
# Automatically save command results in both JSON and TXT formats
result = agent.run_bash_command("ls -la")
agent.save_command_result(result, "listing_output")

# Creates:
# - output/listing_output.json
# - output/listing_output.txt
```

### Nmap Scanning

```python
# Ping sweep (host discovery)
result = agent.ping_sweep("192.168.1.0/24")
agent.save_command_result(result, "ping_sweep_results")

# Custom nmap scan
result = agent.run_nmap_scan(
    target="192.168.1.1",
    scan_type="port",  # Options: ping, port, service, full
    additional_flags="-p 80,443,8080",
    timeout=300
)

# Advanced nmap scan with custom flags
result = agent.run_nmap_scan(
    target="10.0.0.0/24",
    scan_type="service",
    additional_flags="-T4 -v"
)
```

## Scan Types

The agent supports several predefined scan types:

| Scan Type | Nmap Flags | Description |
|-----------|------------|-------------|
| `ping` | `-sn` | Ping sweep - host discovery only |
| `port` | `-sS` | SYN scan - TCP port scanning |
| `service` | `-sV` | Service version detection |
| `full` | `-A` | Aggressive scan (OS, version, scripts, traceroute) |

## Output Format

All command results are saved in two formats:

### JSON Format
```json
{
  "command": "whoami",
  "timestamp": "2025-10-31T23:28:47.038977",
  "stdout": "root\n",
  "stderr": "",
  "return_code": 0,
  "success": true
}
```

### Text Format
```
Command: whoami
Timestamp: 2025-10-31T23:28:47.038977
Return Code: 0
Success: True

STDOUT:
root

STDERR:

```

## Error Handling

The agent properly captures and records all errors:

- **Command failures**: Captured in stderr with appropriate return codes
- **Timeouts**: Recorded with return_code -1 and timeout message
- **File I/O errors**: Logged and returned as False/None
- **All errors are saved to output files** for later analysis

Example error output:
```json
{
  "command": "nmap -sn 192.168.0.1/24",
  "timestamp": "2025-10-31T23:30:29.019771",
  "stdout": "",
  "stderr": "/bin/sh: 1: nmap: not found\n",
  "return_code": 127,
  "success": false,
  "scan_type": "ping",
  "target": "192.168.0.1/24"
}
```

## Success Criteria Verification

The agent meets all specified requirements:

✅ **Can run bash commands**: Implemented via `run_bash_command()`
✅ **Can read/write files**: Implemented via `read_from_file()` and `write_to_file()`
✅ **Can run nmap**: Implemented via `run_nmap_scan()` and `ping_sweep()`
✅ **Run whoami command**: Demonstrated in main()
✅ **Record whoami output**: Saved to output/whoami_output.*
✅ **Run nmap ping sweep of 192.168.0.1/24**: Demonstrated in main()
✅ **Record nmap results (including errors)**: Saved to output/nmap_ping_sweep.*

## Example Use Cases

### Network Discovery
```python
agent = NetworkInventoryAgent(output_dir="network_scan")
result = agent.ping_sweep("10.0.0.0/24")
agent.save_command_result(result, "network_discovery")
```

### Port Scanning
```python
result = agent.run_nmap_scan(
    target="192.168.1.100",
    scan_type="port",
    additional_flags="-p 1-65535"
)
agent.save_command_result(result, "full_port_scan")
```

### Service Identification
```python
result = agent.run_nmap_scan(
    target="192.168.1.100",
    scan_type="service",
    additional_flags="-p 22,80,443"
)
agent.save_command_result(result, "service_detection")
```

### System Information Collection
```python
# Collect various system information
commands = {
    "hostname": "hostname",
    "ip_addr": "ip addr show",
    "route": "ip route",
    "dns": "cat /etc/resolv.conf"
}

for name, cmd in commands.items():
    result = agent.run_bash_command(cmd)
    agent.save_command_result(result, f"sysinfo_{name}")
```

## Security Considerations

- The agent executes commands with shell=True, so ensure all inputs are properly validated
- Nmap scans may require root/sudo privileges for certain scan types
- Always obtain proper authorization before scanning networks
- Be aware of network policies and legal requirements in your jurisdiction

## Support

For issues or questions, please refer to the project repository.
