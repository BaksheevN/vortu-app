"""Site settings. After a change run: python3 -I _src/build.py"""

# Where the site lives, without a trailing slash. Change it when the domain is connected; every canonical follows.
SITE = "https://baksheevn.github.io/vortu-app"

APP_ID = "6849948711"
# True on release day: "coming soon" becomes the App Store button, and Safari shows the Smart App Banner.
APP_LIVE = False
# Provider token from App Store Connect → App Analytics → Campaigns. Without it links work but sources aren't told apart.
CAMPAIGN_PROVIDER = ""

LAST_UPDATED = "2026-12-23"
