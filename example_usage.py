#!/usr/bin/env python3
"""
Example usage of the Network Inventory Agent

This script demonstrates various capabilities of the agent including:
- System information gathering
- Network scanning
- Error handling
- Custom command execution
"""

from network_agent import NetworkInventoryAgent


def collect_system_info(agent):
    """Collect various system information."""
    print("\n" + "=" * 60)
    print("COLLECTING SYSTEM INFORMATION")
    print("=" * 60)

    commands = {
        "whoami": "whoami",
        "hostname": "hostname",
        "date": "date",
        "uptime": "uptime",
        "kernel": "uname -a"
    }

    for name, cmd in commands.items():
        print(f"\n[+] Running: {cmd}")
        result = agent.run_bash_command(cmd)
        agent.save_command_result(result, f"sysinfo_{name}")


def network_discovery(agent, target_network):
    """Perform network discovery on target network."""
    print("\n" + "=" * 60)
    print(f"NETWORK DISCOVERY: {target_network}")
    print("=" * 60)

    print(f"\n[+] Running ping sweep on {target_network}")
    result = agent.ping_sweep(target_network)
    agent.save_command_result(result, "network_discovery")

    return result


def demonstrate_file_operations(agent):
    """Demonstrate file read/write operations."""
    print("\n" + "=" * 60)
    print("FILE OPERATIONS DEMO")
    print("=" * 60)

    # Write a test file
    print("\n[+] Writing test file...")
    test_content = "Network Inventory Agent\nTest File\nTimestamp: 2025-10-31\n"
    agent.write_to_file("test_file.txt", test_content)

    # Read the file back
    print("[+] Reading test file...")
    content = agent.read_from_file("test_file.txt")
    if content:
        print(f"[✓] File content:\n{content}")

    # Append to the file
    print("[+] Appending to test file...")
    agent.write_to_file("test_file.txt", "Additional line appended\n", mode='a')

    # Read again
    print("[+] Reading updated file...")
    content = agent.read_from_file("test_file.txt")
    if content:
        print(f"[✓] Updated content:\n{content}")


def demonstrate_error_handling(agent):
    """Demonstrate proper error handling."""
    print("\n" + "=" * 60)
    print("ERROR HANDLING DEMO")
    print("=" * 60)

    # Try to run a non-existent command
    print("\n[+] Running non-existent command (to demonstrate error handling)...")
    result = agent.run_bash_command("this_command_does_not_exist_12345")
    agent.save_command_result(result, "error_example")

    print(f"\n[✓] Error properly captured:")
    print(f"    Return Code: {result['return_code']}")
    print(f"    Success: {result['success']}")
    print(f"    Error Message: {result['stderr']}")


def main():
    """Main demonstration function."""
    print("=" * 60)
    print("NETWORK INVENTORY AGENT - EXAMPLE USAGE")
    print("=" * 60)

    # Initialize agent with custom output directory
    agent = NetworkInventoryAgent(output_dir="output/examples")

    # Demonstrate different capabilities
    collect_system_info(agent)
    demonstrate_file_operations(agent)
    demonstrate_error_handling(agent)

    # Network scanning (may fail if nmap not installed)
    network_discovery(agent, "192.168.0.1/24")

    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print(f"All results saved to: {agent.output_dir}/")
    print("=" * 60)


if __name__ == "__main__":
    main()
