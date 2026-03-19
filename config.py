"""
config.py — Your settings. Edit TELEGRAM_TOKEN and GROQ_API_KEY first.
"""

class Config:

    # ── Step 1: Paste your Telegram bot token here ───────────────────────────
    # Get it from @BotFather on Telegram → /newbot
    TELEGRAM_TOKEN = "8697470078:AAH31j8sZQkHaYBxaLTwtlzjpWKkcREAshg"

    # ── Step 2: Paste your free Groq API key here ────────────────────────────
    # Get it free at console.groq.com (sign up with Google, takes 60 sec)
    GROQ_API_KEY = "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"
    
    # ── Schedule ──────────────────────────────────────────────────────────────
    MORNING_BRIEFING_TIME = "08:00"   # Daily morning briefing (IST, 24h)
    EVENING_BRIEF_TIME    = "20:00"   # Evening situation update (IST)
    WEEKLY_DEEP_DIVE_DAY  = "sunday"  # Day for weekly deep analysis
    WEEKLY_DEEP_DIVE_TIME = "10:00"   # Time for weekly deep dive
    BREAKING_CHECK_MINS   = 20        # Check for breaking news every N minutes

    # ── X/Twitter accounts to track via Nitter (no API key needed) ────────────
    TWITTER_ACCOUNTS = [
        # Conflict & OSINT trackers
        "GeoConfirmed",      # Geolocated conflict footage/news
        "IntelCrab",         # Conflict intelligence
        "UAWeapons",         # Ukraine weapons/military tracker
        "OSINTtechnical",    # Technical OSINT analysis
        "WarMonitor3",       # Global war monitor
        "sentdefcon",        # DEFCON warning system
        "Conflicts",         # Active conflicts worldwide
        "RALee85",           # Rob Lee — defence/Russia expert

        # Geopolitics analysts
        "michaeldweiss",     # Russia & security analyst
        "EliotHiggins",      # Bellingcat founder — OSINT
        "KofmanMichael",     # Russia military expert

        # Officials & govts
        "KremlinRussia_E",   # Kremlin (English)
        "MFA_China",         # China foreign ministry
        "POTUS",             # US President
        "NATO",              # NATO official

        # Breaking news
        "Reuters",
        "spectatorindex",    # Fast breaking news aggregator
        "AJEnglish",         # Al Jazeera
        "BBCBreaking",       # BBC Breaking
    ]

    # ── News RSS sources ──────────────────────────────────────────────────────
    GEOPOLITICS_RSS = [
        "https://feeds.reuters.com/reuters/worldNews",
        "https://www.aljazeera.com/xml/rss/all.xml",
        "https://feeds.bbci.co.uk/news/world/rss.xml",
        "https://foreignpolicy.com/feed/",
        "https://www.theguardian.com/world/rss",
        "https://news.google.com/rss/search?q=war+conflict+geopolitics+2025&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Russia+Ukraine+war+latest&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Gaza+Israel+Middle+East+conflict&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=China+Taiwan+South+China+Sea&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=NATO+sanctions+diplomacy+nuclear&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=India+Pakistan+border+military&hl=en&gl=IN&ceid=IN:en",
        "https://news.google.com/rss/search?q=Iran+nuclear+deal+sanctions&hl=en&gl=IN&ceid=IN:en",
    ]

    BREAKING_RSS = [
        "https://feeds.reuters.com/reuters/topNews",
        "https://feeds.bbci.co.uk/news/rss.xml",
        "https://www.aljazeera.com/xml/rss/all.xml",
        "https://news.google.com/rss/search?q=breaking+attack+strike+invasion&hl=en&gl=IN&ceid=IN:en",
    ]

    # ── Nitter instances (tries each until one works) ─────────────────────────
    NITTER_INSTANCES = [
        "https://nitter.privacydev.net",
        "https://nitter.poast.org",
        "https://nitter.1d4.us",
        "https://nitter.kavin.rocks",
    ]

    # ── Breaking news trigger words ───────────────────────────────────────────
    ALERT_KEYWORDS = [
        "nuclear", "missile strike", "invasion", "coup", "assassination",
        "war declared", "attack on", "troops cross", "ceasefire broken",
        "market crash", "emergency declared", "explosion", "bombed",
        "breaking:", "just in:", "developing:", "urgent:"
    ]

    # ── Weekly deep dive topics (rotates or picks most relevant) ─────────────
    DEEP_DIVE_TOPICS = [
        "Russia-Ukraine war",
        "China-Taiwan tensions",
        "Middle East conflict",
        "Global sanctions and economic war",
        "Nuclear proliferation risks",
    ]
