<div align="center">

# 🛡️ SolidGuard

### Smart Contract Vulnerability Detection System

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3-black?logo=flask)](https://flask.palletsprojects.com)
[![Slither](https://img.shields.io/badge/Slither-0.10-orange)](https://github.com/crytic/slither)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**SolidGuard** analyzes Solidity smart contracts for security vulnerabilities using [Slither](https://github.com/crytic/slither), provides AI-powered fix suggestions, and generates detailed PDF reports — all from a clean web interface.

![SolidGuard Screenshot](docs/screenshot.png)

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 **Static Analysis** | Powered by Slither — detects reentrancy, integer overflow, access control issues, and more |
| 💡 **AI Fix Suggestions** | Inline fix recommendations via CodeEx API |
| 📊 **Severity Dashboard** | Visual breakdown of High / Medium / Low / Info findings |
| 🔎 **Live Search** | Filter vulnerabilities instantly by name, severity, or file |
| 🖥️ **Code Viewer** | Highlighted Solidity snippets with line numbers |
| 📄 **PDF Reports** | Downloadable vulnerability reports via WeasyPrint |
| 🐳 **Docker Ready** | One-command deployment with Docker Compose |
| 🔒 **Secure by Default** | Non-root container user, env-based secrets |

---

## 📁 Project Structure

```
solidguard/
├── app/
│   ├── __init__.py
│   ├── main.py               # Flask routes & analysis logic
│   ├── fixes.py              # CodeEx AI fix integration
│   ├── templates/
│   │   ├── index.html        # Upload page
│   │   ├── result.html       # Results dashboard
│   │   ├── pdf_template.html # PDF report template
│   │   └── pdf_templates.html
│   └── static/
│       ├── css/
│       │   ├── index-style.css
│       │   └── style.css
│       └── js/
│           ├── script.js     # Drag-and-drop file upload
│           ├── filter.js     # Live vulnerability filter
│           ├── fix.js        # Fetch AI fix suggestions
│           └── summary.js    # Severity summary widget
├── uploads/                  # Uploaded .sol files (git-ignored)
├── run.py                    # Application entry point
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

## 🚀 Quick Start

### Option A — Docker (Recommended)

> Requires: [Docker](https://docs.docker.com/get-docker/) + [Docker Compose](https://docs.docker.com/compose/install/)

```bash
# 1. Clone the repository
git clone https://github.com/your-username/solidguard.git
cd solidguard

# 2. Set up environment variables
cp .env.example .env
# Edit .env and add your CODEEX_API_KEY

# 3. Build and launch
docker compose up --build

# 4. Open your browser
# http://localhost:5000
```

To stop the container:
```bash
docker compose down
```

---

### Option B — Local Setup

> Requires: Python 3.11+, Node.js (for Slither deps), solc

#### 1. Clone & enter the project

```bash
git clone https://github.com/your-username/solidguard.git
cd solidguard
```

#### 2. Create a virtual environment

```bash
python -m venv venv

# Activate (Linux / macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Install solc (Solidity compiler)

**Linux / macOS:**
```bash
# Using solc-select (recommended)
pip install solc-select
solc-select install 0.8.20
solc-select use 0.8.20
```

**Windows:**
Download the binary from https://github.com/ethereum/solc-bin and add it to your PATH.

#### 5. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env`:
```env
CODEEX_API_KEY=your_codeex_api_key_here
SECRET_KEY=your_random_secret_key
UPLOAD_FOLDER=uploads
```

#### 6. Run the application

```bash
python run.py
```

Visit **http://localhost:5000**

---

## ⚙️ Configuration

All configuration lives in the `.env` file (never commit this to git).

| Variable | Required | Description |
|---|---|---|
| `CODEEX_API_KEY` | ✅ Yes | API key for AI fix suggestions ([get one](https://codeex.dev)) |
| `SECRET_KEY` | ✅ Yes | Flask session secret (any random string) |
| `UPLOAD_FOLDER` | No | Directory to store uploaded `.sol` files (default: `uploads`) |

---

## 🔍 Supported Vulnerability Detectors

SolidGuard maps Slither's detector IDs to human-readable findings:

| Detector | Severity | Description |
|---|---|---|
| `reentrancy-eth` | 🔴 High | Reentrancy via Ether transfers |
| `reentrancy-unlimited-gas` | 🔴 High | Reentrancy with unlimited gas |
| `uninitialized-state-variable` | 🔴 High | Uninitialized state variables |
| `unrestricted-write` | 🔴 High | Unauthorized state modification |
| `integer-overflow` | 🔴 High | Arithmetic overflow/underflow |
| `access-control` | 🔴 High | Missing access control |
| `denial-of-service` | 🔴 High | DoS attack vectors |
| `calls-loop` | 🟡 Medium | External calls inside loops |
| `block-timestamp-manipulation` | 🟡 Medium | Timestamp dependency |
| `missing-events` | 🟢 Low | Missing event emissions |
| `low-level-calls` | 🟢 Low | Unsafe low-level calls |
| `solc-version` | ℹ️ Info | Compiler version issues |
| `external-function` | ℹ️ Info | Function visibility optimization |

---

## 🐳 Docker Details

### Build only
```bash
docker build -t solidguard .
```

### Run with custom port
```bash
docker run -p 8080:5000 --env-file .env solidguard
```

### View logs
```bash
docker compose logs -f solidguard
```

### Rebuild after code changes
```bash
docker compose up --build --force-recreate
```

---

## 🛠️ Development

### Run in debug mode
```bash
FLASK_ENV=development python run.py
```

### Project dependencies explained

| Package | Purpose |
|---|---|
| `Flask` | Web framework |
| `slither-analyzer` | Smart contract static analysis engine |
| `weasyprint` | HTML → PDF report generation |
| `requests` | CodeEx API HTTP calls |
| `gunicorn` | Production WSGI server |
| `python-dotenv` | Load `.env` files |

---

## 📄 Generating PDF Reports

PDF download is available via the **Download Report** button on the results page. It uses WeasyPrint to render `pdf_template.html` server-side.

> **Note:** WeasyPrint requires system libraries (`libcairo2`, `libpango`). These are pre-installed in the Docker image. For local setup on Ubuntu/Debian:
> ```bash
> sudo apt-get install libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0
> ```

---

## 🔐 Security Notes

- **Never commit `.env`** — it contains your API key. It is in `.gitignore` by default.
- The Docker container runs as a **non-root user** (`appuser`) for safety.
- Uploaded files are stored locally in `uploads/` (also git-ignored).
- Only `.sol` files are accepted for upload.

---

## 🤝 Contributing

1. Fork this repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<div align="center">
Made with ❤️ for the Web3 security community
</div>
