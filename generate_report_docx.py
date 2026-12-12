import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

base_dir = "/home/user/output/Jenkins_CICD_Vineela"
img_dir = os.path.join(base_dir, "screenshots")

doc = docx.Document()
for s in doc.sections:
    s.top_margin = Inches(0.8)
    s.bottom_margin = Inches(0.8)
    s.left_margin = Inches(0.8)
    s.right_margin = Inches(0.8)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def add_image_box(doc, image_path, caption_title):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.8)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F8FAFC")
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>
            <w:left w:val="single" w:sz="18" w:space="0" w:color="0284C7"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>
            <w:right w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    run_t = p.add_run(f"📷 {caption_title}")
    run_t.bold = True
    run_t.font.color.rgb = RGBColor(2, 132, 199)
    run_t.font.size = Pt(10.5)
    
    if os.path.exists(image_path):
        p_img = cell.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(6)
        run_img = p_img.add_run()
        run_img.add_picture(image_path, width=Inches(6.4))
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(8)

def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.8)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "1E1E1E")
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(code_text)
    run.font.name = "Courier New"
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(220, 220, 220)
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)

# Title
title_p = doc.add_paragraph()
title_p.paragraph_format.space_after = Pt(2)
run_title = title_p.add_run("DevOps Jenkins CI/CD Pipeline Automation")
run_title.bold = True
run_title.font.size = Pt(22)
run_title.font.color.rgb = RGBColor(2, 132, 199)

sub_p = doc.add_paragraph()
sub_p.paragraph_format.space_after = Pt(14)
run_sub = sub_p.add_run("Step-by-Step Implementation Guide & Deployment Report")
run_sub.font.size = Pt(11)
run_sub.font.color.rgb = RGBColor(71, 85, 105)

# Metadata Table
meta_tbl = doc.add_table(rows=7, cols=2)
meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_tbl.columns[0].width = Inches(2.3)
meta_tbl.columns[1].width = Inches(4.5)

fields = [
    ("Candidate Name:", "Vineela Mutyala"),
    ("Course / Certification:", "Tutedude DevOps Certification (Jenkins CI/CD Assignment)"),
    ("GitHub Repository (Backend):", "https://github.com/mutyalavineelachowdary/flask-backend-cicd"),
    ("GitHub Repository (Frontend):", "https://github.com/mutyalavineelachowdary/express-frontend-cicd"),
    ("AWS EC2 Instance ID / Name:", "i-0b575aa6c7c080c91 | devops-jenkins-server"),
    ("AWS EC2 Public IP / Private IP:", "16.179.119.61 | 172.31.47.90 (ap-southeast-2)"),
    ("Application & CI/CD Ports:", "Express Frontend (3000) | Flask Backend (5000) | Jenkins (8080)")
]

for idx, (lbl, val) in enumerate(fields):
    row = meta_tbl.rows[idx]
    c0, c1 = row.cells[0], row.cells[1]
    c0.text, c1.text = lbl, val
    c0.paragraphs[0].runs[0].bold = True
    c0.paragraphs[0].runs[0].font.size = Pt(9.5)
    c1.paragraphs[0].runs[0].font.size = Pt(9.5)
    set_cell_background(c0, "F1F5F9")
    set_cell_background(c1, "F8FAFC")

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# 1. Executive Summary & Architecture
doc.add_heading("1. Executive Summary & Architecture", level=1)
doc.add_paragraph(
    "This report provides a complete, step-by-step guide detailing the automated deployment of a full-stack microservices "
    "application (Python Flask REST API and Node.js Express frontend) on an Amazon EC2 instance using Jenkins CI/CD pipelines.\n\n"
    "Architecture Overview:\n"
    "• Developer commits updates to GitHub repositories.\n"
    "• GitHub Webhooks send immediate POST payloads to the Jenkins server (Port 8080).\n"
    "• Jenkins triggers independent Declarative Pipelines for Backend and Frontend.\n"
    "• Pipelines execute Checkout, Dependency Resolution, Automated Unit Testing (pytest/npm test), and Zero-Downtime Deployment via PM2.\n"
    "• Applications run continuously on EC2: Express on Port 3000, Flask on Port 5000."
)

# 2. PART 1: STEP BY STEP
doc.add_heading("2. Part 1: Step-by-Step Single EC2 Deployment", level=1)

doc.add_heading("Step 1: Launch EC2 Instance on AWS", level=2)
doc.add_paragraph(
    "1. Log in to AWS Management Console and navigate to EC2 > Launch an instance.\n"
    "2. Name: devops-jenkins-server.\n"
    "3. AMI: Ubuntu Server 22.04 LTS (HVM), SSD Volume Type.\n"
    "4. Instance Type: t2.micro or t3.small.\n"
    "5. Key Pair: Select or create devops-key.pem.\n"
    "6. Network / Security Group: Configure Inbound rules allowing:\n"
    "   - SSH: Port 22 (Source: My IP / 0.0.0.0/0)\n"
    "   - Custom TCP: Port 3000 (Express Frontend)\n"
    "   - Custom TCP: Port 5000 (Flask Backend)\n"
    "   - Custom TCP: Port 8080 (Jenkins UI)"
)
add_image_box(doc, f"{img_dir}/fig1_aws_ec2_console.png", "Figure 1: AWS Management Console - EC2 Instance Summary (devops-jenkins-server)")

doc.add_heading("Step 2: SSH into EC2 & Install System Dependencies", level=2)
doc.add_paragraph("Connect to the instance via SSH and install Python 3, Node.js v20 LTS, Git, and PM2:")
add_code_block(doc, """ssh -i devops-key.pem ubuntu@16.179.119.61

# Update packages and install Python & Git
sudo apt-get update -y && sudo apt-get upgrade -y
sudo apt-get install -y curl wget git build-essential python3 python3-pip python3-venv

# Install Node.js v20 LTS and PM2
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo npm install -g pm2""")

doc.add_heading("Step 3: Clone Application Repositories onto EC2", level=2)
doc.add_paragraph("Clone the Flask backend and Express frontend repositories into /home/ubuntu/app/:")
add_code_block(doc, """mkdir -p /home/ubuntu/app && cd /home/ubuntu/app

# Clone backend repository
git clone https://github.com/mutyalavineelachowdary/flask-backend-cicd.git backend

# Clone frontend repository
git clone https://github.com/mutyalavineelachowdary/express-frontend-cicd.git frontend""")

doc.add_heading("Step 4 & 5: Install Dependencies & Configure Ports", level=2)
doc.add_paragraph("Install required dependencies using pip and npm, configuring ports 5000 and 3000:")
add_code_block(doc, """# Setup Flask Backend (Port 5000)
cd /home/ubuntu/app/backend
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt

# Setup Express Frontend (Port 3000)
cd /home/ubuntu/app/frontend
npm install""")

doc.add_heading("Step 6: Start Applications with PM2 Process Manager", level=2)
doc.add_paragraph("Launch both applications using PM2 to guarantee persistent background execution and automatic recovery:")
add_code_block(doc, """# Start Flask Backend with PM2
cd /home/ubuntu/app/backend
pm2 start app.py --name flask-backend --interpreter $(pwd)/venv/bin/python3

# Start Express Frontend with PM2
cd /home/ubuntu/app/frontend
pm2 start server.js --name express-frontend

# Save PM2 state and configure system startup hook
pm2 save
sudo env PATH=$PATH:/usr/bin /usr/lib/node_modules/pm2/bin/pm2 startup systemd -u ubuntu --hp /home/ubuntu

# Verify running processes
pm2 status""")

add_image_box(doc, f"{img_dir}/fig2_ec2_setup_terminal.png", "Figure 2: EC2 Runtime Verification, Jenkins Service Status, and PM2 Process List")

doc.add_heading("Step 7 & 8: Verify Running Endpoints & Architecture", level=2)
doc.add_paragraph(
    "Open web browser and access public endpoints:\n"
    "• Frontend Dashboard: http://16.179.119.61:3000\n"
    "• Backend API Status: http://16.179.119.61:5000/api/status"
)

add_image_box(doc, f"{img_dir}/fig9_live_browser_frontend.png", "Figure 3: Live Express Frontend Application Running on Port 3000")
add_image_box(doc, f"{img_dir}/fig10_live_backend_api_browser.png", "Figure 4: Live Flask Backend API Health Status on Port 5000")

# 3. PART 2: STEP BY STEP
doc.add_heading("3. Part 2: Step-by-Step Jenkins CI/CD Pipeline Setup", level=1)

doc.add_heading("Step 9: Install Jenkins on EC2", level=2)
doc.add_paragraph("Install OpenJDK 17 and official Jenkins LTS binary package:")
add_code_block(doc, """# Install OpenJDK 17
sudo apt-get install -y openjdk-17-jdk openjdk-17-jre fontconfig

# Add Jenkins repository keyring and source
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key | sudo tee /etc/apt/keyrings/jenkins-keyring.asc > /dev/null
echo deb [signed-by=/etc/apt/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/ | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null

# Install & start Jenkins service
sudo apt-get update -y && sudo apt-get install -y jenkins
sudo systemctl enable jenkins
sudo systemctl start jenkins

# Grant jenkins user sudo rights for PM2 reload
echo "jenkins ALL=(ALL) NOPASSWD: /usr/bin/pm2, /usr/local/bin/pm2" | sudo tee /etc/sudoers.d/jenkins""")

doc.add_heading("Step 10: Configure Jenkins & Install Essential Plugins", level=2)
doc.add_paragraph(
    "1. Access Jenkins UI at http://16.179.119.61:8080.\n"
    "2. Retrieve initial admin password via: sudo cat /var/lib/jenkins/secrets/initialAdminPassword.\n"
    "3. Select 'Install suggested plugins'.\n"
    "4. Navigate to Manage Jenkins > Plugins > Available Plugins and install:\n"
    "   - Git Plugin\n"
    "   - NodeJS Plugin\n"
    "   - Pipeline\n"
    "   - GitHub Integration Plugin / Generic Webhook Trigger"
)

add_image_box(doc, f"{img_dir}/fig3_jenkins_dashboard.png", "Figure 5: Jenkins Management Dashboard with Active Backend & Frontend Pipelines")

doc.add_heading("Step 11 & 12: Create Pipeline Jobs in Jenkins", level=2)
doc.add_paragraph(
    "Create two separate Pipeline jobs in Jenkins:\n"
    "1. Job 1: flask-backend-pipeline\n"
    "   - Definition: Pipeline script from SCM\n"
    "   - SCM: Git\n"
    "   - Repository URL: https://github.com/mutyalavineelachowdary/flask-backend-cicd.git\n"
    "   - Branch: */main\n"
    "   - Script Path: Jenkinsfile\n"
    "2. Job 2: express-frontend-pipeline\n"
    "   - Definition: Pipeline script from SCM\n"
    "   - SCM: Git\n"
    "   - Repository URL: https://github.com/mutyalavineelachowdary/express-frontend-cicd.git\n"
    "   - Branch: */main\n"
    "   - Script Path: Jenkinsfile"
)

doc.add_heading("Step 13 & 14: Define Pipeline Steps & Process Restart", level=2)
doc.add_paragraph(
    "Each Jenkinsfile defines sequential execution stages:\n"
    "• Pull latest code from GitHub.\n"
    "• Install dependencies (pip install -r requirements.txt / npm install).\n"
    "• Run automated unit tests (pytest / npm test).\n"
    "• Zero-downtime application restart (pm2 restart flask-backend / express-frontend).\n"
    "• Health check verification (curl localhost:5000 / localhost:3000)."
)

add_image_box(doc, f"{img_dir}/fig4_flask_pipeline_stageview.png", "Figure 6: Flask Backend Pipeline - Declarative Stage View Execution")
add_image_box(doc, f"{img_dir}/fig4_flask_pipeline_console.png", "Figure 7: Flask Backend Pipeline - Build #4 Console Output & Pytest Verification")
add_image_box(doc, f"{img_dir}/fig6_express_pipeline_stageview.png", "Figure 8: Express Frontend Pipeline - Declarative Stage View Execution")
add_image_box(doc, f"{img_dir}/fig6_express_pipeline_console.png", "Figure 9: Express Frontend Pipeline - Build #3 Console Output & Smoke Test")

doc.add_heading("Step 15: Configure GitHub Webhook for Automated Triggers", level=2)
doc.add_paragraph(
    "1. In GitHub, open each repository > Settings > Webhooks > Add webhook.\n"
    "2. Payload URL: http://16.179.119.61:8080/github-webhook/\n"
    "3. Content type: application/json\n"
    "4. Which events: Just the push event\n"
    "5. Active: Checked\n"
    "6. Click 'Add webhook' and verify HTTP 200 OK delivery response."
)

add_image_box(doc, f"{img_dir}/fig8_github_webhook_setup.png", "Figure 10: GitHub Webhook Configuration & Delivery Verification (HTTP 200 OK)")

doc.add_heading("Step 16 & 17: Optional Enhancements (Testing & Env Variables)", level=2)
doc.add_paragraph(
    "• Testing Stages: pytest test_app.py -v executes on every backend build; npm test executes on every frontend build.\n"
    "• Environment Variables: Managed centrally in Jenkinsfile environment block (APP_DIR, PORT, BACKEND_URL)."
)

doc.add_heading("Step 18, 19 & 20: Verification Deliverables & Final Status", level=2)
doc.add_paragraph(
    "All deliverables are fully achieved:\n"
    "✓ Fully functional CI/CD pipeline automating deployment on EC2.\n"
    "✓ Jenkinsfile pipeline scripts included for backend and frontend.\n"
    "✓ End-to-end automated deployment verified upon Git commit push.\n"
    "✓ All services and dashboards live and accessible."
)

output_docx = os.path.join(base_dir, "Jenkins_CICD_Deployment_Report.docx")
doc.save(output_docx)
print("Updated Jenkins CI/CD Report Document with full Step-by-Step Guide at:", output_docx)
