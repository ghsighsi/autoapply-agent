"""
Job Boards & Company Career Pages Registry
============================================
Comprehensive list of job search targets for Israel.
Used by the agent to cycle through multiple sources.

Add or remove entries freely — each entry is a dict with:
  - name:        Display name
  - url:         Careers/search page URL
  - type:        "board" (job aggregator) | "company" (direct career page)
  - category:    Industry category
  - search_tip:  How to search on this specific site (passed to LLM)
  - enabled:     True/False — toggle without deleting
"""

# ═══════════════════════════════════════════════════════════════════════════════
# JOB BOARDS — Aggregators with thousands of listings
# ═══════════════════════════════════════════════════════════════════════════════

JOB_BOARDS = [
    # ── Israeli Job Boards (Top 5 by traffic) ─────────────────────────────────
    {
        "name": "AllJobs",
        "url": "https://www.alljobs.co.il/",
        "type": "board",
        "category": "General — Israel #1",
        "search_tip": "Hebrew site. Use the search bar at top. Filter by תחום (field) and אזור (region). Look for סינון (filter) button.",
        "enabled": True,
    },
    {
        "name": "Drushim",
        "url": "https://www.drushim.co.il/jobs/search/",
        "type": "board",
        "category": "General — Israel #2",
        "search_tip": "Hebrew site. Enter keywords in חיפוש חופשי, select area. Filter by date. Click on listings to see full description.",
        "enabled": True,
    },
    {
        "name": "JobMaster",
        "url": "https://www.jobmaster.co.il/",
        "type": "board",
        "category": "General — Israel #3",
        "search_tip": "Hebrew site. Use main search bar. Filter by profession and location.",
        "enabled": True,
    },
    {
        "name": "Jobnet",
        "url": "https://www.jobnet.co.il/",
        "type": "board",
        "category": "General — Israel",
        "search_tip": "Hebrew site. Search by keyword and region.",
        "enabled": True,
    },
    {
        "name": "GotFriends",
        "url": "https://www.gotfriends.co.il/jobs/",
        "type": "board",
        "category": "Tech & Recruitment — Israel",
        "search_tip": "Hebrew/English. Tech-focused recruitment. Browse or search open positions.",
        "enabled": True,
    },
    {
        "name": "SQLink Jobs",
        "url": "https://www.sqlink.com/career/",
        "type": "board",
        "category": "Tech Recruitment — Israel",
        "search_tip": "Major Israeli tech recruitment agency. Browse open positions.",
        "enabled": True,
    },

    # ── International Job Boards ──────────────────────────────────────────────
    {
        "name": "LinkedIn Jobs",
        "url": "https://www.linkedin.com/jobs/",
        "type": "board",
        "category": "Global — Professional",
        "search_tip": "Search keywords, set location to Israel. Filter by Easy Apply, Date Posted. Login required for applying.",
        "enabled": True,
    },
    {
        "name": "Indeed Israel",
        "url": "https://il.indeed.com/",
        "type": "board",
        "category": "Global — General",
        "search_tip": "Enter job title in 'what' and location in 'where'. Filter by date and job type.",
        "enabled": True,
    },
    {
        "name": "Glassdoor Israel",
        "url": "https://www.glassdoor.com/Job/israel-jobs-SRCH_IL.0,6_IN119.htm",
        "type": "board",
        "category": "Global — with Reviews",
        "search_tip": "Search by keyword. Has company reviews and salary data.",
        "enabled": True,
    },
    {
        "name": "Google Jobs",
        "url": "https://www.google.com/search?q=jobs+near+me&ibp=htl;jobs",
        "type": "board",
        "category": "Global — Aggregator",
        "search_tip": "Google aggregates from multiple sources. Change search query to your keywords + Israel.",
        "enabled": True,
    },

    # ── Tech-Specific Boards ─────────────────────────────────────────────────
    {
        "name": "Startup.Jobs Israel",
        "url": "https://startup.jobs/locations/israel",
        "type": "board",
        "category": "Startups",
        "search_tip": "Browse startup positions. Filter by role type.",
        "enabled": True,
    },
    {
        "name": "Built In Israel",
        "url": "https://builtin.com/jobs/mena/israel",
        "type": "board",
        "category": "Tech",
        "search_tip": "Tech-focused job board. Filter by technology, role, and experience level.",
        "enabled": False,  # Enable if needed
    },
    {
        "name": "DevJobs Israel",
        "url": "https://devjobs.co.il/",
        "type": "board",
        "category": "Dev & Tech — Israel",
        "search_tip": "Israeli dev-focused board. Browse companies and roles.",
        "enabled": False,
    },
]


# ═══════════════════════════════════════════════════════════════════════════════
# COMPANY CAREER PAGES — Direct applications (often better response rates)
# ═══════════════════════════════════════════════════════════════════════════════

COMPANY_CAREER_PAGES = [
    # ── Global Tech Giants (Israel R&D) ───────────────────────────────────────
    {
        "name": "Google Careers",
        "url": "https://www.google.com/about/careers/applications/jobs/results/?location=Israel",
        "type": "company",
        "category": "Big Tech",
        "search_tip": "Filter by location: Israel. Search by role keywords. Apply directly.",
        "enabled": True,
    },
    {
        "name": "Microsoft Careers Israel",
        "url": "https://careers.microsoft.com/v2/global/en/locations/israel.html",
        "type": "company",
        "category": "Big Tech",
        "search_tip": "Browse open positions in Israel. Filter by profession and discipline.",
        "enabled": True,
    },
    {
        "name": "NVIDIA Careers",
        "url": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite?locationCountry=a1d0fa9ecf5b015aee10cfc326016ded",
        "type": "company",
        "category": "Big Tech — AI/GPU",
        "search_tip": "Workday portal. Search by keyword, filter by Israel location.",
        "enabled": True,
    },
    {
        "name": "Apple Careers Israel",
        "url": "https://jobs.apple.com/en-il/search?location=israel-ISRL",
        "type": "company",
        "category": "Big Tech",
        "search_tip": "Apple jobs portal. Search and filter by team and role.",
        "enabled": True,
    },
    {
        "name": "Amazon / AWS Israel",
        "url": "https://www.amazon.jobs/en/locations/israel",
        "type": "company",
        "category": "Big Tech — Cloud",
        "search_tip": "Search by keyword. Filter for Israel. Includes AWS and retail roles.",
        "enabled": True,
    },
    {
        "name": "Meta Careers Israel",
        "url": "https://www.metacareers.com/jobs/?offices[0]=Tel%20Aviv%2C%20Israel",
        "type": "company",
        "category": "Big Tech — Social",
        "search_tip": "Filter by Tel Aviv office. Browse open positions.",
        "enabled": True,
    },
    {
        "name": "Intel Careers Israel",
        "url": "https://jobs.intel.com/en/search-jobs/Israel/599/2/6252001/31.5/34.75/0/2",
        "type": "company",
        "category": "Big Tech — Chips",
        "search_tip": "Major Israel employer (Haifa, Jerusalem, Petah Tikva). Search by keyword.",
        "enabled": True,
    },
    {
        "name": "IBM Careers Israel",
        "url": "https://www.ibm.com/careers/search?field_keyword_18[0]=Israel",
        "type": "company",
        "category": "Big Tech — Enterprise",
        "search_tip": "Search IBM jobs in Israel. Research lab and enterprise roles.",
        "enabled": False,
    },
    {
        "name": "Oracle Careers Israel",
        "url": "https://careers.oracle.com/jobs/#en/sites/jobsearch/requisitions?keyword=&location=Israel&locationId=300000000148498",
        "type": "company",
        "category": "Big Tech — Enterprise",
        "search_tip": "Oracle job portal. Filter by Israel.",
        "enabled": False,
    },
    {
        "name": "Cisco Careers Israel",
        "url": "https://jobs.cisco.com/jobs/SearchJobs/?21180=%5B169399%5D&21180_format=6023&listFilterMode=1",
        "type": "company",
        "category": "Big Tech — Networking",
        "search_tip": "Filter by Israel. Networking and cybersecurity roles.",
        "enabled": False,
    },
    {
        "name": "SAP Careers Israel",
        "url": "https://jobs.sap.com/search/?q=&locationsearch=Israel",
        "type": "company",
        "category": "Big Tech — Enterprise",
        "search_tip": "SAP career portal. Filter by Israel location.",
        "enabled": False,
    },

    # ── Israeli Tech Companies ────────────────────────────────────────────────
    {
        "name": "monday.com Careers",
        "url": "https://monday.com/careers",
        "type": "company",
        "category": "Israeli Tech — SaaS",
        "search_tip": "Browse open positions. Filter by team and location (Tel Aviv HQ).",
        "enabled": True,
    },
    {
        "name": "Wix Careers",
        "url": "https://www.wix.com/jobs/locations/tel-aviv",
        "type": "company",
        "category": "Israeli Tech — Web",
        "search_tip": "Browse by location (Tel Aviv, Be'er Sheva). Filter by team.",
        "enabled": True,
    },
    {
        "name": "Check Point Careers",
        "url": "https://www.checkpoint.com/about-us/careers/open-positions/",
        "type": "company",
        "category": "Israeli Tech — Cybersecurity",
        "search_tip": "Major cybersecurity company. Filter by location and department.",
        "enabled": True,
    },
    {
        "name": "CyberArk Careers",
        "url": "https://www.cyberark.com/company/careers/open-positions/",
        "type": "company",
        "category": "Israeli Tech — Cybersecurity",
        "search_tip": "Identity security. Filter by Israel office.",
        "enabled": True,
    },
    {
        "name": "Palo Alto Networks Israel",
        "url": "https://jobs.paloaltonetworks.com/en/jobs/?search=&country=Israel",
        "type": "company",
        "category": "Cybersecurity",
        "search_tip": "Originally Israeli (Cybera). Filter by Israel.",
        "enabled": True,
    },
    {
        "name": "JFrog Careers",
        "url": "https://join.jfrog.com/open-positions/",
        "type": "company",
        "category": "Israeli Tech — DevOps",
        "search_tip": "DevOps platform company. Browse open positions.",
        "enabled": True,
    },
    {
        "name": "SentinelOne Careers",
        "url": "https://www.sentinelone.com/careers/open-positions/",
        "type": "company",
        "category": "Israeli Tech — Cybersecurity",
        "search_tip": "AI security. Filter by Tel Aviv.",
        "enabled": True,
    },
    {
        "name": "Snyk Careers",
        "url": "https://snyk.io/careers/open-positions/",
        "type": "company",
        "category": "Israeli Tech — DevSecOps",
        "search_tip": "Developer security. Browse Tel Aviv positions.",
        "enabled": False,
    },
    {
        "name": "Fiverr Careers",
        "url": "https://www.fiverr.com/jobs",
        "type": "company",
        "category": "Israeli Tech — Marketplace",
        "search_tip": "Tel Aviv HQ. Browse open positions.",
        "enabled": False,
    },
    {
        "name": "ironSource / Unity Israel",
        "url": "https://careers.unity.com/find-positions?location=israel",
        "type": "company",
        "category": "Israeli Tech — Gaming/Ad-tech",
        "search_tip": "Unity Israel (former ironSource). Filter by Israel.",
        "enabled": False,
    },
    {
        "name": "Playtika Careers",
        "url": "https://www.playtika.com/careers",
        "type": "company",
        "category": "Israeli Tech — Gaming",
        "search_tip": "Major gaming company. Browse Herzliya positions.",
        "enabled": True,
    },
    {
        "name": "Moon Active Careers",
        "url": "https://www.moonactive.com/careers",
        "type": "company",
        "category": "Israeli Tech — Gaming",
        "search_tip": "Coin Master developer. Tel Aviv positions.",
        "enabled": False,
    },
    {
        "name": "Gett Careers",
        "url": "https://gett.com/careers/",
        "type": "company",
        "category": "Israeli Tech — Mobility",
        "search_tip": "Ride-hailing and corporate mobility.",
        "enabled": False,
    },
    {
        "name": "Lightricks Careers",
        "url": "https://www.lightricks.com/careers",
        "type": "company",
        "category": "Israeli Tech — Creative Tools",
        "search_tip": "Facetune/Videoleap maker. Jerusalem HQ.",
        "enabled": False,
    },
    {
        "name": "Payoneer Careers",
        "url": "https://www.payoneer.com/careers/",
        "type": "company",
        "category": "Israeli Tech — Fintech",
        "search_tip": "Petah Tikva HQ. Browse open positions.",
        "enabled": False,
    },
    {
        "name": "Taboola Careers",
        "url": "https://www.taboola.com/careers",
        "type": "company",
        "category": "Israeli Tech — Ad-tech",
        "search_tip": "Content discovery. Tel Aviv positions.",
        "enabled": False,
    },
    {
        "name": "Outbrain Careers",
        "url": "https://www.outbrain.com/careers/",
        "type": "company",
        "category": "Israeli Tech — Ad-tech",
        "search_tip": "Content recommendation. Browse Israel positions.",
        "enabled": False,
    },
    {
        "name": "NICE Careers",
        "url": "https://www.nice.com/careers/job-openings",
        "type": "company",
        "category": "Israeli Tech — Enterprise Software",
        "search_tip": "Ra'anana HQ. CX and compliance software. Filter by Israel.",
        "enabled": True,
    },
    {
        "name": "Amdocs Careers",
        "url": "https://www.amdocs.com/careers",
        "type": "company",
        "category": "Israeli Tech — Telecom",
        "search_tip": "Large employer in Ra'anana. Telecom and media software.",
        "enabled": True,
    },
    {
        "name": "Elbit Systems Careers",
        "url": "https://elbitsystems.com/careers/",
        "type": "company",
        "category": "Defense Tech",
        "search_tip": "Defense and homeland security. Multiple Israel sites.",
        "enabled": True,
    },
    {
        "name": "Rafael Careers",
        "url": "https://careers.rafael.co.il/",
        "type": "company",
        "category": "Defense Tech",
        "search_tip": "Hebrew site. Defense R&D. Haifa HQ. Browse by field.",
        "enabled": True,
    },
    {
        "name": "Mobileye Careers",
        "url": "https://www.mobileye.com/careers/",
        "type": "company",
        "category": "Israeli Tech — Autonomous Driving",
        "search_tip": "Intel subsidiary. Jerusalem HQ. ADAS and self-driving.",
        "enabled": True,
    },

    # ── Defense & Aerospace ───────────────────────────────────────────────────
    {
        "name": "IAI — Israel Aerospace Industries",
        "url": "https://jobs.hunterhrms.com/IAI.co.il/",
        "type": "company",
        "category": "Defense & Aerospace",
        "search_tip": "Hebrew career portal (Hunter HRMS). Search by keyword. Also check iai.co.il/about/working-at-iai. 15,000+ employees in Lod.",
        "enabled": True,
    },

    # ── Insurance & Finance ───────────────────────────────────────────────────
    {
        "name": "Harel Group Careers",
        "url": "https://www.harel-group.co.il/about/careers/pages/default.aspx",
        "type": "company",
        "category": "Insurance & Finance",
        "search_tip": "Hebrew site. Largest Israeli insurance group. Ramat Gan HQ. Browse open positions by department.",
        "enabled": True,
    },
    {
        "name": "Migdal Insurance Careers",
        "url": "https://www.migdal.co.il/he/Career/Pages/career.aspx",
        "type": "company",
        "category": "Insurance & Finance",
        "search_tip": "Hebrew site. Major insurer. Browse positions.",
        "enabled": False,
    },
    {
        "name": "Clal Insurance Careers",
        "url": "https://www.clalbit.co.il/careers",
        "type": "company",
        "category": "Insurance & Finance",
        "search_tip": "Hebrew site. Browse open positions.",
        "enabled": False,
    },
    {
        "name": "Bank Hapoalim Careers",
        "url": "https://www.bankhapoalim.co.il/he/careers",
        "type": "company",
        "category": "Banking",
        "search_tip": "Hebrew site. Major bank. Tech + banking roles.",
        "enabled": False,
    },
    {
        "name": "Bank Leumi Careers",
        "url": "https://www.leumi.co.il/rashei/careers/",
        "type": "company",
        "category": "Banking",
        "search_tip": "Hebrew site. Major bank. IT and tech roles available.",
        "enabled": False,
    },

    # ── Telecom & Infrastructure ──────────────────────────────────────────────
    {
        "name": "Bezeq Careers",
        "url": "https://www.bezeq.co.il/about/career/",
        "type": "company",
        "category": "Telecom",
        "search_tip": "Hebrew site. Major ISP/telecom. IT and infrastructure roles.",
        "enabled": False,
    },
    {
        "name": "Cellcom Careers",
        "url": "https://www.cellcom.co.il/careers",
        "type": "company",
        "category": "Telecom",
        "search_tip": "Hebrew site. Mobile carrier. Tech roles.",
        "enabled": False,
    },
    {
        "name": "Partner (Orange) Careers",
        "url": "https://www.partner.co.il/careers/",
        "type": "company",
        "category": "Telecom",
        "search_tip": "Hebrew site. Mobile carrier.",
        "enabled": False,
    },

    # ── Healthcare & Pharma ───────────────────────────────────────────────────
    {
        "name": "Teva Pharmaceuticals Careers",
        "url": "https://www.tevapharm.com/our-company/careers/",
        "type": "company",
        "category": "Pharma",
        "search_tip": "Global pharma with Israel HQ (Petah Tikva). IT and tech roles exist.",
        "enabled": False,
    },

    # ── Retail & Services ─────────────────────────────────────────────────────
    {
        "name": "Shufersal Careers",
        "url": "https://careers.shufersal.co.il/",
        "type": "company",
        "category": "Retail",
        "search_tip": "Largest supermarket chain. IT department roles. Hebrew.",
        "enabled": False,
    },
]


# ═══════════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def get_all_sources(include_disabled: bool = False) -> list:
    """Return combined list of all job boards + company pages."""
    all_sources = JOB_BOARDS + COMPANY_CAREER_PAGES
    if not include_disabled:
        all_sources = [s for s in all_sources if s.get("enabled", True)]
    return all_sources


def get_boards_only(include_disabled: bool = False) -> list:
    """Return only aggregator job boards."""
    sources = [s for s in JOB_BOARDS if s["type"] == "board"]
    if not include_disabled:
        sources = [s for s in sources if s.get("enabled", True)]
    return sources


def get_companies_only(include_disabled: bool = False) -> list:
    """Return only direct company career pages."""
    sources = COMPANY_CAREER_PAGES
    if not include_disabled:
        sources = [s for s in sources if s.get("enabled", True)]
    return sources


def get_by_category(category_keyword: str) -> list:
    """Filter sources by category keyword (case-insensitive partial match)."""
    keyword = category_keyword.lower()
    return [
        s for s in get_all_sources()
        if keyword in s.get("category", "").lower()
    ]


def get_source_summary() -> str:
    """Return a formatted summary string for display."""
    enabled = get_all_sources()
    boards = [s for s in enabled if s["type"] == "board"]
    companies = [s for s in enabled if s["type"] == "company"]

    lines = [
        f"📊 Total enabled sources: {len(enabled)}",
        f"   🔍 Job boards:      {len(boards)}",
        f"   🏢 Company pages:   {len(companies)}",
        "",
        "── Job Boards ──",
    ]
    for s in boards:
        lines.append(f"   • {s['name']:<25s}  {s['category']}")
    lines.append("")
    lines.append("── Company Career Pages ──")
    for s in companies:
        lines.append(f"   • {s['name']:<35s}  {s['category']}")

    return "\n".join(lines)


# Quick test
if __name__ == "__main__":
    print(get_source_summary())
    print(f"\n📋 Total available (including disabled): {len(get_all_sources(include_disabled=True))}")
