"""Site settings. After a change run: python3 -I _src/build.py"""

# Where the site lives, without a trailing slash; every canonical follows. The same pages are also at
# https://baksheevn.github.io/vortu-app (this repo): App Store Connect and the app link to privacy.html and support.html
# there. _src/publish.sh copies the built site to the repo behind the domain.
SITE = "https://vortuapp.com"

APP_ID = "6849948711"
# True on release day: "coming soon" becomes the App Store button, and Safari shows the Smart App Banner.
APP_LIVE = False
# Provider token from App Store Connect → App Analytics → Campaigns. Without it links work but sources aren't told apart.
CAMPAIGN_PROVIDER = ""

LAST_UPDATED = "2026-12-27"
