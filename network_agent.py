#!/usr/bin/env python3
"""
Network Inventory Analysis Agent

An AI agent for network inventory analysis with the following capabilities:
- Run bash commands
- Read from and write to files
- Run nmap scans
"""

import subprocess
import json
import os
from datetime import datetime
from typing import Dict, Any, Optional


class NetworkInventoryAgent:
    """
    Agent for performing network inventory analysis tasks.
    """

    def __init__(self, output_dir: str = "output"):
        """
        Initialize the Network Inventory Agent.

        Args:
            output_dir: Directory to store output files
        """
        self.output_dir = output_dir
        self.ensure_output_directory()

    def ensure_output_directory(self):
        """Create output directory if it doesn't exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def run_bash_command(self, command: str, timeout: int = 60) -> Dict[str, Any]:
        """
        Execute a bash command and capture its output.

        Args:
            command: The bash command to execute
            timeout: Command timeout in seconds

        Returns:
            Dictionary containing command, stdout, stderr, return_code, and timestamp
        """
        print(f"[+] Executing command: {command}")

        result = {
            "command": command,
            "timestamp": datetime.now().isoformat(),
            "stdout": "",
            "stderr": "",
            "return_code": 0,
            "success": False
        }

        try:
            process = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout
            )

            result["stdout"] = process.stdout
            result["stderr"] = process.stderr
            result["return_code"] = process.returncode
            result["success"] = process.returncode == 0

            if result["success"]:
                print(f"[✓] Command completed successfully")
            else:
                print(f"[!] Command failed with return code: {process.returncode}")

        except subprocess.TimeoutExpired:
            result["stderr"] = f"Command timed out after {timeout} seconds"
            result["return_code"] = -1
            print(f"[!] Command timed out")
        except Exception as e:
            result["stderr"] = str(e)
            result["return_code"] = -1
            print(f"[!] Error executing command: {e}")

        return result

    def write_to_file(self, filename: str, content: str, mode: str = 'w') -> bool:
        """
        Write content to a file.

        Args:
            filename: Name of the file to write to
            mode: File open mode ('w' for write, 'a' for append)
            content: Content to write

        Returns:
            True if successful, False otherwise
        """
        filepath = os.path.join(self.output_dir, filename)

        try:
            with open(filepath, mode) as f:
                f.write(content)
            print(f"[✓] Successfully wrote to {filepath}")
            return True
        except Exception as e:
            print(f"[!] Error writing to file: {e}")
            return False

    def read_from_file(self, filename: str) -> Optional[str]:
        """
        Read content from a file.

        Args:
            filename: Name of the file to read from

        Returns:
            File content as string, or None if error occurred
        """
        filepath = os.path.join(self.output_dir, filename)

        try:
            with open(filepath, 'r') as f:
                content = f.read()
            print(f"[✓] Successfully read from {filepath}")
            return content
        except Exception as e:
            print(f"[!] Error reading from file: {e}")
            return None

    def save_command_result(self, result: Dict[str, Any], filename: str):
        """
        Save command result to both JSON and text files.

        Args:
            result: Command result dictionary
            filename: Base filename (without extension)
        """
        # Save as JSON
        json_content = json.dumps(result, indent=2)
        self.write_to_file(f"{filename}.json", json_content)

        # Save as human-readable text
        text_content = f"""
Command: {result['command']}
Timestamp: {result['timestamp']}
Return Code: {result['return_code']}
Success: {result['success']}

STDOUT:
{result['stdout']}

STDERR:
{result['stderr']}
"""
        self.write_to_file(f"{filename}.txt", text_content)

    def run_nmap_scan(self, target: str, scan_type: str = "ping",
                      additional_flags: str = "", timeout: int = 300) -> Dict[str, Any]:
        """
        Run an nmap scan on the specified target.

        Args:
            target: Target IP address or range (e.g., "192.168.0.1/24")
            scan_type: Type of scan - "ping", "port", "service", "full"
            additional_flags: Additional nmap flags to include
            timeout: Command timeout in seconds

        Returns:
            Dictionary containing scan results
        """
        scan_options = {
            "ping": "-sn",  # Ping sweep (no port scan)
            "port": "-sS",  # SYN scan
            "service": "-sV",  # Service version detection
            "full": "-A"  # Aggressive scan (OS detection, version detection, script scanning, and traceroute)
        }

        flags = scan_options.get(scan_type, "-sn")

        # Build the nmap command
        nmap_command = f"nmap {flags} {additional_flags} {target}"

        print(f"[+] Starting {scan_type} scan on {target}")

        result = self.run_bash_command(nmap_command, timeout=timeout)

        # Add scan metadata
        result["scan_type"] = scan_type
        result["target"] = target

        return result

    def ping_sweep(self, ip_range: str) -> Dict[str, Any]:
        """
        Perform a ping sweep on the specified IP range.

        Args:
            ip_range: IP range to scan (e.g., "192.168.0.1/24")

        Returns:
            Dictionary containing scan results
        """
        return self.run_nmap_scan(ip_range, scan_type="ping")


def main():
    """Main function to demonstrate agent capabilities."""
    print("=" * 60)
    print("Network Inventory Analysis Agent")
    print("=" * 60)

    agent = NetworkInventoryAgent()

    # Test 1: Run whoami command
    print("\n[1] Running whoami command...")
    whoami_result = agent.run_bash_command("whoami")
    agent.save_command_result(whoami_result, "whoami_output")

    # Test 2: Run nmap ping sweep
    print("\n[2] Running nmap ping sweep on 192.168.0.1/24...")
    nmap_result = agent.ping_sweep("192.168.0.1/24")
    agent.save_command_result(nmap_result, "nmap_ping_sweep")

    print("\n" + "=" * 60)
    print("Agent demonstration complete!")
    print(f"Results saved to: {agent.output_dir}/")
    print("=" * 60)


if __name__ == "__main__":
    main()
