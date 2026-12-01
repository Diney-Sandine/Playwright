# 🏏 Cricbuzz Live Score Extraction Bot using Playwright

## 📌 Project Overview

This project automates the extraction of live cricket scores from the [Cricbuzz](https://www.cricbuzz.com/) website using **Python and Playwright**.

The automation launches a Chromium browser, navigates to Cricbuzz, waits for the required score element to load, extracts the match score, displays it in the terminal, captures a screenshot, and finally closes the browser.

## 🎯 Project Workflow

1. Launch the Chromium browser.
2. Navigate to the Cricbuzz website.
3. Wait for the required score element to load.
4. Extract the cricket score.
5. Display the extracted score in the terminal.
6. Capture a screenshot of the webpage.
7. Save the screenshot as `cribuzz_score_screenshot.png`.
8. Close the browser.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Playwright | Browser automation |
| Chromium | Browser used for automation |
| Datetime | Retrieve current date and time |

## 📦 Prerequisites

- Python 3.9 or above
- pip package manager
- VS Code or any Python IDE

## ⚙️ Installation and Setup

### Step 1: Create a Virtual Environment

Create an isolated Python environment for the project.

### Step 2: Activate the Virtual Environment

Activate the newly created virtual environment before installing the required dependencies.

**Windows:** Use the virtual environment activation script.

**Mac/Linux:** Activate the environment using the appropriate shell command.

### Step 3: Install Playwright

Install the Playwright Python package using pip.

### Step 4: Install Chromium Browser

Install the Chromium browser required by Playwright.

## ▶️ How to Execute

1. Open the project folder in VS Code or your preferred Python IDE.
2. Activate the virtual environment.
3. Ensure Playwright and Chromium are installed.
4. Run the Python script.
5. Observe the Chromium browser opening and navigating to Cricbuzz.
6. Check the terminal for the extracted cricket score.
7. Verify the screenshot generated in the project directory.

## 📸 Expected Output

### Terminal Output

The terminal displays the following execution messages:

- Starting the Playwright script.
- Current date and time.
- Launching the Chromium browser.
- Navigating to the Cricbuzz website.
- Waiting for the score element to load.
- Extracting the score.
- Displaying the current cricket score.
- Taking a screenshot.
- Confirming the screenshot location.
- Closing the browser.
- Playwright script completed.

### Screenshot Output

The automation captures a screenshot of the Cricbuzz webpage.

**Screenshot filename:** `cribuzz_score_screenshot.png`

The screenshot is saved in the same directory from which the Python script is executed.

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

## ⚠️ Important Notes

1. The CSS selectors used in this project are specific to Cricbuzz's website structure.
2. Website layout changes may cause the selectors to stop working.
3. The browser is launched in visible mode (`headless=False`).
4. Headless mode can be enabled to execute the automation in the background.
5. The screenshot captures the entire visible webpage rather than only the extracted score.
6. Successful execution depends on internet connectivity and the availability of the targeted webpage elements.

## 🚀 Future Enhancements

- Extract scores from specific cricket matches.
- Extract batting and bowling statistics.
- Store match scores in Excel or CSV files.
- Schedule automatic score extraction at regular intervals.
- Integrate an LLM to generate match summaries.
- Send automated cricket score updates through email or Telegram.

## 👨‍💻 Project Information

| Field | Details |
|---|---|
| Project Name | Cricbuzz Live Score Extraction Bot |
| Author | Dinesh Kumar |
| Programming Language | Python |
| Automation Framework | Playwright |
| Browser | Chromium |
| Category | Web Scraping & Browser Automation |

---

**Skills Demonstrated:** Python Automation | Playwright | Browser Automation | Web Scraping | Data Extraction
