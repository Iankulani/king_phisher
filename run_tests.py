# run_tests.py
#!/usr/bin/env python3
"""
King Phisher - Test Runner
Runs all tests and checks
"""

import sys
import subprocess
import os

def run_command(cmd, description):
    """Run a command and return result"""
    print(f"\n{'='*60}")
    print(f"📋 {description}")
    print(f"{'='*60}")
    
    result = subprocess.run(cmd, shell=True, capture_output=False)
    return result.returncode == 0

def main():
    print("👑 KING PHISHER - Test Suite")
    print("=" * 60)
    
    tests = [
        ("python3 requirements_check.py", "Dependency Check"),
        ("python3 test_commands.py", "Unit Tests"),
        ("python3 healthcheck.py", "Health Check"),
    ]
    
    all_passed = True
    
    for cmd, description in tests:
        if not run_command(cmd, description):
            all_passed = False
            print(f"❌ {description} FAILED!")
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        return 0
    else:
        print("❌ SOME TESTS FAILED!")
        print("\n💡 Troubleshooting:")
        print("  1. Run: pip install -r requirements.txt")
        print("  2. Make sure king_phisher.py is in the same directory")
        print("  3. Check permissions for creating directories")
        return 1

if __name__ == "__main__":
    sys.exit(main())