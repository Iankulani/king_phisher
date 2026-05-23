# requirements_check.py
#!/usr/bin/env python3
"""
King Phisher - Requirements Checker
Checks all dependencies and provides installation commands
"""

import sys
import subprocess
import importlib
import platform

REQUIREMENTS = {
    'core': [
        ('requests', 'requests'),
        ('cryptography', 'cryptography'),
        ('colorama', 'colorama'),
        ('psutil', 'psutil'),
    ],
    'network': [
        ('scapy', 'scapy'),
        ('paramiko', 'paramiko'),
        ('whois', 'python-whois'),
    ],
    'bots': [
        ('discord', 'discord.py'),
        ('telethon', 'telethon'),
        ('slack_sdk', 'slack-sdk'),
        ('selenium', 'selenium'),
    ],
    'web': [
        ('flask', 'flask'),
        ('flask_cors', 'flask-cors'),
        ('qrcode', 'qrcode[pil]'),
        ('pyshorteners', 'pyshorteners'),
    ],
    'optional': [
        ('webdriver_manager', 'webdriver-manager'),
    ]
}

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    import_name = import_name or package_name
    try:
        importlib.import_module(import_name)
        return True, f"✅ {package_name}"
    except ImportError:
        return False, f"❌ {package_name}"

def get_install_commands():
    """Generate installation commands"""
    commands = []
    all_packages = []
    
    for category, packages in REQUIREMENTS.items():
        for pkg_name, install_name in packages:
            all_packages.append(install_name)
    
    commands.append("pip install " + " ".join(all_packages))
    commands.append("pip install --upgrade " + " ".join(all_packages))
    
    # Platform-specific
    if platform.system() == 'Linux':
        commands.append("sudo apt-get install nmap nikto -y")
    elif platform.system() == 'Darwin':  # macOS
        commands.append("brew install nmap nikto")
    elif platform.system() == 'Windows':
        commands.append("choco install nmap nikto -y")
    
    return commands

def main():
    print("=" * 60)
    print("🔍 King Phisher - Dependency Checker")
    print("=" * 60)
    
    # Python version check
    print(f"\n🐍 Python: {sys.version}")
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required!")
        sys.exit(1)
    
    results = {}
    
    for category, packages in REQUIREMENTS.items():
        print(f"\n📦 {category.upper()} DEPENDENCIES:")
        print("-" * 40)
        
        for pkg_name, install_name in packages:
            installed, msg = check_package(pkg_name, pkg_name)
            results[pkg_name] = installed
            print(f"  {msg}")
    
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    installed_count = sum(1 for v in results.values() if v)
    total_count = len(results)
    
    if installed_count == total_count:
        print("✅ All dependencies are installed!")
    else:
        print(f"⚠️  Missing {total_count - installed_count} dependencies")
        print("\n🔧 Installation commands:")
        for cmd in get_install_commands():
            print(f"  {cmd}")
    
    print("\n🎯 Ready to run: python king_phisher.py")
    return 0

if __name__ == "__main__":
    sys.exit(main())