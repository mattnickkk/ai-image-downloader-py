# 🤖 Google ImageFX Automation

This Python script automates the generation and downloading of images via [Google ImageFX](https://labs.google/fx/it/tools/image-fx). It uses the `undetected_chromedriver` library to control the Brave browser while remaining undetected by anti-bot systems, automating the insertion of text prompts, waiting for generation, and automatically downloading the files.

## 🚀 Key Features

* **Anti-Bot Bypass:** Uses `undetected_chromedriver` to avoid being blocked by Google's automated systems.
* **Automatic Cookie Management:** Automatically detects and accepts the cookie banner if present.
* **Batch Processing:** Accepts a long string of prompts separated by semicolons (`;`) and processes them sequentially.
* **Error Handling & Retries:** Implements a retry system for loading DOM elements (such as handling *stale* generated images) and reloads the page in case of a critical failure to smoothly move on to the next prompt.
* **Persistent Profile:** Uses a real browser user profile, keeping your login sessions (Google Account) active.

## 📋 System Requirements

The script is currently pre-configured for a **macOS** environment using the **Brave** browser.

* **Operating System:** macOS (the script uses `Keys.COMMAND` for keyboard shortcuts and Mac-specific folder paths).
* **Browser:** Brave Browser installed in `/Applications/Brave Browser.app`.
* **Python:** 3.7 or higher.

## 🛠 Installation

**1. Clone the repository (or download the script):**

```bash
git clone https://github.com/your-username/repo-name.git
cd repo-name

```

**2. Install Python dependencies:**
It is highly recommended to use a virtual environment. The required libraries are Selenium and Undetected Chromedriver:

```bash
pip install selenium undetected-chromedriver

```

## ⚙️ Initial Setup

Before running the script, make sure to verify two key variables inside the source code:

1. **User Profile Path:** The script uses your personal user profile to maintain your Google login. Make sure the path in `percorso_profilo` is correct for your Mac user:
```python
percorso_profilo = "/Users/your_username/Library/Application Support/BraveSoftware/Brave-Browser"

```



```
   *Note: You must have already logged into Google ImageFX on Brave Browser before running the script.*

2. **The Prompts:**
   Modify the `tutta_la_stringa` variable by inserting your prompts separated by a semicolon (`;`).

## 💻 Usage

Make sure you have completely **closed all Brave Browser windows** (the driver cannot attach to the profile if the browser is already running normally).

Run the script from your terminal or directly from Visual Studio:
```bash
python script_name.py

```

The script will automatically:

1. Launch Brave.
2. Navigate to ImageFX.
3. Loop through each prompt, paste it into the text bar, and start the generation.
4. Simulate a "mouse-over" on the generated image to reveal the contextual menu.
5. Click the download button and wait 5 seconds for the download to complete.

## ⚠️ Limitations & Troubleshooting

* **XPath/CSS Selectors:** The script relies on precise selectors to find the search bar, buttons, and images. If Google ImageFX updates its user interface, the constants (`SELETTORE_...`) at the top of the file will need to be updated.
* **Timeouts:** The wait time for image generation is set to a maximum of 60 seconds (`WebDriverWait(driver, 60)`). If your connection is slow or Google's servers are overloaded, you may need to increase this value.
* **Driver Crashes:** If the script consistently fails on startup, check your Mac's Activity Monitor and ensure there are no "orphan" Brave processes running in the background.
