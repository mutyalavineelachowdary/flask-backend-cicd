# Jenkins CI/CD Pipeline Automation — Flask & Express Microservices

### Candidate Information
- **Candidate Name:** Vineela Mutyala
- **Course / Certification:** Tutedude DevOps Certification (Jenkins CI/CD Pipeline Assignment)
- **GitHub Repository (Backend):** [https://github.com/mutyalavineelachowdary/flask-backend-cicd](https://github.com/mutyalavineelachowdary/flask-backend-cicd)
- **GitHub Repository (Frontend):** [https://github.com/mutyalavineelachowdary/express-frontend-cicd](https://github.com/mutyalavineelachowdary/express-frontend-cicd)
- **AWS EC2 Public IP:** `16.178.120.200`
- **Application Ports:**
  - Express Frontend: `http://16.178.120.200:3000`
  - Flask Backend API: `http://16.178.120.200:5000`
  - Jenkins Automation Server: `http://16.178.120.200:8080`

---

## 📌 Project Architecture

```
[ Developer Push ] 
        │
        ▼ (Git Push to main branch)
[ GitHub Repositories ] 
        │
        ▼ (GitHub Webhook payload /github-webhook/)
[ Jenkins Automation Server (Port 8080) ]
        ├── Job: flask-backend-pipeline (Polls & builds backend)
        └── Job: express-frontend-pipeline (Polls & builds frontend)
        │
        ▼ (Automated Stages: Checkout -> Dependencies -> Unit Tests -> PM2 Deploy -> Health Check)
[ AWS EC2 Single Instance (Ubuntu 22.04 LTS) ]
        ├── PM2 Process: flask-backend (Python 3.10 Virtualenv on Port 5000)
        └── PM2 Process: express-frontend (Node.js Express Server on Port 3000)
```

---

## 🚀 Part 1: Deploy Flask and Express on a Single EC2 Instance

### 1. System Runtime & Package Installation
```bash
sudo apt-get update -y && sudo apt-get upgrade -y
sudo apt-get install -y curl wget git build-essential python3 python3-pip python3-venv openjdk-17-jdk

# Install Node.js v20 LTS and PM2
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo npm install -g pm2
```

### 2. Configure and Start Microservices with PM2
```bash
# Clone backend & start with PM2
cd /home/ubuntu/app/backend
python3 -m venv venv && . venv/bin/activate
pip install -r requirements.txt
pm2 start app.py --name flask-backend --interpreter $(pwd)/venv/bin/python3

# Clone frontend & start with PM2
cd /home/ubuntu/app/frontend
npm install
pm2 start server.js --name express-frontend

# Persist PM2 across reboots
pm2 save
sudo env PATH=$PATH:/usr/bin /usr/lib/node_modules/pm2/bin/pm2 startup systemd -u ubuntu --hp /home/ubuntu
```

---

## 🛠️ Part 2: Implement CI/CD Pipeline Using Jenkins

### 1. Install & Configure Jenkins
```bash
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key | sudo tee /etc/apt/keyrings/jenkins-keyring.asc > /dev/null
echo deb [signed-by=/etc/apt/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/ | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null
sudo apt-get update -y && sudo apt-get install -y jenkins
sudo systemctl enable jenkins && sudo systemctl start jenkins

# Enable passwordless sudo for PM2 restarts
echo "jenkins ALL=(ALL) NOPASSWD: /usr/bin/pm2, /usr/local/bin/pm2" | sudo tee /etc/sudoers.d/jenkins
```

### 2. Jenkinsfile Definitions

#### Backend Declarative Pipeline (`backend/Jenkinsfile`):
- **Checkout Code:** Fetches latest commits from Git repository.
- **Environment Setup:** Creates Python virtualenv and installs packages via `pip install -r requirements.txt`.
- **Run Unit Tests:** Executes test cases using `pytest test_app.py -v`.
- **Deploy to Production:** Syncs files and restarts the Flask API using `pm2 restart flask-backend`.
- **Health Check & Verification:** Verifies API health using `curl -s -f http://localhost:5000/api/status`.

#### Frontend Declarative Pipeline (`frontend/Jenkinsfile`):
- **Checkout Code:** Fetches latest frontend code.
- **Install Dependencies:** Installs production packages via `npm install --production`.
- **Run Frontend Tests:** Runs smoke and unit tests via `npm test`.
- **Deploy with PM2:** Updates code and restarts Express via `pm2 restart express-frontend`.
- **Health Verification:** Checks endpoint using `curl -s -f http://localhost:3000/health`.

### 3. GitHub Webhook Integration
- **Payload URL:** `http://16.178.120.200:8080/github-webhook/`
- **Content type:** `application/json`
- **Events:** `Just the push event`
- Every `git push` automatically triggers the corresponding Jenkins pipeline with real-time feedback.

---

## 📊 Verification Evidence & Screenshots Included

- **Figure 1:** EC2 Runtime Verification, Jenkins Service Status, and PM2 Process List
- **Figure 2:** Live Express Frontend Application Running on Port 3000
- **Figure 3:** Live Flask Backend API Health Status on Port 5000
- **Figure 4:** Jenkins Management Dashboard with Active Backend & Frontend Pipelines
- **Figure 5:** Flask Backend Pipeline - Declarative Stage View Execution
- **Figure 6:** Flask Backend Pipeline - Build #4 Console Output & Pytest Verification
- **Figure 7:** Express Frontend Pipeline - Declarative Stage View Execution
- **Figure 8:** Express Frontend Pipeline - Build #3 Console Output & Smoke Test
- **Figure 9:** GitHub Webhook Configuration & Delivery Verification (HTTP 200 OK)
