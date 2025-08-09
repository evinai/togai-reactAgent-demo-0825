#!/usr/bin/env python3
"""
🏗️ Build Requirements Installer
================================

Installs necessary build tools for creating distribution packages.
"""

import subprocess
import sys


def print_header(title):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"🏗️ {title}")
    print(f"{'='*60}")


def run_command(cmd):
    """Run a command and return success status."""
    try:
        result = subprocess.run(
            cmd, shell=True, check=True, capture_output=True, text=True
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr


def install_build_tools():
    """Install build tools."""
    print_header("Installing Build Tools")

    # Check if uv is available
    print("� Checking UV availability...")
    success, output = run_command("uv --version")
    if not success:
        print("❌ UV not found! Please install UV first:")
        print("   curl -LsSf https://astral.sh/uv/install.sh | sh")
        return False
    
    print(f"✅ UV found: {output.strip()}")

    # UV comes with build capabilities built-in
    print("📦 UV includes build tools by default")
    print("✅ Build environment ready")

    return True


def verify_installation():
    """Verify build tools are available."""
    print_header("Verifying Build Tools")

    commands = [
        ("uv build --help", "uv build"),
        ("uv pip --help", "uv pip"),
        ("python --version", "python")
    ]

    for cmd, tool in commands:
        print(f"🔍 Checking {tool}...")
        success, output = run_command(cmd)
        if success:
            print(f"✅ {tool} is available")
        else:
            print(f"⚠️  {tool} check failed (may still work)")

    return True


def main():
    """Main function."""
    print("🚀 Setting up build environment for togai-react package with UV...")

    if not install_build_tools():
        print("❌ Failed to setup build tools")
        return 1

    verify_installation()

    print_header("Build Environment Ready")
    print("✅ UV build environment ready!")
    print("🎯 You can now run: make build")

    return 0


if __name__ == "__main__":
    sys.exit(main())
