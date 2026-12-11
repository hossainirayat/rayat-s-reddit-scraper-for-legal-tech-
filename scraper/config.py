"""Configuration for the zero-credit Reddit ICP & Pain-Research scraper."""

SUBREDDITS = [
    {"name": "legaltech", "category": "buyer", "mode": "comment", "limit": 25},
    {"name": "SaaS", "category": "buyer", "mode": "comment", "limit": 25},
    {"name": "startups", "category": "buyer", "mode": "comment", "limit": 25},
    {"name": "sales", "category": "buyer", "mode": "comment", "limit": 25},
    {"name": "LawFirm", "category": "pain_research", "mode": "listen_only", "limit": 25},
    {"name": "Lawyertalk", "category": "pain_research", "mode": "listen_only", "limit": 25},
]

HIGH_SIGNAL_KEYWORDS = [
    "law firm", "law firms", "legal tech", "legaltech", "attorney", "attorneys",
    "lawyer", "lawyers", "solo practice", "small firm", "managing partner",
    "clio", "intake", "outbound", "cold email", "cold outreach", "deliverability",
    "first sdr", "hire an sdr", "founder-led sales", "book meetings",
    "booked meetings", "lead gen", "pipeline",
]

MEDIUM_SIGNAL_KEYWORDS = [
    "distribution", "first customers", "first users", "0 users", "b2b saas",
    "sales cycle", "demo", "demos", "reply rate", "bounce rate",
    "domain warmup", "warm up", "agency", "prospecting", "crm", "hubspot",
]

MAX_AGE_SECONDS = 24 * 60 * 60
USER_AGENT = "SystelligenceRedditRadar/1.0 (by u/Major_Wolf2342)"
