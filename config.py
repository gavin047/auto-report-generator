import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# ============== REPORT CONFIGURATION ==============
REPORT_TITLE = "Automated Business Report"
COMPANY_NAME = "Your Company Name"
AUTHOR = "Automated Report System"
TODAY = datetime.now().strftime("%B %d, %Y")

# Folders
DATA_DIR = "data"
OUTPUT_DIR = "outputs/reports"
TEMPLATE_DIR = "templates"

# Make sure directories exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(TEMPLATE_DIR, exist_ok=True)

# Email settings (we'll use later)
EMAIL_ENABLED = False
