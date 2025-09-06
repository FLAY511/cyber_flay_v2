#!/bin/bash
echo "[*] Installer untuk Termux / Linux"
pkg install -y python git curl wget
pip install -r requirements.txt
echo "[*] Instalasi selesai."
