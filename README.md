# 🏏 Cricbuzz Live Score Extraction Bot using Playwright

## 📌 Project Overview

This project automates the extraction of live cricket scores from the [Cricbuzz](https://www.cricbuzz.com/) website using **Python and Playwright**.

The automation launches a Chromium browser, navigates to Cricbuzz, waits for the required score element to load, extracts the match score, displays it in the terminal, captures a screenshot, and finally closes the browser.

### 🎯 Project Workflow

1. Launch the Chromium browser.
2. Navigate to the Cricbuzz website.
3. Wait for the required score element to load.
4. Extract the cricket score.
5. Display the extracted score in the terminal.
6. Capture a screenshot of the webpage.
7. Save the screenshot as `cribuzz_score_screenshot.png`.
8. Close the browser.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Playwright | Browser automation |
| Chromium | Browser used for automation |
| Datetime | Retrieve current date and time |

---

## 📦 Prerequisites

- Python 3.9 or above
- pip package manager
- VS Code or any Python IDE

---

## ⚙️ Installation and Setup

### Step 1: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 3: Install Playwright

```bash
pip install playwright
```

### Step 4: Install Chromium Browser

```bash
playwright install chromium
```

---

## 💻 Python Implementation

Create a Python file named:

`cribuzz_score_bot.py`

Add the following code:

```python
from playwright.sync_api import sync_playwright
from datetime import datetime

print("Starting the Playwright script...")
print(f"Current date and time: {datetime.now()}")

# Cribuzz score extract bot
# Workflow:
# Chromium browser --> Cricbuzz site --> Extract score
# --> Display score --> Screenshot --> Save screenshot
# --> Finally close the browser

with sync_playwright() as p:

    print("Launching the Chromium browser...")

    browser = p.chromium.launch(headless=False)
    # Set headless=True to run in the background

    page = browser.new_page()

    print("Navigating to the Cricbuzz website...")

    page.goto("https://www.cricbuzz.com/")

    print("Waiting for the score element to load...")

    page.wait_for_selector(
        "body > div.bg-cbLightGrayish.dark\\:bg-cbBkgDark.wb\\:max-w-5xl.wb\\:mx-auto.wb\\:mt-2.wb\\:mb-40.page-wrapper > div.w-full.mb-\\[5px\\].wb\\:block.hidden > div.w-full.text-white.bg-\\[\\#4a4a4a\\].text-xs.dark\\:bg-cbHdrBkgDark.flex.justify-between.items-center.h-10.relative > div.h-full.w-full.flex.items-center.justify-start > a:nth-child(1) > span"
    )

    # Adjust selector as needed

    print("Extracting the score...")

    score_element = page.query_selector(
        ".cb-col.cb-col-100.cb-ltst-wgt-hdr"
    )

    score_text = (
        score_element.inner_text()
        if score_element
        else "Score not found"
    )

    print(f"Current Score: {score_text}")

    print("Taking a screenshot of the score...")

    screenshot_path = "cribuzz_score_screenshot.png"

    page.screenshot(path=screenshot_path)

    print(f"Screenshot saved at: {screenshot_path}")

    print("Closing the browser...")

    browser.close()

print("Playwright script completed.")
```

---

## ▶️ How to Execute

Run the following command in your terminal:

```bash
python cribuzz_score_bot.py
```

The Chromium browser will open automatically, navigate to Cricbuzz, extract the score, and save a screenshot.

---

## 📸 Expected Output

### Terminal Output

```text
Starting the Playwright script...
Current date and time: 2026-12-01 ...
Launching the Chromium browser...
Navigating to the Cricbuzz website...
Waiting for the score element to load...
Extracting the score...
Current Score: [Extracted Cricket Score]
Taking a screenshot of the score...
Screenshot saved at: cribuzz_score_screenshot.png
Closing the browser...
Playwright script completed.
```

### Screenshot Output

The screenshot will be saved in the same directory as the Python script.

```text
cribuzz_score_screenshot.png
```

---

## 📁 Project Structure

```text
Cricket-Score-Bot/
│
├── venv/
│
├── cribuzz_score_bot.py
│
├── cribuzz_score_screenshot.png
│
└── README.md
```

---

## ⚠️ Important Notes

1. The CSS selectors used in this script are specific to Cricbuzz's current website structure.
2. Website changes may cause the selectors to stop working.
3. The script uses `headless=False`, which means the Chromium browser remains visible during execution.
4. Change `headless=False` to `headless=True` to run the automation in the background.
5. The screenshot captures the entire visible webpage, not just the extracted score.
6. The script depends on the website loading successfully and the selected elements being available.

---

## 🚀 Future Enhancements

- Extract scores from specific cricket matches.
- Extract batting and bowling statistics.
- Store match scores in an Excel or CSV file.
- Schedule automatic score extraction at regular intervals.
- Integrate an LLM to generate match summaries.
- Send automated cricket score updates through email or Telegram.

---

**Author:** Dinesh Kumar

**Project:** Python Browser Automation using Playwright

**Category:** Web Scraping | Browser Automation | Python
