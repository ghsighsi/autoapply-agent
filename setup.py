#!/usr/bin/env python3
"""
AutoApply Agent — Interactive Setup Wizard
===========================================
Run this once to create your profile. It asks a few questions,
saves config.json, and you're ready to go.

Usage:  python setup.py
"""

import json
import sys
import os
import platform
from pathlib import Path

PROFILE_DIR = Path("./my_profile")
CONFIG_FILE = PROFILE_DIR / "config.json"
CV_FILE = PROFILE_DIR / "cv.pdf"

# ── Helpers ───────────────────────────────────────────────────────────────────

def ask(prompt: str, default: str = "", required: bool = False) -> str:
    """Prompt user for input with optional default."""
    suffix = f" [{default}]" if default else ""
    while True:
        value = input(f"  {prompt}{suffix}: ").strip()
        if not value and default:
            return default
        if not value and required:
            print("    ⚠ This field is required.")
            continue
        return value


def ask_list(prompt: str, default: str = "") -> list:
    """Prompt for comma-separated values, return as list."""
    raw = ask(prompt, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


def ask_choice(prompt: str, options: list, default: str = "") -> str:
    """Prompt for a choice from a list."""
    options_str = " / ".join(options)
    while True:
        value = ask(f"{prompt} ({options_str})", default)
        if value.lower() in [o.lower() for o in options]:
            return value.lower()
        print(f"    ⚠ Choose one of: {options_str}")


def detect_chrome_path() -> str:
    """Try to auto-detect Chrome User Data Directory."""
    system = platform.system()
    home = Path.home()

    candidates = []
    if system == "Windows":
        candidates = [
            home / "AppData" / "Local" / "Google" / "Chrome" / "User Data",
        ]
    elif system == "Darwin":  # macOS
        candidates = [
            home / "Library" / "Application Support" / "Google" / "Chrome",
        ]
    else:  # Linux
        candidates = [
            home / ".config" / "google-chrome",
            home / ".config" / "chromium",
        ]

    for path in candidates:
        if path.exists():
            return str(path)
    return ""


# ═══════════════════════════════════════════════════════════════════════════════
# SETUP WIZARD
# ═══════════════════════════════════════════════════════════════════════════════

def run_setup():
    print(r"""
    ╔══════════════════════════════════════════════════╗
    ║                                                  ║
    ║   🤖  AutoApply Agent — Setup Wizard             ║
    ║                                                  ║
    ║   Answer a few questions to create your profile. ║
    ║   Press Enter to accept [defaults].              ║
    ║                                                  ║
    ╚══════════════════════════════════════════════════╝
    """)

    PROFILE_DIR.mkdir(parents=True, exist_ok=True)

    # ── Load existing config if present ───────────────────────────────────────
    existing = {}
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                existing = json.load(f)
            print("  📄 Existing config found. Press Enter to keep current values.\n")
        except Exception:
            pass

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 1: Personal Info
    # ══════════════════════════════════════════════════════════════════════════
    print("─── 👤 Personal Information ───────────────────────\n")

    full_name = ask("Full name", existing.get("full_name", ""), required=True)
    email = ask("Email", existing.get("email", ""), required=True)
    phone = ask("Phone number (with country code)", existing.get("phone", ""))
    linkedin = ask("LinkedIn profile URL", existing.get("linkedin", ""))
    github = ask("GitHub profile URL (optional)", existing.get("github", ""))

    print()
    print("  Write a short professional bio (2-3 sentences about your experience).")
    print("  The AI will use this to match you with jobs and answer form questions.")
    bio = ask(
        "Bio",
        existing.get("bio", ""),
        required=True,
    )

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 2: Job Search
    # ══════════════════════════════════════════════════════════════════════════
    print("\n─── 🔍 Job Search Preferences ─────────────────────\n")

    keywords = ask_list(
        "Job titles to search for (comma-separated)",
        ", ".join(existing.get("keywords", ["Software Developer"])),
    )
    location = ask("Location / region", existing.get("location", "Israel"))
    max_jobs = int(ask("Max jobs per source", str(existing.get("max_jobs", 10))))

    # ── Source Selection ──────────────────────────────────────────────────────
    print("\n─── 🌐 Job Sources ────────────────────────────────\n")

    # Show available sources
    try:
        from job_boards import get_source_summary, get_all_sources
        enabled_count = len(get_all_sources())
        print(f"  {enabled_count} job sources are enabled (LinkedIn, AllJobs, NVIDIA, monday.com, IAI, etc.)")
    except ImportError:
        pass

    print()
    print("  Source options:")
    print("    all        → Search ALL enabled sources (job boards + company pages)")
    print("    boards     → Only aggregators (LinkedIn, AllJobs, Indeed, etc.)")
    print("    companies  → Only direct career pages (NVIDIA, monday.com, etc.)")
    print("    Big Tech   → Category filter (Google, Microsoft, NVIDIA, etc.)")
    print("    Cybersecurity → CyberArk, Check Point, Palo Alto, SentinelOne")
    print("    Defense    → IAI, Elbit, Rafael")
    print("    Or specific names: 'LinkedIn Jobs, monday.com, NVIDIA'")
    print()

    sources = ask(
        "Sources to search",
        existing.get("sources", "all"),
    )

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 3: Extra form fields
    # ══════════════════════════════════════════════════════════════════════════
    print("\n─── 📝 Extra Form Fields (optional) ───────────────\n")
    print("  Some applications ask extra questions (salary, notice period, etc.)")
    print("  Add custom key=value pairs, or press Enter to skip.\n")

    extra_fields = existing.get("extra_fields", {})

    if extra_fields:
        print("  Current extra fields:")
        for k, v in extra_fields.items():
            print(f"    • {k}: {v}")
        print()

    while True:
        pair = ask("Add field (key=value) or Enter to continue", "")
        if not pair:
            break
        if "=" not in pair:
            print("    ⚠ Format: key=value (e.g., expected_salary=5000 USD)")
            continue
        key, value = pair.split("=", 1)
        extra_fields[key.strip()] = value.strip()
        print(f"    ✅ Added: {key.strip()} = {value.strip()}")

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 4: LLM Provider
    # ══════════════════════════════════════════════════════════════════════════
    print("\n─── 🧠 AI Provider ────────────────────────────────\n")
    print("  Gemini = cheap & fast (recommended)")
    print("  Claude = more accurate, higher cost\n")

    llm_provider = ask_choice(
        "Provider",
        ["gemini", "claude"],
        existing.get("llm_provider", "gemini"),
    )

    # Check API key
    if llm_provider == "gemini":
        key = os.getenv("GOOGLE_API_KEY", "")
        if not key:
            print("\n  ⚠ GOOGLE_API_KEY not set in environment.")
            print("  Before running the agent, set it:")
            print("    export GOOGLE_API_KEY='your-key-here'\n")
    else:
        key = os.getenv("ANTHROPIC_API_KEY", "")
        if not key:
            print("\n  ⚠ ANTHROPIC_API_KEY not set in environment.")
            print("  Before running the agent, set it:")
            print("    export ANTHROPIC_API_KEY='your-key-here'\n")

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 5: Browser
    # ══════════════════════════════════════════════════════════════════════════
    print("─── 🌐 Browser Settings ───────────────────────────\n")

    detected_chrome = detect_chrome_path()
    if detected_chrome:
        print(f"  Auto-detected Chrome at: {detected_chrome}")

    chrome_dir = ask(
        "Chrome User Data Directory (for login sessions)",
        existing.get("chrome_user_data_dir", detected_chrome),
    )
    chrome_profile = ask(
        "Chrome profile folder",
        existing.get("chrome_profile", "Default"),
    )

    if not chrome_dir:
        print("\n  ⚠ No Chrome directory set.")
        print("  The agent will use a fresh browser — you won't be logged in.")
        print("  To find your Chrome path, open chrome://version/ in Chrome.\n")

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 6: CV
    # ══════════════════════════════════════════════════════════════════════════
    print("─── 📄 Resume / CV ────────────────────────────────\n")

    if CV_FILE.exists():
        print(f"  ✅ CV found at: {CV_FILE.resolve()}")
    else:
        print(f"  ⚠ No CV found. Place your resume at:")
        print(f"     {CV_FILE.resolve()}")
        print(f"  The agent will use your bio to answer questions without a CV.")

    # ══════════════════════════════════════════════════════════════════════════
    # SAVE
    # ══════════════════════════════════════════════════════════════════════════
    config = {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "github": github,
        "bio": bio,
        "extra_fields": extra_fields,
        "keywords": keywords,
        "location": location,
        "sources": sources,
        "max_jobs": max_jobs,
        "llm_provider": llm_provider,
        "gemini_model": existing.get("gemini_model", "gemini-2.5-flash-preview-05-20"),
        "claude_model": existing.get("claude_model", "claude-sonnet-4-20250514"),
        "headless": existing.get("headless", False),
        "chrome_user_data_dir": chrome_dir,
        "chrome_profile": chrome_profile,
    }

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

    print(f"""
╔══════════════════════════════════════════════════╗
║                                                  ║
║   ✅  Setup Complete!                             ║
║                                                  ║
║   Config saved to: {str(CONFIG_FILE):<28s}║
║                                                  ║
║   Next steps:                                    ║
║   1. Place your CV at: my_profile/cv.pdf         ║
║   2. Set your API key:                           ║
║      export GOOGLE_API_KEY='your-key'            ║
║   3. Close Chrome, then run:                     ║
║      python agent.py                             ║
║                                                  ║
╚══════════════════════════════════════════════════╝
    """)


if __name__ == "__main__":
    run_setup()
