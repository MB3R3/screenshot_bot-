from playwright.sync_api import sync_playwright
from config import LOGIN_URL, USERNAME, PASSWORD, SUCCESS
# from pathlib import Path
import os
from datetime import datetime
from reportlab.pdfgen import canvas
  

os.makedirs("screenshots", exist_ok=True)
os.makedirs("reports", exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")                             
screenshot_path = f"screenshots/dashboard{timestamp}.png"


def login(page):
    page.goto(LOGIN_URL)
    page.fill("#username", USERNAME)
    page.fill("#password", PASSWORD)
    page.click("#submit")
    page.wait_for_url(SUCCESS)
    # page.screeenshot()
    page.wait_for_load_state("networkidle")
    page.screenshot(path=screenshot_path , full_page=True)



with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    login(page)
    # page.screenshot()

    page.wait_for_timeout(5000)
    browser.close()


report_path = f"reports/report_{timestamp}.pdf"
pdf = canvas.Canvas(report_path)


pdf.drawString(50, 800, "Automation Login Report")
pdf.drawString(50, 780, f"timestamp{timestamp}")
pdf.drawString(50, 760, "Status: Login Successful")

pdf.drawImage(screenshot_path, 50, 400, width=500, height=300)
pdf.save()
