#!/usr/bin/env python3
"""Builds the Vortu site: static pages from the app's content and the site's own texts.

    python3 -I _src/build.py

Reads (never writes) ../Workouts/Workouts/Content. Doesn't touch privacy.html, support.html and style.css: App Store
Connect and the app link to them. terms.html is made from terms.txt; the app opens that page. Only week 1 of a plan is published: the later weeks are Vortu Pro.
"""

import collections
import datetime
import hashlib
import html
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
APP = os.path.join(os.path.dirname(ROOT), "Workouts", "Workouts")
CONTENT = os.path.join(APP, "Content")
CONFIG = runpy.run_path(os.path.join(SRC, "config.py"))
TEXTS = {n: t for f in ("content_en.py", "content_en_2.py") for n, t in runpy.run_path(os.path.join(SRC, f))["EXERCISES"].items()}
MORE = runpy.run_path(os.path.join(SRC, "content_more.py"))
for n, text in MORE["WORKED"].items():
    TEXTS[n]["worked"] = text
for n, questions in MORE["QA"].items():
    TEXTS[n]["qa"] = questions + TEXTS[n]["qa"]
SPLIT_TEXTS = runpy.run_path(os.path.join(SRC, "content_splits.py"))
SPLITS = SPLIT_TEXTS["SPLITS"]
SITE = CONFIG["SITE"]
KEEP = {"privacy.html", "support.html", "style.css"}

GROUPS = [("chest", "Chest"), ("back", "Back"), ("legs", "Legs"), ("shoulders", "Shoulders"), ("biceps", "Biceps"), ("triceps", "Triceps"), ("abs", "Abs")]
GROUP_NAME = dict(GROUPS, glutes="Glutes", cardio="Cardio", fullBody="Full body")
EQUIPMENT = {"bodyweight": "Your own weight", "dumbbells": "Dumbbells", "barbell": "Barbell", "bench": "Bench", "machine": "Machine",
             "cable": "Cable machine", "kettlebell": "Kettlebell", "pullUpBar": "Pull-up bar", "dipBars": "Dip bars", "other": "Other"}
MUSCLES = ["Chest", "Back", "Shoulders", "Biceps", "Triceps", "Front thighs", "Hamstrings", "Glutes", "Calves", "Abs"]

e = html.escape
used_images = set()


# Content of the app

def load():
    exercises = json.load(open(os.path.join(CONTENT, "exercises.json"), encoding="utf-8"))["exercises"]
    ready = ("proposed", "approved")
    shown = {x["key"]: x for x in exercises if x["images"]["status"] in ready and x["images"]["frames"]}
    for x in shown.values():
        for field in ("name", "description", "important", "details"):
            if x[field]["status"] not in ready:
                sys.exit("not ready: %s %s" % (name(x), field))
    file = json.load(open(os.path.join(CONTENT, "workouts.json"), encoding="utf-8"))
    workouts = {w["key"]: w for w in file["workouts"] if w["structure"].get("proposed") and w["structure"]["proposed"].get("sex") != "female"}
    plans = [p for p in file["plans"] if p["details"]["proposed"]["sex"] != "female" and all(k in workouts for k in p["workouts"]["keys"])]
    return shown, workouts, plans


def name(x): return x["name"]["proposed"]


SHOWN, WORKOUTS, PLANS = load()
BY_NAME = {name(x): x for x in SHOWN.values()}


def slug_of(x): return TEXTS[name(x)]["slug"] if name(x) in TEXTS else ""


def web_key(x):
    """An exercise on the site, in file names and in the pages' data: "barbell-bench-press". The app's keys stay in the app."""
    return "-".join(re.findall(r"[a-z0-9]+", name(x).lower()))


def picture(x, file):
    """The name of a photo on the site, after the exercise's name: "barbell-bench-press-1". The app's file: PICTURES."""
    result = "%s-%d" % (web_key(x), x["images"]["frames"].index(file) + 1)
    if PICTURES.setdefault(result, file) != file:
        sys.exit("two photos with one name: " + result)
    return result


PICTURES = {}


def preview(x):
    return picture(x, x["images"].get("preview") or x["images"]["frames"][0])


def thumb(x):
    used_images.add((preview(x), "s"))
    return preview(x)


# Muscles for the weekly sets tool: 1 = trained directly, 0.5 = helps (the "fractional" count of Pelland et al. 2026).

def muscles(x):
    n, group = name(x), x["details"]["proposed"]["muscleGroup"]
    has = lambda pattern: re.search(pattern, n) is not None
    if group == "chest":
        if has("Fly|Pec Deck"): return {"Chest": 1}
        if has("Pullover"): return {"Chest": 1, "Back": .5}
        return {"Chest": 1, "Triceps": .5, "Shoulders": .5}
    if group == "back":
        if has("Deadlift"): return {"Back": 1, "Hamstrings": .5, "Glutes": .5, "Front thighs": .5}
        if has("Good Morning|Hyperextension"): return {"Back": 1, "Hamstrings": .5, "Glutes": .5}
        if has("Row|Pull-Up|Pulldown") and not has("Straight-Arm"): return {"Back": 1, "Biceps": .5}
        if has("D-Ball"): return {"Back": 1, "Glutes": .5, "Front thighs": .5}
        if has("Superman|Opposite"): return {"Back": 1, "Glutes": .5}
        if has("W-to-Y"): return {"Back": 1, "Shoulders": .5}
        return {"Back": 1}
    if group == "shoulders":
        if has("Press|Jerk"): return {"Shoulders": 1, "Triceps": .5}
        if has("Upright Row|Face Pull|Bent-Over|Reverse Pec"): return {"Shoulders": 1, "Back": .5}
        if has("Plank"): return {"Shoulders": 1, "Abs": .5}
        return {"Shoulders": 1}
    if group == "biceps": return {"Biceps": 1}
    if group == "triceps":
        return {"Triceps": 1, "Chest": .5} if has("Close-Grip|Parallel Bar|Push-Up|Machine Dip") else {"Triceps": 1}
    if group == "legs":
        if has("Romanian"): return {"Hamstrings": 1, "Glutes": .5, "Back": .5}
        if has("Leg Curl"): return {"Hamstrings": 1}
        if has("Calf"): return {"Calves": 1}
        if has("Leg Extension|Wall Sit"): return {"Front thighs": 1}
        if has("Adduction"): return None
        if has("Crunch"): return {"Front thighs": 1, "Glutes": .5, "Abs": .5}
        return {"Front thighs": 1, "Glutes": .5}
    if group == "glutes":
        if has("Thrust|Bridge"): return {"Glutes": 1, "Hamstrings": .5}
        return {"Glutes": 1, "Abs": .5} if has("Plank") else {"Glutes": 1}
    if group == "abs": return {"Abs": 1}
    if n == "Hang Clean": return {"Back": .5, "Front thighs": .5, "Glutes": .5, "Shoulders": .5}
    if n == "Wall Ball": return {"Front thighs": 1, "Glutes": .5, "Shoulders": .5}
    return None   # cardio and burpees


# Page frame

MARK = '<svg viewBox="0 0 1024 1024" aria-hidden="true"><rect width="1024" height="1024" rx="230" fill="#0b0b0c"/><rect x="12" y="12" width="1000" height="1000" rx="220" fill="none" stroke="#6a6a70" stroke-width="20"/><path fill="#fff" d="M243.9 329.3 365.1 700C382.1 752.3 440 812 512 812s129.900-59.700 146.900-112l121.200-370.700c15.200-46.200-10.100-95.800-56.200-110.900-46.200-15.200-95.900 10.100-111 56.300l-1.100 3.600L512 634.600 412.200 278.300c-13.100-46.800-61.600-74.100-108.400-61-46.800 13.100-74.200 61.600-61 108.400z"/></svg>'


def store(place, label="Get Vortu"):
    if not CONFIG["APP_LIVE"]:
        return '<span class="soon">Coming soon to the App Store</span>'
    url = "https://apps.apple.com/app/id" + CONFIG["APP_ID"]
    if CONFIG["CAMPAIGN_PROVIDER"]:
        url += "?pt=%s&ct=%s&mt=8" % (CONFIG["CAMPAIGN_PROVIDER"], "site-" + place)
    return '<a class="btn" href="%s">%s</a>' % (e(url), label)


def app_box(place, title, text):
    return '<aside class="app"><img src="{up}assets/app/icon.webp" alt="" width="66" height="66" loading="lazy"><div><h2>%s</h2><p>%s</p></div>%s</aside>' % (title, text, store(place))


pages = []


def page(path, title, description, body, section="", crumbs=(), scripts=(), schema=(), image="assets/share.jpg", index=True):
    """path is "" for the landing page, otherwise "folder/…/"."""
    assert len(title) <= 65, (len(title), title)
    assert 70 <= len(description) <= 165, (len(description), description)
    up = "../" * path.count("/")
    url = SITE + "/" + path
    data = list(schema)
    trail = ""
    if crumbs:
        items = [("Vortu", "")] + list(crumbs)
        trail = '<nav class="crumbs wrap" aria-label="Breadcrumbs">' + " › ".join(
            '<a href="%s%s">%s</a>' % (up or "./", p, e(t)) if i < len(items) - 1 else "<span>%s</span>" % e(t) for i, (t, p) in enumerate(items)) + "</nav>"
        data.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + "/" + p} for i, (t, p) in enumerate(items)]})
    nav = "".join('<a href="%s%s"%s>%s</a>' % (up or "./", p, ' aria-current="true"' if section == p else "", t)
                  for p, t in (("tools/workout-plan-finder/", "Plans"), ("exercises/", "Exercises"), ("tools/", "Tools")))
    banner = '<meta name="apple-itunes-app" content="app-id=%s">' % CONFIG["APP_ID"] if CONFIG["APP_LIVE"] else ""
    text = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{'<link rel="canonical" href="' + url + '">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0b0c">
{banner}
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{up}assets/site.css">
{"".join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>" for d in data)}
</head>
<body>
<header class="top"><div class="wrap"><a class="logo" href="{up or './'}">{MARK}<b>Vortu</b></a><nav aria-label="Main">{nav}</nav></div></header>
{trail}
<main>
{body.replace("{up}", up)}
</main>
<footer><div class="wrap"><nav aria-label="Footer"><a href="{up or './'}">Vortu</a><a href="{up}tools/">Tools</a><a href="{up}exercises/">Exercises</a><a href="{up}splits/">Splits</a><a href="{up}support.html">Support</a><a href="{up}privacy.html">Privacy Policy</a><a href="{up}terms.html">Terms of Use</a></nav>
<p>The people in our pictures are AI-generated, not real athletes. This site has no analytics and sets no cookies. The advice here is general and doesn't replace a doctor; stop if something hurts.</p></div></footer>
{"".join('<script src="' + up + 'assets/' + s + '" defer></script>' for s in scripts)}
</body>
</html>
"""
    text = re.sub(r"\n{2,}", "\n", text)
    folder = os.path.join(ROOT, path)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(text)
    if index:
        pages.append(path)


def build_terms():
    """terms.html, in the plain style of the Privacy Policy: the text users agree to; the app opens this page."""
    text = open(os.path.join(SRC, "terms.txt"), encoding="utf-8").read()
    if hashlib.sha256(text.encode("utf-8")).hexdigest() != CONFIG["TERMS_FINGERPRINT"]:
        sys.exit("terms.txt changed: small or important? See TERMS_VERSION in config.py")
    date = datetime.date.fromisoformat(CONFIG["TERMS_VERSION"])
    if f"Last updated: {date:%B} {date.day}, {date.year}" not in text:
        sys.exit("The date in terms.txt isn't TERMS_VERSION")
    app = re.search(r'static let version = "([\d-]+)"', open(os.path.join(APP, "App", "TermsOfUse.swift"), encoding="utf-8").read())
    if not app or app.group(1) != CONFIG["TERMS_VERSION"]:
        sys.exit("TermsOfUse.version in the app isn't TERMS_VERSION: nobody would be asked to agree again")
    if re.search(r"\[[A-Z][A-Z ,]+\]", text):
        sys.exit("terms.txt still has a gap to fill in")

    def inline(s):
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(s, quote=False))
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
        s = re.sub(r"\b[\w.]+@[\w.]+\w", r'<a href="mailto:\g<0>">\g<0></a>', s)
        return s.replace("vortuapp.com/privacy.html", '<a href="privacy.html">vortuapp.com/privacy.html</a>')

    body, in_list = "", False
    for line in filter(None, map(str.strip, text.split("\n"))):
        if line.startswith("- ") != in_list:
            in_list = not in_list
            body += "<ul>\n" if in_list else "</ul>\n"
        if line.startswith("- "):
            body += f"<li>{inline(line[2:])}</li>\n"
        elif line.startswith("## "):
            body += f"\n<h2>{inline(line[3:])}</h2>\n"
        elif line.startswith("# "):
            body += "<h1>Terms of Use</h1>\n"
        elif line.startswith("Last updated"):
            body += f'<p class="muted">{inline(line)}</p>\n'
        else:
            body += f"<p>{inline(line)}</p>\n"
    body += "</ul>\n" if in_list else ""
    with open(os.path.join(ROOT, "terms.html"), "w", encoding="utf-8") as f:
        f.write(f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Terms of Use · Vortu Workouts</title><link rel="stylesheet" href="style.css"></head>
<body><main>
<p class="brand">VORTU<small>WORKOUTS</small></p>
{body}<nav><a href="index.html">Vortu</a><a href="support.html">Support</a><a href="privacy.html">Privacy Policy</a></nav>
</main></body>
</html>
""")


def exercise_card(x, why=""):
    img = '<img src="{up}assets/ex/%s-s.webp" alt="" width="62" height="62" loading="lazy">' % thumb(x)
    text = "<div><b>%s</b>%s</div>" % (e(name(x)), "<span>%s</span>" % e(why) if why else "")
    if slug_of(x):
        return '<a class="ex" href="{up}exercises/%s/">%s%s</a>' % (slug_of(x), img, text)
    return '<div class="ex">%s%s</div>' % (img, text)


# Exercises

def usage(x):
    """How the app's workouts use the exercise: (number of workouts, the most common sets × reps)."""
    count, forms = 0, collections.Counter()
    for w in WORKOUTS.values():
        found = [i for i in w["structure"]["proposed"]["items"] if i["exercise"] == x["key"]]
        count += bool(found)
        for i in found:
            reps = [s.get("reps") for s in i["sets"]]
            if all(reps) and len(reps) > 1:
                low, high = min(reps), max(reps)
                forms["%d sets of %s" % (len(reps), low if low == high else "%d to %d" % (low, high))] += 1
    return count, forms.most_common(1)[0][0] if forms else ""


def titled(s):
    """Title case that leaves RDL, EZ and V-bar alone."""
    return " ".join(w if w.isupper() else "-".join(p[:1].upper() + p[1:] for p in w.split("-")) for w in s.split())


def exercise_page(x, t):
    n, d = name(x), x["details"]["proposed"]
    for field in ("name", "description", "important", "details", "images"):
        if x[field]["status"] != "approved":
            sys.exit("%s: %s isn't approved" % (n, field))
    frames = [picture(x, f) for f in x["images"]["frames"]]
    used_images.update((f, "l") for f in frames)
    sentences = re.split(r"(?<=[.!?]) (?=[A-Z])", x["description"]["proposed"])
    bottle = [s for s in sentences if "water bottles" in s]
    steps = [s for s in sentences if s not in bottle]
    count, form = usage(x)
    aka = t["aka"]
    where = "Gym or home" if "home" in d["places"] else "Gym"
    group = next(m for m, part in muscles(x).items() if part == 1)
    main = t.get("main", group.lower() if group != "Front thighs" else "front of the thighs")
    weighted = "bodyweight" not in d["equipment"]
    in_app = "The app's workouts use it %d times, most often for %s." % (count, form) if count >= 3 and form else ""
    aka_text = "Also called: %s" % aka if aka else ""
    body = f"""<article class="wrap">
<h1>{e(n)}</h1>
<p class="lead text">{e(t["lead"])}</p>
<ol class="frames">{"".join('<li><img src="{up}assets/ex/%s.webp" alt="%s, position %d of %d" width="720" height="720"%s>%s</li>' % (f, e(n), i + 1, len(frames), "" if i else ' fetchpriority="high"', "<i>%d</i>" % (i + 1) if len(frames) > 1 else "") for i, f in enumerate(frames))}</ol>
<dl class="facts"><div><dt>Main muscle</dt><dd>{e(t["main"].capitalize() if "main" in t else group)}</dd></div>{"<div><dt>Also works</dt><dd>" + e(", ".join(t["helpers"])) + "</dd></div>" if t["helpers"] else ""}<div><dt>Equipment</dt><dd>{e(", ".join(EQUIPMENT[q] for q in d["equipment"]))}</dd></div><div><dt>Where</dt><dd>{where}</dd></div></dl>
{'<p class="soft small">' + e(aka_text) + "</p>" if aka_text else ""}
<div class="text">
<h2>How to do it</h2>
<ol class="steps">{"".join("<li>" + e(s) + "</li>" for s in steps)}</ol>
<div class="note"><p><b>Most important:</b> {e(x["important"]["proposed"])}</p></div>
{"<p>" + e(" ".join(bottle)) + "</p>" if bottle else ""}
<h2>Muscles worked</h2>
<p>{e("It mainly works the %s. %s" % (main, t["worked"]))}</p>
<h2>Common mistakes</h2>
<ul class="mist">{"".join("<li><b>%s</b>%s</li>" % (e(a), e(b)) for a, b in t["mistakes"])}</ul>
<h2>{"How much weight" if weighted else "How to make it easier or harder"}</h2>
<p>{e(t["load"])}</p>
{"<p>" + e(in_app) + "</p>" if in_app else ""}
{'<p><a href="{up}tools/1rm-calculator/">Work out your weights and warm-up sets</a></p>' if weighted else '<p><a href="{up}tools/weekly-sets-calculator/">Check your weekly sets per muscle</a></p>'}
{"".join("<h2>%s</h2><p>%s</p>" % (e(q), e(a)) for q, a in t["qa"])}
{in_splits(x)}
</div>
<h2>What to do instead</h2>
<div class="grid">{"".join(exercise_card(BY_NAME[s], why) for s, why in t["swaps"])}</div>
{app_box(t["slug"], "Log it in a tap", "Vortu puts %s into a ready plan, shows the photos during your set and remembers last time’s weight." % ("push-ups" if n == "Push-Up" else "the right exercises"))}
</article>"""
    title = "%s: How To, Mistakes, Weight | Vortu" % n
    if aka and aka.lower() not in n.lower() and n.lower() not in aka.lower():
        longer = "%s (%s): Form and Mistakes" % (n, titled(aka))
        title = longer if len(longer) <= 65 else title
    if not weighted and title.endswith("Weight | Vortu"):
        title = "%s: How To, Muscles, Mistakes | Vortu" % n
    if len(title) > 65:
        title = "%s: Form and Mistakes | Vortu" % n
    photos = "step-by-step photos" if len(frames) > 1 else "a photo"
    amount_text = "how much weight to use" if weighted else "how to make it easier or harder"
    plain = n.lower().replace("ez-bar", "EZ-bar").replace("smith", "Smith").replace("romanian", "Romanian")
    description = "How to do the %s with %s: form, muscles worked, three common mistakes and their fixes, %s." % (plain, photos, amount_text)
    if len(description) > 165:
        description = "%s with %s: form, muscles worked, three common mistakes, %s." % (n, photos, amount_text)
    page("exercises/%s/" % t["slug"], title, description, body, "exercises/", [("Exercises", "exercises/"), (n, "exercises/%s/" % t["slug"])])


def exercises_index():
    parts = []
    for key, title in GROUPS:
        items = [BY_NAME[n] for n in TEXTS if BY_NAME[n]["details"]["proposed"]["muscleGroup"] == key]
        parts.append('<h2 id="%s">%s</h2><div class="grid">%s</div>' % (key, title, "".join(exercise_card(x) for x in items)))
    body = f"""<div class="wrap">
<h1>Exercises</h1>
<p class="lead text">{len(TEXTS)} gym and home exercises in photos: how to do them, which muscles work, what usually goes wrong, how much weight to start with and what to do instead.</p>
{"".join(parts)}
{app_box("exercises", "%d exercises in your pocket" % len(SHOWN), "The Vortu app has them all, sorted by muscle and equipment, with your weights and records next to each one.")}
</div>"""
    page("exercises/", "Gym Exercises in Photos: Form, Mistakes, Weights | Vortu",
         "%d exercises for chest, back, legs, shoulders, arms and abs in step-by-step photos, with common mistakes, starting weights and alternatives." % len(TEXTS),
         body, "exercises/", [("Exercises", "exercises/")])


# Plans: week 1 only

def amount(sets, circuit):
    unit = "seconds" if "seconds" in sets[0] else "reps"
    values = [s[unit] for s in sets]
    same = len(set(values)) == 1
    if unit == "seconds":
        text = lambda v: "%d min" % (v // 60) if v >= 60 and v % 60 == 0 else "%d s" % v
        return text(values[0]) if circuit or len(values) == 1 else "%d × %s" % (len(values), text(values[0]))
    if circuit:
        return "%d reps" % values[0] if same else "%d, %d, %d … %d" % (values[0], values[1], values[2], values[-1])
    return "%d × %d" % (len(values), values[0]) if same else ", ".join(map(str, values))


def pause(seconds):
    return "%d min" % (seconds // 60) if seconds >= 60 and seconds % 60 == 0 else "%d s" % seconds


def week_one(plan):
    result = []
    for key in plan["workouts"]["keys"][:plan["details"]["proposed"]["workoutsPerWeek"]]:
        w = WORKOUTS[key]
        s = w["structure"]["proposed"]
        rest, circuit = s["rest"], s["format"] == "circuit"
        if circuit:
            rounds = len(s["items"][0]["sets"])
            how = "One round in this order." if rounds == 1 else "%d rounds in this order." % rounds
            pauses = [pause(rest["exercise"]) + " between exercises"] if rest.get("exercise") else []
            pauses += [pause(rest["round"]) + " between rounds"] if rest.get("round") and rounds > 1 else []
            how += " Rest " + ", ".join(pauses) + "." if pauses else ""
        else:
            how = "All sets of one exercise, then the next."
            if any(i["superset"] for i in s["items"]):
                how += " Same letter: a superset, so take turns with no rest in between."
            how += " Rest %s between sets and %s between exercises." % (pause(rest["set"]), pause(rest["exercise"])) if rest.get("set") else " Rest 1 to 3 minutes between sets."
            if rest.get("superset"):
                how += " Rest %s after each round of a superset." % pause(rest["superset"])
        items, position = [], collections.Counter()
        for i in s["items"]:
            label = ""
            if not circuit and i["superset"]:
                position[i["superset"]] += 1
                label = "%s%d" % ("ABCDEFGH"[i["superset"] - 1], position[i["superset"]])
            x = SHOWN[i["exercise"]]
            thumb(x)
            items.append([i["exercise"], amount(i["sets"], circuit) + ("<br>each side" if i["perSide"] else ""), label])
        result.append({"name": w["name"]["proposed"], "how": how, "items": items})
    return result


# Split pages: week 1 of three plans, counted per muscle, and a general example next to each

VERDICT = {"none": "none yet", "low": "very little", "some": "enough to maintain or start", "good": "a good amount", "high": "a lot, watch your recovery"}


def split_plan(t):
    return next(p for p in PLANS if p["key"] == t["plan"])


def split_url(t):
    return "{up}splits/%s/" % t["slug"]


def split_sets(t):
    total = collections.Counter()
    for key in split_plan(t)["workouts"]["keys"][:t["days"]]:
        for i in WORKOUTS[key]["structure"]["proposed"]["items"]:
            for m, part in (muscles(SHOWN[i["exercise"]]) or {}).items():
                total[m] += part * len(i["sets"])
    return total


def number(n):
    return "%g" % n


def muscle_bars(total):
    rows = []
    for m in MUSCLES:
        n = total[m]
        verdict = "none" if not n else "low" if n < 5 else "some" if n < 10 else "good" if n <= 20 else "high"
        rows.append('<li><div class="name"><b>%s</b><span>%s sets · %s</span></div><div class="track"><i style="width:%s%%"></i><u></u></div></li>' % (m, number(n), VERDICT[verdict], number(min(100, n * 4))))
    return '<ul class="bars">%s</ul>' % "".join(rows)


def day_block(title, how, rows):
    """rows: (exercise, amount, number of sets). The empty boxes are for writing the weights down on paper."""
    items = []
    for x, text, sets in rows:
        link = '<a href="{up}exercises/%s/">%s</a>' % (slug_of(x), e(name(x))) if slug_of(x) else e(name(x))
        items.append('<li><img src="{up}assets/ex/%s-s.webp" alt="" width="48" height="48" loading="lazy"><div>%s</div><span>%s</span><i class="paper">%s</i></li>' % (thumb(x), link, text, "<b></b>" * (min(sets, 5) if sets > 1 else 0)))
    return '<div class="day"><h3>%s</h3>%s<ol>%s</ol></div>' % (e(title), '<p class="soft small" style="margin:0">%s</p>' % how if how else "", "".join(items))


def in_splits(x):
    """Where the split pages use this exercise."""
    found = []
    for t in SPLITS:
        for day, key in enumerate(split_plan(t)["workouts"]["keys"][:t["days"]]):
            if any(i["exercise"] == x["key"] for i in WORKOUTS[key]["structure"]["proposed"]["items"]):
                found.append('<a href="%s">the %d-day split</a> (day %d)' % (split_url(t), t["days"], day + 1))
                break
    return "<p>You can see it in a full week in %s.</p>" % (" and ".join([", ".join(found[:-1]), found[-1]]) if len(found) > 1 else found[0]) if found else ""


def split_cards(skip=None):
    return '<div class="grid three">%s</div>' % "".join(
        '<a class="card" href="%s"><h3>%s</h3><p>%s</p></a>' % (split_url(t), "%d-day split" % t["days"], e(t["card"])) for t in SPLITS if t is not skip)


def split_page(t):
    plan, total = split_plan(t), split_sets(t)
    d, keys = plan["details"]["proposed"], plan["workouts"]["keys"]
    if d["workoutsPerWeek"] != t["days"]:
        sys.exit("%s: the plan has %d days now" % (t["slug"], d["workoutsPerWeek"]))
    filled = lambda s: s.format_map(dict(SPLIT_TEXTS["RESEARCH"], **{m: number(total[m]) for m in MUSCLES}))
    upper = lambda s: s[:1].upper() + s[1:]
    prose = lambda s: re.sub(r"(^|[.!?] )(<a [^>]*>)a ", r"\1\2A ", filled(s))   # a study that opens a sentence
    days = []
    for n, (day, key) in enumerate(zip(week_one(plan), keys)):
        source = WORKOUTS[key]["structure"]["proposed"]["items"]
        days.append(day_block("Day %d · %s: %s" % (n + 1, t["when"][n], day["name"]), "", [(SHOWN[i[0]], i[1], len(s["sets"])) for i, s in zip(day["items"], source)]))
    example = t["example"]
    sample = "".join(day_block(title, "", [(BY_NAME[n], amount, int(amount.split(" ")[0])) for n, amount in rows]) for title, rows in example["days"])
    weeks = len(keys) // t["days"]
    body = f"""<article class="wrap split">
<h1>{t["days"]}-day workout split</h1>
<p class="lead text">{prose(t["lead"])}</p>
<img class="cover" src="{{up}}assets/plans/{plan["key"].replace("-male", "")}.webp" alt="" width="960" height="480" fetchpriority="high">
<dl class="facts"><div><dt>Days a week</dt><dd>{t["days"]}</dd></div><div><dt>Level</dt><dd>{d["level"].title()}</dd></div><div><dt>Time</dt><dd>{upper(t["minutes"])}</dd></div><div><dt>Where</dt><dd>Gym</dd></div></dl>
<section class="week"><div class="head"><h2>The full week</h2><button class="btn quiet" type="button" onclick="print()">Print or save as PDF</button></div>
<p class="soft">Do all sets of one exercise, then the next. Rest 1 to 3 minutes between sets. The numbers are reps for each set.</p>
{"".join(days)}</section>
<div class="text">
<p>You can repeat this week for six to eight weeks and add weight as you go. In the Vortu app the plan has {weeks} different weeks, so the exercises change. Week 1 is free there too; the others are part of Vortu Pro.</p>
<h2>Who it suits</h2>
<p>{prose(t["suits"])}</p>
<h2>Which days</h2>
<p>{prose(t["schedule"])}</p>
<h2>{e(t["run_title"])}</h2>
<ul class="mist plain">{"".join("<li>%s</li>" % prose(r) for r in t["run"])}</ul>
<h2>Sets per muscle in this week</h2>
<p>{prose(t["sets"])}</p>
</div>
{muscle_bars(total)}
<p class="soft small">The line marks 10 sets a week. A set counts as one for the main muscle and as half for a muscle that helps. <a href="{{up}}tools/weekly-sets-calculator/#{plan["key"].replace("-male", "")}">Open this week in the calculator</a> to add or remove exercises.</p>
<h2>{e(example["title"])}</h2>
<p class="text">{e(example["intro"])} This is a general example, not one of the plans in the app.</p>
<div class="days">{sample}</div>
<div class="text">
{"".join("<h2>%s</h2><p>%s</p>" % (e(q), prose(a)) for q, a in t["qa"])}
</div>
<h2>Other splits and tools</h2>
{split_cards(t)}
<p><a href="{{up}}tools/workout-plan-finder/">Not sure? Answer four questions and get a plan</a></p>
{app_box(t["slug"], "Take this split to the gym", "Vortu opens today’s workout, counts your rest and fills in last time’s weights. Week 1 of every plan is free.")}
</article>"""
    page("splits/%s/" % t["slug"], t["title"], t["description"], body, "tools/workout-plan-finder/",
         [("Workout splits", "splits/"), ("%d days" % t["days"], "splits/%s/" % t["slug"])])


def splits_index():
    hub = SPLIT_TEXTS["HUB"]
    prose = lambda s: re.sub(r"(^|[.!?] )(<a [^>]*>)a ", r"\1\2A ", s.format_map(SPLIT_TEXTS["RESEARCH"]))
    totals = [split_sets(t) for t in SPLITS]
    row = lambda title, values: "<tr><td><b>%s</b></td>%s</tr>" % (title, "".join("<td>%s</td>" % v for v in values))
    table = (row("Level", [split_plan(t)["details"]["proposed"]["level"].title() for t in SPLITS])
             + row("Time per workout", [t["minutes"].replace("about ", "≈ ").replace(" minutes", " min") for t in SPLITS])
             + '<tr><th colspan="4">Sets a week</th></tr>'
             + "".join(row(m, [number(s[m]) for s in totals]) for m in ("Chest", "Back", "Shoulders", "Front thighs", "Hamstrings", "Biceps", "Triceps")))
    body = f"""<div class="wrap">
<h1>Workout splits for 2, 3 or 4 days</h1>
<p class="lead text">{hub["lead"]}</p>
{split_cards()}
<h2>Side by side</h2>
<div class="scroll"><table class="compare"><thead><tr><th></th>{"".join('<th><a href="%s">%s</a></th>' % (split_url(t), t["short"]) for t in SPLITS)}</tr></thead><tbody>{table}</tbody></table></div>
<p class="soft small">Sets in week 1 of each plan. Where a muscle only helps, a set counts as half.</p>
<div class="text">
{"".join("<h2>%s</h2><p>%s</p>" % (e(q), prose(a)) for q, a in hub["text"])}
<p><a class="btn quiet" href="{{up}}tools/workout-plan-finder/">Find my plan</a></p>
</div>
{app_box("splits", "All three are in the app", "Vortu runs the plan for you: today’s workout, the rest timer and last time’s weights. Week 1 is free.")}
</div>"""
    page("splits/", hub["title"], hub["description"], body, "tools/workout-plan-finder/", [("Workout splits", "splits/")])


def plan_kind(plan):
    key = plan["key"]
    return "home" if key.startswith("home") else "hiit" if key.startswith("hiit") else "fatBurning" if key.startswith("fat") else "program"


def plan_data():
    result = []
    for plan in PLANS:
        d = plan["details"]["proposed"]
        result.append({"id": plan["key"].replace("-male", ""), "name": plan["name"]["proposed"], "kind": plan_kind(plan), "level": d["level"], "days": d["workoutsPerWeek"],
                       "weeks": len(plan["workouts"]["keys"]) // d["workoutsPerWeek"], "summary": plan["summary"]["proposed"], "week1": week_one(plan)})
    return result


def embedded(data):
    return '<script type="application/json" id="data">%s</script>' % json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def chips(field, legend, options, chosen):
    return '<fieldset><legend>%s</legend><div class="chips">%s</div></fieldset>' % (legend, "".join(
        '<label><input type="radio" name="%s" value="%s"%s><span>%s</span></label>' % (field, v, " checked" if v == chosen else "", t) for v, t in options))


TOOLS = [
    ("workout-plan-finder", "Workout plan finder", "Four questions, one ready plan with every exercise, set and rep of week 1."),
    ("1rm-calculator", "1RM and working weights", "Your max from one hard set, then the weights, warm-up and plates for the whole exercise."),
    ("weekly-sets-calculator", "Weekly sets per muscle", "Add your exercises and see which muscles get too little work."),
]


def application(title, slug, description):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": title, "url": "%s/tools/%s/" % (SITE, slug), "description": description,
            "applicationCategory": "HealthApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def other_tools(slug):
    return '<h2>More tools</h2><div class="grid three">%s</div>' % "".join('<a class="card" href="{up}tools/%s/"><h3>%s</h3><p>%s</p></a>' % t for t in TOOLS if t[0] != slug)


def tool_page(slug, title, description, h1, lead, body, scripts):
    page("tools/%s/" % slug, title, description, '<div class="wrap"><h1>%s</h1><p class="lead text">%s</p>%s</div>' % (h1, lead, body + other_tools(slug)),
         "tools/workout-plan-finder/" if slug == "workout-plan-finder" else "tools/", [("Tools", "tools/"), (h1, "tools/%s/" % slug)],
         ["logic.js"] + scripts, [application(h1, slug, description)])


def finder(plans):
    ids = sorted({i[0] for p in plans for w in p["week1"] for i in w["items"]})
    data = {"plans": [{**plan, "week1": [{**w, "items": [[web_key(SHOWN[i[0]]), *i[1:]] for i in w["items"]]} for w in plan["week1"]]} for plan in plans],
            "exercises": {web_key(SHOWN[k]): [name(SHOWN[k]), slug_of(SHOWN[k]), preview(SHOWN[k])] for k in ids}}
    place = {"program": "Gym", "fatBurning": "Gym", "hiit": "Gym", "home": "Home"}
    rows = "".join("<tr><td><b>%s</b></td><td>%s</td><td>%d</td><td>%d</td><td>%s</td></tr>" % (p["name"], p["level"].title(), p["days"], p["weeks"], place[p["kind"]]) for p in plans)
    body = f"""<form class="tool" id="tool">
{chips("goal", "What do you want most?", [("muscle", "Build muscle"), ("fatLoss", "Lose fat"), ("fitness", "Get fit")], "muscle")}
{chips("place", "Where do you train?", [("gym", "Gym"), ("home", "Home")], "gym")}
{chips("level", "How long have you been training?", [("beginner", "Less than 6 months"), ("intermediate", "6 months to 2 years"), ("advanced", "Over 2 years")], "beginner")}
{chips("days", "How many days a week?", [("2", "2"), ("3", "3"), ("4", "4"), ("5", "5 or more")], "3")}
<button class="btn" type="submit">Show my plan</button>
</form>
<div class="out" id="out" aria-live="polite" hidden></div>
<noscript><p class="note">The finder needs JavaScript. The table below lists every plan.</p></noscript>
<div class="text">
<h2>How the match works</h2>
<p>Level comes first. A beginner who picks four days still gets a beginner plan, because hard sessions you can't recover from slow you down. The number of days can only make the plan easier, never harder.</p>
<p>At home you get circuits that use your own weight. A sturdy chair or a step helps. Interval plans need some gym equipment, so they are offered only as a second option.</p>
<h2>Which split fits how many days?</h2>
<p><b><a href="{{up}}splits/2-day-workout-split/">Two days</a>:</b> full body both times, so the main lifts come up twice a week. <b><a href="{{up}}splits/3-day-workout-split/">Three days</a>:</b> chest, back and legs on separate days, each with a smaller muscle. <b><a href="{{up}}splits/4-day-workout-split/">Four days</a>:</b> the same idea with more room for shoulders and arms. More days only help if you can keep them up for months.</p>
</div>
<h2>All plans</h2>
<div class="scroll"><table><thead><tr><th>Plan</th><th>Level</th><th>Days a week</th><th>Weeks</th><th>Where</th></tr></thead><tbody>{rows}</tbody></table></div>
{app_box("plan-finder", "Take the plan with you", "The Vortu app opens today’s workout, counts your rest and remembers every weight. Week 1 of every plan is free.")}
{embedded(data)}"""
    tool_page("workout-plan-finder", "Workout Plan Finder: Free Gym or Home Plan | Vortu",
              "Answer four questions and get a ready workout plan for the gym or home, with every exercise, set and rep of week 1. Free, no sign-up.",
              "Workout plan finder", "Tell us your goal, place, experience and days. You get a ready plan with every exercise, set and rep of the first week. No email, no sign-up.", body, ["finder.js"])


def orm():
    select = lambda i, options, chosen: '<select id="%s">%s</select>' % (i, "".join('<option value="%s"%s>%s</option>' % (v, " selected" if v == chosen else "", t) for v, t in options))
    body = f"""<form class="tool" id="tool">
{chips("unit", "Units", [("kg", "kg"), ("lb", "lb")], "kg")}
<div class="fields">
<label class="field"><span>Weight you lifted</span><input id="weight" type="text" inputmode="decimal" value="80" autocomplete="off"></label>
<label class="field"><span>Reps (1 to 12)</span><input id="reps" type="number" inputmode="numeric" min="1" max="12" value="6"></label>
<label class="field"><span>Bar</span><select id="bar"></select></label>
</div>
<p class="note alert" id="entered" role="status" hidden></p>
<div id="out"><div aria-live="polite"><p class="soft" style="margin:0">Your estimated one-rep max</p><p class="big" id="max"></p><p class="soft small" id="range"></p></div>
<div id="weights"><h2>Your weights for this exercise</h2>
<div class="fields">
<label class="field"><span>Sets</span>{select("sets", [(str(n), str(n)) for n in range(1, 7)], "3")}</label>
<label class="field"><span>Reps per set</span>{select("target", [(str(n), str(n)) for n in (3, 4, 5, 6, 8, 10, 12, 15)], "8")}</label>
<label class="field"><span>Reps left in the tank</span>{select("spare", [("0", "0, all out"), ("1", "1"), ("2", "2, a good default"), ("3", "3, easier")], "2")}</label>
</div>
<p class="note alert" id="heavy" role="status" hidden></p>
<div id="sets-table"><p class="small">These weights are estimates. The calculator can’t assess your technique, fatigue or health. If you’re unsure, start lighter.</p>
<div class="scroll"><table><thead><tr><th>Set</th><th>Reps</th><th>Weight</th><th>Plates on each side</th></tr></thead><tbody id="plan"></tbody></table></div></div></div>
<div id="most"><h2>Most weight for each number of reps</h2>
<div class="scroll"><table><thead><tr><th>Reps</th><th>About</th><th>Of your max</th></tr></thead><tbody id="table"></tbody></table></div></div></div>
</form>
<div class="text">
<h2>How to use it</h2>
<p>Take your last hard set of 3 to 8 reps, one where you had almost nothing left. Enter the weight and reps. Set your next workout up with two reps in the tank: you train hard, and your form holds until the last set.</p>
<p>For dumbbells, enter one dumbbell and choose “No bar”. For machines, do the same with the number on the stack.</p>
<h2>How is the one-rep max calculated?</h2>
<p>With the Epley formula: weight × (1 + reps ÷ 30). For 80 kg × 6 that gives 80 × 1.2 = 96 kg. The Vortu app uses the same one. Brzycki, the other common formula, is weight × 36 ÷ (37 − reps), here about 93 kg. The two are close up to about 10 reps and drift apart after that.</p>
<h2>Should I test my real max?</h2>
<p>Most people don't need to. A hard set of 3 to 5 reps tells you nearly the same with less risk. If you do test it, use a rack with safety arms or a spotter, and only on lifts you know well.</p>
<h2>Why warm-up sets?</h2>
<p>They let you practise the movement and get used to the weight without tiring you. The heavier the working weight, the more steps you need; for light exercises one warm-up set is enough.</p>
</div>
{app_box("1rm", "Your max, without the math", "Vortu estimates your one-rep max from every set you log and shows how it changes over the months.")}"""
    tool_page("1rm-calculator", "1RM Calculator: Max, Working Weights, Plates | Vortu",
              "Estimate your one-rep max from one hard set, then get working weights, warm-up sets and the plates for each side of the bar. In kg and lb.",
              "1RM calculator", "One hard set is enough to estimate your one-rep max. Then see what to put on the bar for the whole exercise, warm-up and plates included.", body, ["orm.js"])


def weekly_sets(plans):
    exercises = [[name(x), muscles(x)] for x in SHOWN.values() if muscles(x)]
    exercises.sort()
    known = {n for n, _ in exercises}
    ready = {}
    for plan in plans:
        if plan["kind"] in ("program", "fatBurning"):
            source = next(p for p in PLANS if p["key"] == plan["id"] + "-male")
            count = collections.Counter()
            for key in source["workouts"]["keys"][:plan["days"]]:
                for i in WORKOUTS[key]["structure"]["proposed"]["items"]:
                    if name(SHOWN[i["exercise"]]) in known:
                        count[(name(SHOWN[i["exercise"]]), len(i["sets"]))] += 1
            ready[plan["id"]] = [[n, sets, times] for (n, sets), times in count.items()]
    options = "".join('<option value="%s">%s</option>' % (p["id"], p["name"]) for p in plans if p["id"] in ready)
    body = f"""<div class="tool">
<label class="field" style="margin-bottom:20px"><span>Start from a ready plan (optional)</span><select id="load"><option value="">Choose a plan</option>{options}</select></label>
<div id="rows"></div>
<datalist id="names">{"".join('<option value="%s">' % e(n) for n, _ in exercises)}</datalist>
<div class="row" style="margin-top:14px"><button class="btn" type="button" id="add">Add exercise</button><button class="btn quiet" type="button" id="clear">Clear</button></div>
</div>
<div class="out"><h2>Your week</h2><p id="help" aria-live="polite"></p><ul class="bars" id="bars"></ul><p class="soft small">The line marks 10 sets a week.</p></div>
<div class="text">
<h2>How many sets per muscle per week?</h2>
<p>More sets build more muscle, but each extra set adds less than the one before. A <a href="https://pubmed.ncbi.nlm.nih.gov/27433992/">2017 review of 15 studies</a> found that muscle growth rose with weekly sets, comparing fewer than 5, 5 to 9, and 10 or more. A <a href="https://pubmed.ncbi.nlm.nih.gov/41343037/">2026 analysis of 67 studies</a> found the same rise with diminishing returns.</p>
<p>In practice: start with 5 to 10 hard sets per muscle a week. Go toward 10 to 20 for the muscles you care about most, if you sleep well and your weights still go up. The upper number is a common coaching rule, not a hard limit from research.</p>
<h2>Why do some sets count as half?</h2>
<p>In a bench press the chest does the main work and the triceps helps. We count one set for the chest and half a set for the triceps and shoulders. In the 2026 analysis this way of counting matched the results of the studies best.</p>
<h2>Which sets count?</h2>
<p>Only hard ones, where you could do no more than about three extra reps. Warm-up sets don't count. Cardio and burpees aren't in the list for the same reason.</p>
<h2>What if one muscle is too low?</h2>
<p>Add two or three sets for it on a day when you train it anyway, and keep that for a few weeks. If your total time is limited, take the sets from a muscle that is above 20.</p>
</div>
{app_box("weekly-sets", "Plans with the sets already counted", "Vortu gives you ready splits for two, three or four days, and logs each set in a tap.")}
{embedded({"muscles": MUSCLES, "exercises": exercises, "plans": ready})}"""
    tool_page("weekly-sets-calculator", "Weekly Sets per Muscle Calculator | Vortu",
              "Add your exercises and see how many sets each muscle gets per week, with helper muscles counted as half. Find what you train too little.",
              "Weekly sets per muscle", "Add the exercises you do in a week. You see how many sets each muscle really gets, and which ones you forget.", body, ["sets.js"])


def tools_index():
    cards = "".join('<a class="card" href="{up}tools/%s/"><h3>%s</h3><p>%s</p></a>' % t for t in TOOLS)
    page("tools/", "Free Gym Tools: Plan Finder, 1RM, Weekly Sets | Vortu",
         "Free tools for lifters: a workout plan finder, a 1RM calculator with warm-up sets and plates, and a weekly sets per muscle calculator.",
         f'<div class="wrap"><h1>Free gym tools</h1><p class="lead text">Made for the gym floor: they open fast, work on a phone and ask for no email.</p><div class="grid three">{cards}</div>{app_box("tools", "All of this in one app", "Plans, weights, rest timer and progress: Vortu does the math while you train.")}</div>',
         "tools/", [("Tools", "tools/")])


# Landing page

def landing(plans):
    popular = ["Barbell Bench Press", "Barbell Romanian Deadlift", "Wide-Grip Lat Pulldown", "Seated Leg Press", "Dumbbell Lateral Raise", "Hammer Curl"]
    shots = [("session", "Log a set in a tap", "Last time's weight and reps are already filled in. A rest timer counts your breaks."),
             ("exercise", "See every move", "%d exercises in step-by-step photos with one cue that matters most." % len(SHOWN)),
             ("history", "Watch it add up", "Every workout stays in your history. Progress charts and records are part of Vortu Pro.")]
    body = f"""<section class="hero"><div class="wrap"><div class="copy"><h1>Train with a plan.</h1><p>Vortu is a workout app for iPhone. Ready plans for the gym and for home, every exercise in photos, and each set logged in a tap.</p><div class="row">{store("home")}<a class="btn quiet" href="{{up}}tools/workout-plan-finder/">Find my plan</a></div></div><div class="phone"><img src="{{up}}assets/app/today.webp" alt="Vortu on iPhone: today's workout from the Three-Day Split plan" width="660" height="1434" fetchpriority="high"></div></div></section>
<div class="wrap">
<h2>Free tools, no app needed</h2>
<div class="grid three">{"".join('<a class="card" href="{up}tools/%s/"><h3>%s</h3><p>%s</p></a>' % t for t in TOOLS)}</div>
<h2>How many days can you train?</h2>
{split_cards()}
<h2>In the app</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(250px,1fr))">{"".join('<div class="card" style="overflow:hidden;padding-bottom:0"><h3>%s</h3><p style="margin-bottom:20px">%s</p><div class="phone" style="max-width:220px;max-height:330px"><img src="{up}assets/app/%s.webp" alt="" width="660" height="1434" loading="lazy"></div></div>' % (t, d, i) for i, t, d in shots)}</div>
<h2>Learn an exercise</h2>
<div class="grid">{"".join(exercise_card(BY_NAME[n]) for n in popular)}</div>
<p><a href="{{up}}exercises/">All {len(TEXTS)} exercises</a></p>
<div class="text">
<h2>What is free?</h2>
<p>Week 1 of every plan, logging your workouts, the exercise library, your history and reminders. Vortu Pro opens every week of every plan, single workouts, progress charts and records, and your own plans. If you haven't had a free trial before, the yearly subscription starts with 7 days free.</p>
<h2>Your data stays on your iPhone</h2>
<p>There is no account, no ads and no tracking. The app works offline. It speaks English, German, Spanish, French, Italian, Norwegian, Portuguese and Russian.</p>
</div>
{app_box("home-bottom", "Vortu for iPhone", "Pick a plan for your goal and start your first workout today.")}
</div>"""
    schema = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Vortu", "url": SITE + "/"}]
    if CONFIG["APP_LIVE"]:
        schema.append({"@context": "https://schema.org", "@type": "MobileApplication", "name": "Vortu", "operatingSystem": "iOS 26",
                       "applicationCategory": "HealthApplication", "url": "https://apps.apple.com/app/id" + CONFIG["APP_ID"],
                       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
    page("", "Vortu: Gym and Home Workout Plans for iPhone", "Ready workout plans for the gym and home, every exercise in photos and each set logged in a tap. Plus free tools: plan finder, 1RM and weekly sets.", body, schema=schema)


# Files

def run(*command):
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def assets(plans):
    out = os.path.join(ROOT, "assets")
    for folder in ("ex", "app", "plans"):
        os.makedirs(os.path.join(out, folder), exist_ok=True)
    for file in ("site.css", "logic.js", "finder.js", "orm.js", "sets.js"):
        shutil.copyfile(os.path.join(SRC, file), os.path.join(out, file))
    with open(os.path.join(out, "icon.svg"), "w") as f:
        f.write(MARK.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
    jobs, wanted = [], set()
    for image, size in used_images:
        target = "ex/%s%s.webp" % (image, "-s" if size == "s" else "")
        jobs.append((os.path.join(CONTENT, "Images", PICTURES[image]), target, "720" if size == "l" else "160", "720" if size == "l" else "160", "78"))
    for plan in plans:
        cover = next(p for p in PLANS if p["key"] == plan["id"] + "-male")["cover"]["file"]
        jobs.append((os.path.join(CONTENT, "WorkoutCovers", cover), "plans/%s.webp" % plan["id"], "960", "0", "74"))
    icon = os.path.join(APP, "Assets.xcassets", "AppIcon.appiconset", "AppIcon.png")
    shots = os.path.join(os.path.dirname(ROOT), "Workouts-research", "screenshots")
    jobs.append((icon, "app/icon.webp", "180", "180", "88"))
    for i in ("1-today", "2-session", "4-exercise", "6-history"):
        jobs.append((os.path.join(shots, "raw2", i + ".png"), "app/%s.webp" % i[2:], "660", "0", "82"))
    wanted = {job[1] for job in jobs}

    def convert(job):
        source, target, width, height, quality = job
        path = os.path.join(out, target)
        if not os.path.exists(path) or os.path.getmtime(path) < os.path.getmtime(source):
            run("cwebp", "-quiet", "-q", quality, "-resize", width, height, source, "-o", path)
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(convert, jobs))
    for folder in ("ex", "app", "plans"):   # only our own generated folders
        for file in os.listdir(os.path.join(out, folder)):
            if "%s/%s" % (folder, file) not in wanted:
                os.remove(os.path.join(out, folder, file))
    if not os.path.exists(os.path.join(out, "share.jpg")):
        sys.exit("assets/share.jpg is missing: make it from _src/share.html (1200 × 630)")
    if not os.path.exists(os.path.join(out, "apple-touch-icon.png")):
        run("sips", "-Z", "180", icon, "--out", os.path.join(out, "apple-touch-icon.png"))


def extras():
    urls = "".join("<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>\n" % (SITE, p, CONFIG["LAST_UPDATED"]) for p in pages)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    # GitHub Pages shows it at any address, so its links are absolute.
    with open(os.path.join(ROOT, "404.html"), "w") as f:
        f.write('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | Vortu</title><link rel="stylesheet" href="%s/assets/site.css"></head><body><main class="wrap"><h1>This page isn’t here</h1><p class="lead">The address may have changed.</p><div class="row"><a class="btn" href="%s/">Vortu</a><a class="btn quiet" href="%s/exercises/">Exercises</a><a class="btn quiet" href="%s/tools/">Tools</a></div></main></body></html>\n' % (SITE, SITE, SITE, SITE))


def check():
    """Every link and picture on every page exists, and every page has one h1."""
    problems = []
    for path in pages:
        folder = os.path.join(ROOT, path)
        text = open(os.path.join(folder, "index.html"), encoding="utf-8").read()
        if text.count("<h1") != 1 or "{up}" in text or "{{" in text:
            problems.append("%s: broken template" % path)
        for link in re.findall(r'(?:href|src)="([^"#]+)"', text.split('<script type="application/json"')[0]):
            if link.startswith(("http", "mailto:")):
                continue
            target = os.path.normpath(os.path.join(folder, link))
            if not (os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html"))):
                problems.append("%s → %s" % (path or "/", link))
    for file in KEEP:
        if not os.path.isfile(os.path.join(ROOT, file)):
            problems.append(file + " is gone")
    if problems:
        sys.exit("\n".join(problems))


def main():
    plans = plan_data()
    for n, t in TEXTS.items():
        exercise_page(BY_NAME[n], t)
    exercises_index()
    for t in SPLITS:
        split_page(t)
    splits_index()
    finder(plans)
    orm()
    weekly_sets(plans)
    tools_index()
    landing(plans)
    assets(plans)
    extras()
    build_terms()
    check()
    print("%d pages, %d exercises shown in the app, %d pictures" % (len(pages), len(SHOWN), len(used_images)))


main()
