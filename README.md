# 🛡️ Cyber Security Scanner

A beginner-friendly cybersecurity tool built using Python and Tkinter that checks website security headers.

---

 Features

- Website URL scanner
- HTTP status code check
- Security header analysis
- Detects missing security headers:
  - Content-Security-Policy
  - X-Frame-Options
  - X-XSS-Protection
  - Strict-Transport-Security
- Simple GUI interface

---

 How It Works

The tool sends an HTTP request to a website and checks response headers to identify missing security protections.

---

 Technologies Used

- Python
- Tkinter
- Requests library

---

 Installation

```bash id="t4k9pl"
pip install -r requirements.txt