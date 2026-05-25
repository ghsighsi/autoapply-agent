# 🤖 AutoApply Agent

**Automated job application bot** that searches **50+ job sources** — job boards, company career pages, and direct application portals — evaluates fit against your CV, fills out forms, and **waits for your approval** before submitting.

Built with [browser-use](https://github.com/browser-use/browser-use) + LangChain + Playwright.

```
python setup.py     # Interactive setup — 2 minutes
python agent.py     # Start applying across all sources
```

---

## 📋 Supported Sources (50+)

### 🔍 Job Boards
| Board | URL | Notes |
|-------|-----|-------|
| **AllJobs** | alljobs.co.il | 🇮🇱 Israel's #1 job site |
| **Drushim** | drushim.co.il | 🇮🇱 Israel #2 |
| **JobMaster** | jobmaster.co.il | 🇮🇱 Israel #3 |
| **Jobnet** | jobnet.co.il | 🇮🇱 Hebrew platform |
| **GotFriends** | gotfriends.co.il | 🇮🇱 Tech recruitment |
| **SQLink** | sqlink.com | 🇮🇱 Tech recruitment |
| **LinkedIn Jobs** | linkedin.com/jobs | 🌍 Global, Easy Apply |
| **Indeed Israel** | il.indeed.com | 🌍 Aggregator |
| **Glassdoor** | glassdoor.com | 🌍 With reviews |
| **Google Jobs** | google.com/jobs | 🌍 Aggregator |
| **Startup.Jobs** | startup.jobs | 🌍 Startups |

### 🏢 Big Tech (Israel R&D Centers)
Google · Microsoft · NVIDIA · Apple · Amazon/AWS · Meta · Intel · IBM · Oracle · Cisco · SAP

### 🇮🇱 Israeli Tech Companies
monday.com · Wix · Check Point · CyberArk · Palo Alto Networks · JFrog · SentinelOne · Snyk · Fiverr · Playtika · Moon Active · NICE · Amdocs · Mobileye · Lightricks · Payoneer · Taboola · Outbrain · Gett

### 🛡️ Defense & Aerospace
IAI (Israel Aerospace Industries) · Elbit Systems · Rafael

### 🏦 Finance & Insurance
Harel Group · Migdal · Clal · Bank Hapoalim · Bank Leumi

### 📡 Telecom
Bezeq · Cellcom · Partner

> **Enable/disable** any source in `job_boards.py` — just flip `"enabled": True/False`.

---

## 🚀 Quick Start

### 1. Install

```bash
git clone https://github.com/YOUR_USERNAME/autoapply-agent.git
cd autoapply-agent

python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows

pip install -r requirements.txt
playwright install chromium
```

### 2. Setup (interactive wizard)

```bash
python setup.py
```

### 3. Add your CV + Set API key

```bash
cp /path/to/your/resume.pdf ./my_profile/cv.pdf
export GOOGLE_API_KEY="your-key"       # Gemini (recommended)
# export ANTHROPIC_API_KEY="your-key"  # Claude (optional)
```

### 4. Run

```bash
# Close Chrome first, then:
python agent.py
```

---

## ⚙️ Source Selection

The `--sources` flag controls which sites to search:

```bash
# Search everything (all enabled sources)
python agent.py --sources all

# Only job board aggregators
python agent.py --sources boards

# Only direct company career pages
python agent.py --sources companies

# Filter by category
python agent.py --sources "Big Tech"
python agent.py --sources "Cybersecurity"
python agent.py --sources "Defense"
python agent.py --sources "Israeli Tech"
python agent.py --sources "Insurance"

# Specific sources by name
python agent.py --sources "monday.com, NVIDIA, LinkedIn Jobs"
python agent.py --sources "IAI, Elbit Systems, Rafael"
python agent.py --sources "AllJobs, Drushim, GotFriends"

# List all available sources
python agent.py --list-sources
```

---

## 🖥️ How It Works

```
                    ┌─────────────┐
                    │  Your CV    │
                    │  + Profile  │
                    └──────┬──────┘
                           │
                           ▼
┌──────────────────────────────────────────────┐
│           AI Agent (Gemini / Claude)         │
│                                              │
│  Reads your profile → Understands your fit   │
│  Compares each job → Decides match/skip      │
│  Fills forms → Crafts answers from CV        │
└──────────────────┬───────────────────────────┘
                   │
    ┌──────────────┼──────────────────┐
    ▼              ▼                  ▼
┌────────┐  ┌───────────┐  ┌──────────────┐
│LinkedIn│  │ AllJobs   │  │  NVIDIA      │
│Indeed  │  │ Drushim   │  │  monday.com  │
│Google  │  │ JobMaster │  │  IAI         │
│Startup │  │ GotFriend │  │  Check Point │
│Glassdoo│  │ SQLink    │  │  Wix, ...    │
└────┬───┘  └─────┬─────┘  └──────┬───────┘
     │            │               │
     └────────────┼───────────────┘
                  ▼
       ┌──────────────────┐
       │ ⚠ PAUSE          │
       │ "Submit? [Y/N]"  │
       │ YOUR DECISION    │
       └──────────────────┘
```

The agent processes sources **sequentially** — it finishes one site before moving to the next. You can interrupt with `Ctrl+C` and choose to skip to the next source or quit entirely.

---

## 📊 All CLI Options

| Flag | Default | Description |
|------|---------|-------------|
| `--sources` | `all` | Source selection (see above) |
| `--provider` | `gemini` | LLM: `gemini` or `claude` |
| `--keywords` | from setup | Search keywords |
| `--location` | from setup | Job location |
| `--max-jobs` | `10` | Max jobs **per source** |
| `--headless` | `False` | Run browser invisibly |
| `--chrome-dir` | from setup | Chrome User Data Directory |
| `--list-sources` | — | Show all sources and exit |

---

## 📁 Project Structure

```
autoapply-agent/
├── agent.py              # Main agent — multi-source runner
├── setup.py              # Interactive setup wizard
├── job_boards.py         # 📋 Registry of 50+ job sources
├── requirements.txt      # Python dependencies
├── my_profile/
│   ├── config.json       # Your settings (created by setup.py)
│   └── cv.pdf            # Your resume (you add this)
├── applications.csv      # Application log (auto-generated)
└── agent_log.txt         # Detailed log (auto-generated)
```

---

## 🔧 Customization

### Adding a New Source

Edit `job_boards.py` and add an entry:

```python
{
    "name": "My Company",
    "url": "https://mycompany.com/careers",
    "type": "company",     # or "board"
    "category": "Tech",
    "search_tip": "Click on Open Positions, then filter by location.",
    "enabled": True,
},
```

### Finding Your Chrome Profile Path

| OS | Path |
|----|------|
| **Windows** | `C:\Users\<YOU>\AppData\Local\Google\Chrome\User Data` |
| **macOS** | `/Users/<YOU>/Library/Application Support/Google/Chrome` |
| **Linux** | `/home/<YOU>/.config/google-chrome` |

Find yours: Chrome → `chrome://version/` → **Profile Path** → remove last folder.

---

## ⚠️ Disclaimer

This tool automates **your own** job applications using **your own** credentials. Use responsibly and in accordance with each platform's Terms of Service. The authors are not responsible for any account restrictions.

## 📄 License

MIT
