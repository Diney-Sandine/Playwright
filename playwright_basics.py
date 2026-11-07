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
    page.goto("https://www.cricbuzz.com/")
    
    print("Waiting for the score element to load...")
    page.wait_for_selector("body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark.wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper > div.w-full.mb-\[5px\].wb\:block.hidden > div.w-full.text-white.bg-\[\#4a4a4a\].text-xs.dark\:bg-cbHdrBkgDark.flex.justify-between.items-center.h-10.relative > div.h-full.w-full.flex.items-center.justify-start > a:nth-child(1) > span")

    # Adjust selector as needed
    
    print("Extracting the score...")
    score_element = page.query_selector(".cb-col.cb-col-100.cb-ltst-wgt-hdr")
    score_text = score_element.inner_text() if score_element else "Score not found"
    
    print(f"Current Score: {score_text}")
    
    print("Taking a screenshot of the score...")
    screenshot_path = "cribuzz_score_screenshot.png"
    page.screenshot(path=screenshot_path)
    print(f"Screenshot saved at: {screenshot_path}")
    
    print("Closing the browser...")
    browser.close()
print("Playwright script completed.")


