#!/bin/bash
set -e

echo "=== Updating System and Installing Base Packages ==="
sudo apt-get update -y
sudo apt-get upgrade -y
sudo apt-get install -y curl wget git build-essential python3 python3-pip python3-venv

echo "=== Installing Node.js v20 LTS ==="
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

echo "=== Installing PM2 Process Manager Globally ==="
sudo npm install -g pm2

echo "=== Verifying Installations ==="
python3 --version
pip3 --version
node -v
npm -v
pm2 -v
echo "=== Base Dependencies Installed Successfully! ==="
