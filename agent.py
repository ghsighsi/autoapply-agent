"""
AutoApply Agent — Automated Job Application Bot
================================================
An open-source agent that searches for jobs across 50+ sources,
evaluates fit against your CV, and fills out application forms using AI.

Setup:  python setup.py       (interactive wizard — creates your profile)
Run:    python agent.py       (starts the agent)
List:   python agent.py --list-sources

Safety: NEVER auto-submits. Always pauses for your Y/N confirmation.
"""

import asyncio
import json
import csv
import sys
import os
import logging
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

from job_boards import (
    get_all_sources, get_boards_only, get_companies_only,
    get_by_category, get_source_summary,
)

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════

PROFILE_DIR = Path("./my_profile")
CONFIG_FILE = PROFILE_DIR / "config.json"
CV_FILE = PROFILE_DIR / "cv.pdf"
LOG_CSV = Path("./applications.csv")
LOG_TXT = Path("./agent_log.txt")


@dataclass
class AgentConfig:
    """All settings. Loaded from config.json, overridable via CLI."""

    # ── User Profile ──────────────────────────────────────────────────────────
    full_name: str = ""
    email: str = ""
    phone: str = ""
    linkedin: str = ""
    github: str = ""
    bio: str = ""
    extra_fields: dict = field(default_factory=dict)

    # ── Job Search ────────────────────────────────────────────────────────────
    keywords: list = field(default_factory=lambda: ["Software Developer"])
    location: str = "Israel"
    max_jobs: int = 10

    # Source selection (from job_boards.py)
    # "all"       = every enabled source
    # "boards"    = only aggregators (LinkedIn, AllJobs, etc.)
    # "companies" = only direct career pages
    # "tech"      = category filter: tech companies
    # comma-separated names = specific sources by name
    sources: str = "all"

    # ── LLM ───────────────────────────────────────────────────────────────────
    llm_provider: str = "gemini"  # "gemini" or "claude"
    gemini_model: str = "gemini-2.5-flash-preview-05-20"
    claude_model: str = "claude-sonnet-4-20250514"

    # ── Browser ───────────────────────────────────────────────────────────────
    headless: bool = False
    chrome_user_data_dir: str = ""
    chrome_profile: str = "Default"

    def save(self, path: Path = CONFIG_FILE) -> None:
        data = {k: getattr(self, k) for k in self.__dataclass_fields__}
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, path: Path = CONFIG_FILE) -> "AgentConfig":
        if not path.exists():
            raise FileNotFoundError(f"Config not found at {path}.\nRun: python setup.py")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


# ═══════════════════════════════════════════════════════════════════════════════
# SOURCE RESOLVER
# ═══════════════════════════════════════════════════════════════════════════════

def resolve_sources(sources_str: str) -> list:
    """
    Resolve the 'sources' config string to a list of source dicts.

    Supports:
      "all"                          → all enabled sources
      "boards"                       → only job board aggregators
      "companies"                    → only company career pages
      "tech" / "defense" / "cyber"   → filter by category keyword
      "LinkedIn Jobs, monday.com"    → specific sources by name
    """
    s = sources_str.strip().lower()

    if s == "all":
        return get_all_sources()
    elif s == "boards":
        return get_boards_only()
    elif s == "companies":
        return get_companies_only()
    else:
        # Try as category filter first
        by_cat = get_by_category(sources_str.strip())
        if by_cat:
            return by_cat

        # Otherwise treat as comma-separated names
        names = [n.strip().lower() for n in sources_str.split(",")]
        all_src = get_all_sources(include_disabled=True)
        matched = [
            src for src in all_src
            if src["name"].lower() in names
        ]
        if matched:
            return matched

        # Fallback — fuzzy match
        matched = [
            src for src in all_src
            if any(n in src["name"].lower() for n in names)
        ]
        return matched if matched else get_all_sources()


# ═══════════════════════════════════════════════════════════════════════════════
# CV TEXT EXTRACTION
# ═══════════════════════════════════════════════════════════════════════════════

def extract_cv_text(cv_path: Path = CV_FILE) -> str:
    if not cv_path.exists():
        return ""
    try:
        from pypdf import PdfReader
        reader = PdfReader(str(cv_path))
        return "\n\n".join(
            page.extract_text() for page in reader.pages if page.extract_text()
        )
    except ImportError:
        logging.warning("pypdf not installed — run: pip install pypdf")
        return ""
    except Exception as e:
        logging.error(f"CV extraction failed: {e}")
        return ""


# ═══════════════════════════════════════════════════════════════════════════════
# APPLICATION LOGGER
# ═══════════════════════════════════════════════════════════════════════════════

class AppLogger:
    def __init__(self):
        if not LOG_CSV.exists():
            with open(LOG_CSV, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([
                    "Date", "Time", "Source", "Job Title", "Company", "URL", "Status", "Notes"
                ])

    def log(self, source="", title="", company="", url="", status="", notes=""):
        now = datetime.now()
        with open(LOG_CSV, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([
                now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"),
                source, title, company, url, status, notes,
            ])
        with open(LOG_TXT, "a", encoding="utf-8") as f:
            f.write(f"[{now.isoformat()}] [{source}] {status} | {title} @ {company} | {url}\n")


# ═══════════════════════════════════════════════════════════════════════════════
# LLM FACTORY
# ═══════════════════════════════════════════════════════════════════════════════

def create_llm(config: AgentConfig):
    if config.llm_provider == "gemini":
        api_key = os.getenv("GOOGLE_API_KEY", "")
        if not api_key:
            print("❌ GOOGLE_API_KEY not set.\n   export GOOGLE_API_KEY='your-key'")
            sys.exit(1)
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=config.gemini_model,
            google_api_key=api_key,
            temperature=0.3,
            convert_system_message_to_human=True,
        )
    elif config.llm_provider == "claude":
        api_key = os.getenv("ANTHROPIC_API_KEY", "")
        if not api_key:
            print("❌ ANTHROPIC_API_KEY not set.\n   export ANTHROPIC_API_KEY='your-key'")
            sys.exit(1)
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(
            model=config.claude_model,
            anthropic_api_key=api_key,
            temperature=0.3,
        )
    else:
        print(f"❌ Unknown provider: {config.llm_provider}")
        sys.exit(1)


# ═══════════════════════════════════════════════════════════════════════════════
# TASK PROMPT BUILDER (per source)
# ═══════════════════════════════════════════════════════════════════════════════

def build_task_for_source(config: AgentConfig, cv_text: str, source: dict) -> str:
    """Build the agent prompt for one specific job source."""

    personal = {
        "full_name": config.full_name,
        "email": config.email,
        "phone": config.phone,
        "linkedin": config.linkedin,
        "github": config.github,
        "bio": config.bio,
    }
    personal.update(config.extra_fields)
    personal_str = json.dumps(personal, indent=2, ensure_ascii=False)

    keywords_str = ", ".join(f'"{k}"' for k in config.keywords)

    cv_excerpt = cv_text[:3000]
    if len(cv_text) > 3000:
        cv_excerpt += "\n... (truncated)"

    cv_path_abs = str(CV_FILE.resolve())

    source_name = source["name"]
    source_url = source["url"]
    source_type = source["type"]
    search_tip = source.get("search_tip", "")

    # Different instructions for job boards vs company career pages
    if source_type == "board":
        search_instructions = f"""
═══ STEP 1: SEARCH ON {source_name.upper()} ═══
1. Navigate to: {source_url}
2. Search for these job titles: {keywords_str}
3. Set location to: "{config.location}" (if the site supports location filters)
4. Apply filters if available: Date posted → Past week
5. Site-specific tips: {search_tip}
"""
    else:
        search_instructions = f"""
═══ STEP 1: BROWSE {source_name.upper()} CAREERS ═══
1. Navigate to: {source_url}
2. This is a company career page — browse available positions
3. Look for roles matching these keywords: {keywords_str}
4. If there's a search/filter option, use it with my keywords
5. If the page has location filters, select: "{config.location}"
6. Site-specific tips: {search_tip}
"""

    return f"""
You are an automated job application assistant. You are currently searching on: {source_name}
Follow these steps EXACTLY.

═══ MY PROFILE ═══

Personal Data (use to fill application forms):
{personal_str}

My CV / Resume text:
{cv_excerpt if cv_excerpt else "(No CV text available — use bio and personal data only)"}

{search_instructions}

═══ STEP 2: EVALUATE (up to {config.max_jobs} jobs) ═══
For each job listing:
  a) Open the full job description
  b) Read: title, company, location, requirements
  c) Compare requirements to my CV and bio
  d) If I match at least 60% of requirements AND the location is compatible:
     → Proceed to STEP 3
  e) Otherwise:
     → Print: "⏭ SKIP: [Title] @ [Company] — [reason]"
     → Move to next job

═══ STEP 3: APPLY ═══
For matching jobs:
  a) Click "Apply" / "Easy Apply" / "הגש מועמדות" / "שלח קורות חיים"
  b) Fill form fields using my Personal Data
  c) For name, email, phone, LinkedIn — use exact values above
  d) Upload resume from: {cv_path_abs}
  e) For questions NOT in my data — use my CV/bio to write a short professional answer
  f) For "Why interested?" / "למה אתה מעוניין?" — write 2-3 sentences from the job + my background
  g) For Hebrew forms: answer in Hebrew if the form is in Hebrew

  ⚠⚠⚠ CRITICAL SAFETY RULE ⚠⚠⚠
  At the FINAL submission button ("Submit" / "Submit Application" / "שלח" / "הגש"):
  → DO NOT CLICK IT
  → Print: "🔔 READY TO SUBMIT: [Title] @ [Company] on {source_name} — Waiting for approval..."
  → STOP and wait

═══ STEP 4: LOG ═══
After each job, report: Source ({source_name}), Title, Company, URL, Status

═══ ERROR HANDLING ═══
• Page fails → retry once after 3 seconds, then skip
• CAPTCHA or anti-bot → STOP and report it immediately
• Login required → STOP and report (user needs to log in manually first)
• Never enter fake information — skip if unsure
• Close popups / cookie banners / notification prompts
• Hebrew sites: interact in Hebrew. English sites: interact in English.
""".strip()


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN AGENT — MULTI-SOURCE RUNNER
# ═══════════════════════════════════════════════════════════════════════════════

async def run_agent(config: Optional[AgentConfig] = None):
    """Main entry point. Cycles through all configured sources."""

    if config is None:
        config = AgentConfig.load()

    # ── Logging ───────────────────────────────────────────────────────────────
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(LOG_TXT, encoding="utf-8"),
        ],
    )

    # ── Resolve Sources ───────────────────────────────────────────────────────
    sources = resolve_sources(config.sources)
    if not sources:
        print("❌ No job sources matched your selection.")
        print("   Run: python agent.py --list-sources")
        sys.exit(1)

    provider_display = config.gemini_model if config.llm_provider == "gemini" else config.claude_model
    print(f"""
╔════════════════════════════════════════════════════════╗
║  🤖  AutoApply Agent — Multi-Source Mode               ║
║  LLM:      {config.llm_provider:>6s} / {provider_display:<30s}   ║
║  Keywords: {', '.join(config.keywords[:3]):<41s}   ║
║  Location: {config.location:<41s}   ║
║  Sources:  {len(sources)} sites ({config.sources}){' ' * max(0, 30 - len(config.sources))}   ║
╚════════════════════════════════════════════════════════╝
    """)

    # List sources
    print("📋 Job sources queue:")
    for i, src in enumerate(sources, 1):
        icon = "🔍" if src["type"] == "board" else "🏢"
        print(f"   {i:2d}. {icon} {src['name']:<35s} {src['category']}")
    print()

    # ── Load CV ───────────────────────────────────────────────────────────────
    cv_text = extract_cv_text()
    if cv_text:
        logging.info(f"✅ CV loaded ({len(cv_text)} chars)")
    else:
        logging.warning("⚠ No CV text — agent will use bio only")

    # ── LLM ───────────────────────────────────────────────────────────────────
    llm = create_llm(config)
    logging.info(f"🧠 LLM ready: {config.llm_provider}")

    # ── Browser ───────────────────────────────────────────────────────────────
    from browser_use import Agent, Browser, BrowserConfig

    browser_kwargs = {"headless": config.headless}
    if config.chrome_user_data_dir:
        browser_kwargs["extra_chromium_args"] = [
            f"--user-data-dir={config.chrome_user_data_dir}",
            f"--profile-directory={config.chrome_profile}",
        ]
        logging.info(f"🌐 Chrome profile: {config.chrome_user_data_dir}")
    else:
        logging.warning("⚠ No Chrome profile — you may not be logged in")

    browser = Browser(config=BrowserConfig(**browser_kwargs))
    app_logger = AppLogger()

    print("─" * 56)
    print("  Agent running. Watch the browser window.")
    print("  It will PAUSE before each submission.")
    print("  Ctrl+C to stop. Press Enter to skip a source.")
    print("─" * 56 + "\n")

    # ── Cycle Through Sources ─────────────────────────────────────────────────
    total_sources = len(sources)
    for idx, source in enumerate(sources, 1):
        source_name = source["name"]
        print(f"\n{'═' * 56}")
        print(f"  [{idx}/{total_sources}] 🌐 Now searching: {source_name}")
        print(f"  URL: {source['url']}")
        print(f"  Category: {source['category']}")
        print(f"{'═' * 56}\n")

        app_logger.log(source=source_name, status="Starting", notes=source["url"])

        task = build_task_for_source(config, cv_text, source)

        agent = Agent(
            task=task,
            llm=llm,
            browser=browser,
            max_actions_per_step=5,
        )

        try:
            result = await agent.run()
            app_logger.log(
                source=source_name,
                status="Completed",
                notes=str(result)[:300] if result else "Done",
            )
            logging.info(f"✅ Finished: {source_name}")

        except KeyboardInterrupt:
            print(f"\n⏸ Interrupted on {source_name}.")
            app_logger.log(source=source_name, status="Interrupted")

            # Ask: skip this source or quit entirely?
            try:
                choice = input("   [S]kip to next source / [Q]uit entirely: ").strip().lower()
                if choice in ("q", "quit"):
                    logging.info("🛑 User quit.")
                    break
                else:
                    logging.info(f"⏭ Skipping {source_name}, moving to next...")
                    continue
            except EOFError:
                break

        except Exception as e:
            logging.error(f"❌ Error on {source_name}: {e}")
            app_logger.log(source=source_name, status="Error", notes=str(e)[:300])
            # Continue to next source on error
            continue

    # ── Cleanup ───────────────────────────────────────────────────────────────
    await browser.close()
    logging.info("🌐 Browser closed")

    print(f"\n{'═' * 56}")
    print(f"  ✅ Agent finished scanning {total_sources} sources")
    print(f"  📊 Application log: {LOG_CSV}")
    print(f"  📝 Full text log:   {LOG_TXT}")
    print(f"{'═' * 56}\n")


# ═══════════════════════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="🤖 AutoApply — Job Application Agent (Multi-Source)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Source selection examples:
  --sources all                          All enabled sources (50+)
  --sources boards                       Only aggregators (LinkedIn, AllJobs, etc.)
  --sources companies                    Only direct career pages
  --sources "Big Tech"                   Filter by category
  --sources "Cybersecurity"              All cybersecurity companies
  --sources "Defense"                    Defense companies (IAI, Elbit, Rafael)
  --sources "monday.com, NVIDIA, Wix"    Specific companies by name
  --sources "LinkedIn Jobs, AllJobs"     Specific boards by name
        """,
    )
    parser.add_argument("--provider", choices=["gemini", "claude"], help="LLM provider")
    parser.add_argument("--headless", action="store_true", help="Headless browser")
    parser.add_argument("--max-jobs", type=int, help="Max jobs per source")
    parser.add_argument("--chrome-dir", help="Chrome User Data Directory")
    parser.add_argument("--chrome-profile", help="Chrome profile name")
    parser.add_argument("--keywords", nargs="+", help="Search keywords")
    parser.add_argument("--location", help="Job location")
    parser.add_argument("--sources", help="Source selection (see examples below)")
    parser.add_argument("--list-sources", action="store_true", help="Show all available sources and exit")

    args = parser.parse_args()

    # ── List sources mode ─────────────────────────────────────────────────────
    if args.list_sources:
        print("\n" + get_source_summary())
        from job_boards import get_all_sources as _all
        disabled = [s for s in _all(include_disabled=True) if not s.get("enabled", True)]
        if disabled:
            print(f"\n── Disabled (enable in job_boards.py) ──")
            for s in disabled:
                print(f"   • {s['name']:<35s}  {s['category']}")
        print()
        sys.exit(0)

    # ── Load config ───────────────────────────────────────────────────────────
    try:
        config = AgentConfig.load()
    except FileNotFoundError:
        print("❌ No config found. Run setup first:\n   python setup.py\n")
        sys.exit(1)

    # CLI overrides
    if args.provider:
        config.llm_provider = args.provider
    if args.headless:
        config.headless = True
    if args.max_jobs:
        config.max_jobs = args.max_jobs
    if args.chrome_dir:
        config.chrome_user_data_dir = args.chrome_dir
    if args.chrome_profile:
        config.chrome_profile = args.chrome_profile
    if args.keywords:
        config.keywords = args.keywords
    if args.location:
        config.location = args.location
    if args.sources:
        config.sources = args.sources

    asyncio.run(run_agent(config))


if __name__ == "__main__":
    main()
