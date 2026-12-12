#!/bin/bash
set -e

echo "=== Installing OpenJDK 17 Runtime ==="
sudo apt-get update -y
sudo apt-get install -y fontconfig openjdk-17-jre openjdk-17-jdk

echo "=== Adding Jenkins Repository and Key ==="
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key | sudo tee \
  /etc/apt/keyrings/jenkins-keyring.asc > /dev/null

echo deb [signed-by=/etc/apt/keyrings/jenkins-keyring.asc] \
  https://pkg.jenkins.io/debian-stable binary/ | sudo tee \
  /etc/apt/sources.list.d/jenkins.list > /dev/null

echo "=== Installing Jenkins ==="
sudo apt-get update -y
sudo apt-get install -y jenkins

echo "=== Granting Jenkins User Sudo Permissions for PM2 Deployment ==="
echo "jenkins ALL=(ALL) NOPASSWD: /usr/bin/pm2, /usr/local/bin/pm2, /usr/bin/systemctl" | sudo tee /etc/sudoers.d/jenkins

echo "=== Starting & Enabling Jenkins Service ==="
sudo systemctl daemon-reload
sudo systemctl enable jenkins
sudo systemctl start jenkins

echo "=== Initial Admin Password ==="
sudo cat /var/lib/jenkins/secrets/initialAdminPassword || true
echo "=== Jenkins Installation Completed! Access on port 8080 ==="
