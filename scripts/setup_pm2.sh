#!/bin/bash
set -e

echo "=== Starting Applications with PM2 Process Manager ==="

# Backend
cd /home/ubuntu/Jenkins_CICD_Vineela/backend
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
pm2 start app.py --name flask-backend --interpreter $(pwd)/venv/bin/python3

# Frontend
cd /home/ubuntu/Jenkins_CICD_Vineela/frontend
npm install
pm2 start server.js --name express-frontend

echo "=== Saving PM2 Process List and Configuring Auto-Start on Boot ==="
pm2 save
sudo env PATH=$PATH:/usr/bin /usr/lib/node_modules/pm2/bin/pm2 startup systemd -u ubuntu --hp /home/ubuntu

echo "=== PM2 Status ==="
pm2 status
