#!/usr/bin/env python3
"""Take screenshots of the CXAS Evaluations Dashboard using Playwright CLI backend."""

from playwright.sync_api import sync_playwright
import time
import os

def take_screenshots():
    output_dir = "screenshots"
    os.makedirs(output_dir, exist_ok=True)
    
    with sync_playwright() as p:
        # Use chromium (should be installed globally)
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=2  # High quality for README
        )
        page = context.new_page()
        
        # Navigate to the running dashboard
        print("Navigating to http://localhost:5000 ...")
        page.goto("http://localhost:5000", wait_until="networkidle", timeout=30000)
        time.sleep(2)  # Wait for JS to render charts
        
        # 1. Full homepage screenshot
        page.screenshot(path=f"{output_dir}/01-dashboard-overview.png", full_page=True)
        print("Saved: 01-dashboard-overview.png")
        
        # 2. Scroll to metrics section and screenshot
        page.evaluate("window.scrollTo(0, 300)")
        time.sleep(1)
        page.screenshot(path=f"{output_dir}/02-metrics-section.png", full_page=False)
        print("Saved: 02-metrics-section.png")
        
        # 3. Scroll to recent runs table
        page.evaluate("window.scrollTo(0, 800)")
        time.sleep(1)
        page.screenshot(path=f"{output_dir}/03-recent-runs.png", full_page=False)
        print("Saved: 03-recent-runs.png")
        
        # 4. Try to click on a different nav item if possible (Datasets)
        try:
            page.click("text=Datasets", timeout=3000)
            time.sleep(2)
            page.screenshot(path=f"{output_dir}/04-datasets-view.png", full_page=True)
            print("Saved: 04-datasets-view.png")
        except:
            print("Could not click Datasets (may be JS only)")
        
        browser.close()
        print("\nAll screenshots captured successfully!")

if __name__ == "__main__":
    take_screenshots()
