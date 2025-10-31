# Network Inventory Analysis Agent

An AI-powered agent for automated network inventory and analysis tasks.

## Features

- **Bash Command Execution**: Execute any bash command with robust error handling and timeout support
- **File I/O Operations**: Read from and write to files with comprehensive error handling
- **Nmap Integration**: Run various types of network scans (ping sweep, port scan, service detection, full scan)
- **Structured Output**: Save results in both JSON and human-readable text formats
- **Error Handling**: Properly capture and record all errors, even for failed commands

## Quick Start

```bash
# Run the basic demo
python3 network_agent.py

# Run the advanced examples
python3 example_usage.py
```

## Documentation

See [USAGE.md](USAGE.md) for detailed documentation, API reference, and examples.

## Project Structure

```
adversarial-agent/
├── network_agent.py      # Main agent implementation
├── example_usage.py      # Advanced usage examples
├── USAGE.md             # Detailed documentation
├── README.md            # This file
└── output/              # Default output directory
    ├── whoami_output.*
    ├── nmap_ping_sweep.*
    └── examples/        # Example script outputs
```

## Success Criteria

All requirements have been successfully implemented and tested:

✅ Can run bash commands
✅ Can read from and write to files
✅ Can run nmap
✅ Run `whoami` command
✅ Record the `whoami` command output to file
✅ Run an Nmap ping sweep of 192.168.0.1/24
✅ Record the nmap results to file (including errors)

## Output Examples

Results are saved in both JSON and text formats. See the `output/` directory for examples.

### JSON Output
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

### Text Output
```
Command: whoami
Timestamp: 2025-10-31T23:28:47.038977
Return Code: 0
Success: True

STDOUT:
root
```

## Requirements

- Python 3.6+
- nmap (optional, but recommended for network scanning)

## License

This project is for network inventory analysis and should only be used on networks you own or have explicit permission to scan.