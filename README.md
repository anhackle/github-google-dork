# 🔍 GitHub & Google Dorking Automation

A Python-based OSINT reconnaissance tool for penetration testers. Automates GitHub dorking and Google dorking to uncover exposed credentials, API keys, sensitive files, and misconfigured repositories during the recon phase of security assessments.

> ⚠️ **Legal Disclaimer**: This tool is intended for authorized penetration testing and security research only. Do not use against systems you do not have explicit permission to test.

---

## 🚀 Features

- **GitHub Dorking** — Automated search across GitHub using customizable payload lists and wildcard targets
- **Google Dorking** — Browser-based automation via Selenium to execute Google dork queries
- **Payload-driven** — Load your own dork payloads from file; supports comments (`#`) to skip lines
- **Auto screenshot** — Captures full-page screenshots of results for each payload/domain combination
- **Result export** — Saves matched URLs to structured output files per domain
- **TruffleHog-ready** — Outputs GitHub repo URLs in a format ready for secret scanning with TruffleHog

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3 |
| Browser Automation | Selenium + ChromeDriver |
| Search Target | GitHub Code Search, Google |
| Output | Screenshots (PNG) + text reports |

---

## 📁 Project Structure

```
github-google-dork/
├── github_dork.py          # GitHub dorking automation
├── search_engine.py        # Google dorking automation
├── github-dork-payloads    # Sample payload list
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/anhackle/github-google-dork.git
cd github-google-dork
pip install selenium
```

Make sure you have [ChromeDriver](https://chromedriver.chromium.org/downloads) installed and in your `PATH`.

---

## 📖 Usage

### GitHub Dorking

```bash
python3 github_dork.py -w wildcards.txt -p github-dork-payloads
```

**Arguments:**

| Flag | Description |
|------|-------------|
| `-w` | Path to wildcard/target domains file (one per line) |
| `-p` | Path to dork payloads file |

**Example `wildcards.txt`:**
```
target-company.com
target-company.io
```

**Example payload file:**
```
# Credentials
password
secret_key
api_key
DB_PASSWORD

# Config files
.env
config.yml
credentials.json
```

### Google Dorking

```bash
python3 search_engine.py
```

---

## 📂 Output

Results are saved in a `results/` directory organized by target domain:

```
results/
└── target-company.com/
    ├── target-company.com.github-dork    # URLs found per payload
    ├── api_key_1.png                     # Full-page screenshot (page 1)
    └── password_1.png
```

Each `.github-dork` file contains:
```
target-company.com  api_key
  + https://github.com/search?q=target-company.com+api_key&type=code
  - https://github.com/some-user/some-repo/blob/main/config.py
  - https://github.com/another-user/another-repo/blob/main/.env
```

These URLs can be fed directly into [TruffleHog](https://github.com/trufflesecurity/trufflehog) for secret scanning.

---

## 🔐 GitHub Authentication

The tool uses session cookies for authenticated GitHub searches (higher rate limits, more results). Update the `user_session` cookie value in `github_dork.py` with your own GitHub session token:

```python
driver.add_cookie({
    "name": "user_session",
    "domain": "github.com",
    "value": "YOUR_SESSION_TOKEN_HERE",
})
```

> Get your session token from browser DevTools → Application → Cookies → `github.com`.

---

## 🧪 Use Case in Pentesting

This tool is typically used during the **reconnaissance phase** of a penetration test:

1. Identify target domains/organization names
2. Run GitHub dorking to find leaked secrets in public repositories
3. Run Google dorking to find exposed panels, config files, or sensitive endpoints
4. Feed discovered GitHub URLs into TruffleHog for deep secret scanning
5. Document findings for the pentest report

---

## 📄 License

MIT © 2025 [@anhackle](https://github.com/anhackle)
