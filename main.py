import os

from modules.password_audit import password_audit
from modules.email_header import email_header_analyzer
from modules.url_deobfuscator import url_deobfuscator
from modules.network_checker import network_checker
from modules.passphrase_generator import generate_passphrase

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def display_banner():

    print(r"""
██████╗ ███████╗██╗  ██╗ ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗
██╔══██╗██╔════╝╚██╗██╔╝██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
██║  ██║█████╗   ╚███╔╝ ██║  ███╗██║   ██║███████║██████╔╝██║  ██║
██║  ██║██╔══╝   ██╔██╗ ██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
██████╔╝███████╗██╔╝ ██╗╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝
""")

    print("            Guardian Tools for the Digital World")
    print(f"    Developed by Dexer データプレデター | @thedatapredator")
    print("=" * 70)

def menu():

    print("""
[1] Password Audit
[2] Email Header Analyzer
[3] URL Deobfuscator
[4] Network Interface Checker
[5] Secure Passphrase Generator

[0] Exit
""")

def pause():
    input("\nPress ENTER to return to DexGuard...")

def main():

    while True:

        clear()
        display_banner()
        menu()

        choice = input("DexGuard > ").strip()

        if choice in ("1"):
            clear()
            password_audit()
            pause()

        elif choice in ("2"):
            clear()
            email_header_analyzer()
            pause()

        elif choice in ("3"):
            clear()
            url_deobfuscator()
            pause()

        elif choice in ("4"):
            clear()
            network_checker()
            pause()

        elif choice in ("5"):
            clear()
            generate_passphrase()
            pause()

        elif choice in ("0"):
            clear()

            print("\nDexGuard")
            print("Guardian Tools for the Digital World")
            print("\nSession closed.\n")

            break

        else:
            print("\n[!] Invalid selection.")
            pause()

if __name__ == "__main__":
    main()
