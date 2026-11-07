from playwright.sync_api import sync_playwright
from datetime import datetime

print("Starting the Playwright script...")
print(f"Current date and time: {datetime.now()}")

#Cribuzz score extract bot
#chromium browser --> Cribuzz site --> extract score -->2nd ODI . India tour of New Zealand 
# --> display score --> screenshot of the score --> save screenshot --> Finally close the browser

with sync_playwright() as p:
    print("Launching the Chromium browser...")
    browser = p.chromium.launch(headless=False)  # Set headless=True to run in the background
    page = browser.new_page()
    
    print("Navigating to the Cribuzz website...")
    page.goto("https://www.cricbuzz.com/cricket-match/live-scores")
    
    print("Waiting for the score element to load...")
    page.wait_for_selector("body > div > main > div > div.flex.w-full > div.w-full.wb\:w-\[67\%\].min-h-page.relative.wb\:bg-white > div.flex.flex-col.gap-3.wb\:mt-1.mt-3.wb\:w-full.wb\:px-5 > div > div > div:nth-child(1) > div > div > a > span")

    print("Extracting the score...")
    score_element = page.query_selector("body > div > main > div > div.flex.w-full > div.w-full.wb\:w-\[67\%\].min-h-page.relative.wb\:bg-white > div.flex.flex-col.gap-3.wb\:mt-1.mt-3.wb\:w-full.wb\:px-5 > div > div > div:nth-child(1) > div > div > a > div.flex.flex-col.gap-3.my-2 > div:nth-child(1)")

    score_text = score_element.inner_text() if score_element else "Score not found"
    
    print(f"Current Score: {score_text}")
    
    print("Taking a screenshot of the score...")
    screenshot_path = "cribuzz_score_screenshot.png"
    page.screenshot(path=screenshot_path)
    print(f"Screenshot saved at: {screenshot_path}")
    
    print("Closing the browser...")
    browser.close()
