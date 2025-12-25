#!/usr/bin/env python3
# =========================================================
# ThreatLens v1.0 FINAL
# Blue + Red Team Bridge Tool
#
# Made by: Chamathka Prabhashana
# License: MIT (Final Release – No Auto Updates)
# =========================================================

import os
import time
import hashlib

VERSION = "1.0 FINAL"
AUTHOR = "Chamathka Prabhashana"

def banner():
    os.system("clear")
    print("""
████████╗██╗  ██╗██████╗ ███████╗ █████╗ ████████╗██╗     ███████╗███╗   ██╗███████╗
╚══██╔══╝██║  ██║██╔══██╗██╔════╝██╔══██╗╚══██╔══╝██║     ██╔════╝████╗  ██║██╔════╝
   ██║   ███████║██████╔╝█████╗  ███████║   ██║   ██║     █████╗  ██╔██╗ ██║███████╗
   ██║   ██╔══██║██╔══██╗██╔══╝  ██╔══██║   ██║   ██║     ██╔══╝  ██║╚██╗██║╚════██║
   ██║   ██║  ██║██║  ██║███████╗██║  ██║   ██║   ███████╗███████╗██║ ╚████║███████║
   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝
    """)
    print(f"Version : {VERSION}")
    print(f"Author  : {AUTHOR}")
    print("Made by Chamathka Prabhashana")
    print("=" * 60)

def integrity_check():
    with open(__file__, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    banner()
    print("Integrity Hash:", integrity_check())
    print("\nThreatLens running successfully.\n")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
