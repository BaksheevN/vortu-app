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

# The Terms of Use (_src/terms.txt). The build stops when the text changes until this is decided (user's rule, 2026-12-28):
# small change (a typo, a new email, the same meaning in clearer words) - only the new fingerprint here;
# important change (risks, claims, liability, disputes, payments, age, data) - a new "Last updated" date in the text, the
# same date here and in TermsOfUse.version in the app, and the page goes out together with that app version, which asks
# everybody to agree again. Fingerprint: shasum -a 256 _src/terms.txt
TERMS_VERSION = "2026-12-29"
TERMS_FINGERPRINT = "44d0369c8f150d9e712a4d66c5d67ed2bed6848e5c4904fe0ff1fb757783b8bf"

LAST_UPDATED = "2026-12-30"
