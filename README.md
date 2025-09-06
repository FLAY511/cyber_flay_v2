# FLAY eWallet v2 - Bug Hunting & OSINT Toolkit

Toolkit ini ditujukan untuk **bug bounty hunter** dan **OSINT investigator** yang bekerja secara etis.

## ⚡ Fitur Utama
### OSINT
1. Gmail Breach Checker (via HIBP API)
2. Batch Email Breach Checker
3. IP Info Lookup (ipinfo.io)
4. Reverse DNS Lookup
5. DNS Records Finder
6. ASN Lookup
7. Shodan Search (API key)
8. GitHub Leak Finder (stub)

### Bug Hunting
- Subdomain enumeration (crt.sh passive)
- WHOIS lookup
- Security report generator (Markdown)
- Bug bounty report templates (EN/ID)

## 📦 Cara Install di Termux
```bash
pkg install git python -y
git clone https://github.com/username/FLAY-ewallet.git
cd FLAY-ewallet
bash installer.sh
```

## 🚀 Cara Menjalankan
```bash
python3 main.py
```

Menu akan muncul, misalnya:
```
1) Subdomain enumeration
2) Email breach check (single)
3) Email breach check (batch)
4) WHOIS lookup
5) Gmail Breach Check
6) IP Info Lookup
7) DNS Tools
8) ASN Lookup
9) Shodan Search
10) Github Leak Finder
0) Exit
```

## 🔑 Contoh Penggunaan
- **Cek Gmail bocor**  
  Pilih menu `5` lalu masukkan email Gmail.  
  Pastikan sudah set API key:
  ```bash
  export HIBP_API_KEY=your_api_key
  ```

- **Batch email breach check**  
  Simpan daftar email di `emails.txt` lalu pilih menu `3`.

- **IP info lookup**  
  Masukkan IP publik → akan muncul info lokasi & ASN.

- **Shodan search**  
  Masukkan IP/domain target (butuh API key Shodan).
