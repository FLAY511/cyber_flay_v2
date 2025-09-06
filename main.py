#!/usr/bin/env python3
from modules import subdomain_enum, email_breach, whois_lookup, report_generator
from modules.osint import gmail_breach_checker, batch_email_breach, ip_lookup, dns_tools, asn_lookup, shodan_search, github_leak

def menu():
    print("FLAY eWallet v2 - Menu")
    print("1) Subdomain enumeration")
    print("2) Email breach check (single)")
    print("3) Email breach check (batch)")
    print("4) WHOIS lookup")
    print("5) Gmail Breach Check")
    print("6) IP Info Lookup")
    print("7) DNS Tools")
    print("8) ASN Lookup")
    print("9) Shodan Search")
    print("10) Github Leak Finder")
    print("0) Exit")
    choice = input("Pilih: ").strip()
    if choice == "1":
        domain = input("Domain target: ")
        subdomain_enum.find_subdomains(domain)
    elif choice == "2":
        email = input("Email: ")
        email_breach.check_email(email)
    elif choice == "3":
        path = input("File berisi daftar email: ")
        batch_email_breach.run(path)
    elif choice == "4":
        domain = input("Domain: ")
        whois_lookup.lookup(domain)
    elif choice == "5":
        email = input("Gmail: ")
        gmail_breach_checker.check_gmail(email)
    elif choice == "6":
        ip = input("IP: ")
        ip_lookup.ip_info(ip)
    elif choice == "7":
        dns_tools.run()
    elif choice == "8":
        org = input("Organisasi/ASN: ")
        asn_lookup.lookup(org)
    elif choice == "9":
        shodan_search.run()
    elif choice == "10":
        github_leak.run()
    else:
        print("Keluar.")

if __name__ == "__main__":
    menu()
