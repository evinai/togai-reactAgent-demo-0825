#!/usr/bin/env python3
"""
🚀 UV Build Script
==================

Simple build script using UV for the togai-react package.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(cmd, cwd=None):
    """Run a command and return success status."""
    try:
        result = subprocess.run(
            cmd, shell=True, cwd=cwd, check=True, capture_output=True, text=True
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr


def main():
    """Main build function."""
    print("🚀 Building togai-react package with UV...")

    # Change to package directory
    package_dir = Path("togai-react-package-demo")
    if not package_dir.exists():
        print("❌ Package directory not found!")
        return 1

    # Clean previous builds
    print("🧹 Cleaning previous builds...")
    dist_dir = package_dir / "dist"
    if dist_dir.exists():
        import shutil

        shutil.rmtree(dist_dir)

    # Build with UV
    print("📦 Building package with UV...")
    success, output = run_command("uv build", cwd=package_dir)

    if not success:
        print(f"❌ Build failed: {output}")
        return 1

    print("✅ Build successful!")

    # Show built packages
    if dist_dir.exists():
        packages = list(dist_dir.glob("*"))
        print(f"\n📦 Built packages ({len(packages)}):")
        for pkg in packages:
            size = pkg.stat().st_size / 1024  # KB
            print(f"  📄 {pkg.name} ({size:.1f} KB)")

    print("\n🎉 Package build complete!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
