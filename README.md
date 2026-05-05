# Tutti Car Scraper

A Selenium-based web scraper that collects car listing URLs from **tutti.ch** — Switzerland's largest classifieds marketplace. Handles Google login, cookie consent bypass, and paginated URL extraction across 100+ pages.

---

## Features

- **Anti-bot Bypass** — Disables `navigator.webdriver` fingerprint, removes automation flags
- **Google Login Flow** — Authenticates via Google account to avoid CAPTCHA friction
- **Cookie Consent Handler** — Automatically clicks "Keine Einwilligung" to dismiss consent popups
- **Paginated Scraping** — Crawls up to 100 pages of car listings in one run
- **Deduplication** — Uses a Python `set` to collect unique URLs only
- **CSV Export** — Saves all collected URLs to `car_urls.csv`
- **Tutti.ch Login** — Separate script for logging into your tutti.ch account directly

---

## Tech Stack

| Layer | Technology |
|---|---|
| Browser Automation | Selenium 4 |
| Browser | Chrome + ChromeDriver |
| Anti-detection | navigator.webdriver override |
| Output | CSV |
| Config | python-dotenv |

---

## Project Structure

```
tutti-car-scraper/
│
├── scrape_urls.py          # Main scraper — crawls 100 pages, saves car URLs to CSV
├── browse_listings.py      # Single-page browser — navigates to first car listing
├── login.py                # Tutti.ch direct login with iframe + slow-type support
│
├── output/                 # CSV output directory
│   └── car_urls.csv        # Collected car URLs (generated at runtime)
│
├── requirements.txt
├── .env.example            # Credentials template
├── .gitignore
├── LICENSE
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SyedWasifAli2136/tutti-car-scraper.git
cd tutti-car-scraper
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install ChromeDriver

Make sure ChromeDriver matches your installed Chrome version:
```bash
# Using webdriver-manager (auto-installs matching version)
pip install webdriver-manager
```

Or download manually from [chromedriver.chromium.org](https://chromedriver.chromium.org/downloads).

### 5. Set up credentials

```bash
cp .env.example .env
# Fill in your Google and/or tutti.ch credentials
```

---

## Usage

### Scrape car URLs (main script)

Crawls up to 100 pages of tutti.ch car listings and saves all unique URLs to CSV:

```bash
python scrape_urls.py
```

Output: `car_urls.csv` with one URL per row.

To change the number of pages, edit this line in `scrape_urls.py`:
```python
for page in range(1, 101):  # Change 101 to your desired page count
```

---

### Browse a single listing

Navigates to the car listings page and clicks the first listing — useful for testing:

```bash
python browse_listings.py
```

---

### Login to tutti.ch

Logs into your personal tutti.ch account (handles iframe detection and slow typing to avoid detection):

```bash
python login.py
```

> **Note:** This script requires manual intervention — you'll be prompted to click "Einloggen" in the dropdown before the script takes over the form.

---

## Scraping Flow

```
Google Login (via Google account)
        │
        ▼
Navigate to tutti.ch via Google Search
        │
        ▼
Dismiss "Keine Einwilligung" cookie popup
        │
        ▼
Loop pages 1–100:
  ├── GET /de/q/autos/...?page=N
  ├── Extract all a[href*="/vi/"] links
  ├── Filter to /fahrzeuge/autos/ URLs only
  └── Add to URL set (deduplication)
        │
        ▼
Save to car_urls.csv
```

---

## Output Format

`car_urls.csv`:
```
car_url
https://www.tutti.ch/de/vi/fahrzeuge/autos/bmw-3er/...
https://www.tutti.ch/de/vi/fahrzeuge/autos/mercedes-c-klasse/...
...
```

---

## Legal Note

This scraper is for educational and research purposes. Always review tutti.ch's [Terms of Service](https://www.tutti.ch/de/hilfe/allgemeine-geschaeftsbedingungen) and `robots.txt` before scraping. Use responsibly with appropriate delays between requests.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built by [Syed Wasif Ali](https://github.com/SyedWasifAli2136) · AI Engineer*
