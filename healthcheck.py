# healthcheck.py
#!/usr/bin/env python3
"""
King Phisher - Health Check Endpoint
For monitoring and Docker health checks
"""

import sys
import os
import json
import argparse
import sqlite3
from datetime import datetime

def check_database(db_path):
    """Check database health"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        conn.close()
        return len(tables) > 0, f"Found {len(tables)} tables"
    except Exception as e:
        return False, str(e)

def check_config():
    """Check configuration"""
    config_path = os.path.expanduser("~/.king_phisher/config.json")
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                import json
                config = json.load(f)
            return True, "Config loaded"
        except Exception as e:
            return False, str(e)
    return True, "No config file (using defaults)"

def check_directories():
    """Check required directories"""
    base_dir = os.path.expanduser("~/.king_phisher")
    required_dirs = [
        "payloads", "workspaces", "scans", "nikto_results",
        "whatsapp_session", "phishing_pages", "reports",
        "traffic_logs", "phishing_templates", "captured_credentials",
        "ssh_keys", "ssh_logs", "time_history", "sessions",
        "webhooks", "plugins", "modules"
    ]
    
    missing = []
    for d in required_dirs:
        dir_path = os.path.join(base_dir, d)
        if not os.path.exists(dir_path):
            missing.append(d)
    
    return len(missing) == 0, f"Missing: {missing}" if missing else "All directories exist"

def check_port(port):
    """Check if port is available"""
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', port))
    sock.close()
    return result != 0, f"Port {port} is {'available' if result != 0 else 'in use'}"

def main():
    parser = argparse.ArgumentParser(description="King Phisher Health Check")
    parser.add_argument("--port", type=int, default=8080, help="Web server port")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    db_path = os.path.expanduser("~/.king_phisher/king_phisher.db")
    
    checks = {
        "database": check_database(db_path),
        "config": check_config(),
        "directories": check_directories(),
        "port": check_port(args.port),
    }
    
    all_passing = all(status for status, _ in checks.values())
    
    if args.json:
        output = {
            "status": "healthy" if all_passing else "unhealthy",
            "timestamp": datetime.now().isoformat(),
            "checks": {name: {"status": status, "message": msg} for name, (status, msg) in checks.items()}
        }
        print(json.dumps(output, indent=2))
    else:
        print("=" * 50)
        print("🔍 KING PHISHER HEALTH CHECK")
        print("=" * 50)
        for name, (status, msg) in checks.items():
            symbol = "✅" if status else "❌"
            print(f"{symbol} {name.upper()}: {msg}")
        print("=" * 50)
        print(f"OVERALL: {'HEALTHY' if all_passing else 'UNHEALTHY'}")
    
    return 0 if all_passing else 1

if __name__ == "__main__":
    sys.exit(main())