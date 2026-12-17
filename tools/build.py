"""Builds the support page and privacy policy for each app from the list below. The home page is
hand-written in index.html. Edit APPS (or CONTACT) and run `python3 tools/build.py`."""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDIO = "Beautiful Distraction"
CONTACT = "paulmessenger@hotmail.com"   # the support address, unless an app has its own "contact"
UPDATED = "16 October 2026"

APPS = [
    {
        "slug": "watch-toys",
        "name": "Watch Toys",
        "tagline": "Tactile toys and little games for iPhone and Apple Watch.",
        "status": None,
        "store": "https://apps.apple.com/app/id6840041097",
        "updated": "15 December 2026",
        "help": [
            ("What does it cost?", "Watch Toys is a one-off purchase from the App Store. Every toy is included, plus every "
                                   "toy added later. No ads, no subscription and no in-app purchases."),
            ("Is the Apple Watch app included?", "Yes, it's part of the same purchase. If it isn't on your watch, open the Watch app "
                                                 "on your iPhone, scroll down to Watch Toys and tap Install."),
            ("New device or deleted the app?", "Download it again from the App Store at no charge, signed in with the "
                                               "Apple Account you bought it with. Family Sharing is included."),
            ("Haptics feel too weak or too strong", "Open Settings on the home screen and choose Haptics (Off, Soft, Normal "
                                                     "or Strong). Each toy also has its own settings behind the gear button."),
        ],
        "privacy": [
            ("No data collected", "Watch Toys doesn't collect, store or share any personal data. There is no account, "
                                  "no analytics, no advertising and no tracking."),
            ("What stays on your devices", "Your settings and scores (such as bubbles popped and your best memory sequence) "
                                           "are kept only on your iPhone and Apple Watch. Some toys use the motion sensors so they can "
                                           "respond when you tilt or shake your phone or your wrist. That data stays on the device and is "
                                           "not recorded."),
            ("Purchases", "Watch Toys is bought through the App Store. Apple handles the payment and we never see your details."),
        ],
    },
    {
        "slug": "watch-pinball",
        "name": "Watch Pinball",
        "tagline": "Proper pinball on your wrist.",
        "status": None,
        "store": "https://apps.apple.com/app/id6822812366",
        "help": [
            ("Controls", "Tap or hold the left or right half of the screen to flip that side; hold to catch the ball "
                         "on a raised flipper. A flick of the Digital Crown flips both sides. Before each ball, turn the "
                         "crown down to wind the plunger and let go: it fires on its own (or tap). A firm shake of the "
                         "wrist nudges the table, but three in a few seconds is a tilt."),
            ("New to it?", "How to Play on the home screen walks you through every control on a real table in about a minute."),
            ("Can't see the flippers?", "The camera follows the ball and drops to the flippers as it falls. If a ball "
                                        "gets close to flippers that are off screen, the game slows down until they're in view."),
        ],
        "privacy": [
            ("No data collected", "Watch Pinball doesn't collect, store or share any personal data. There is no account, "
                                  "no analytics, no advertising and no tracking."),
            ("What stays on your watch", "Your settings and high scores are kept only on your watch. The game uses the "
                                         "watch's motion sensors so a shake of the wrist can nudge the table. That data "
                                         "stays on the watch and is not recorded."),
            ("Purchases", "Watch Pinball is bought through the App Store. Apple handles the payment and we never see your details."),
        ],
    },
    {
        "slug": "brickstorm",
        "name": "Brickstorm",
        "tagline": "An arcade brick-breaker for Apple Watch.",
        "status": None,
        "store": "https://apps.apple.com/app/id6829541408",
        "updated": "19 November 2026",
        "help": [
            ("Controls", "Turn the Digital Crown to move the paddle, or drag a finger along the screen. Tap to serve; "
                         "the ball also goes by itself after a moment. Up Moves and Crown on the home screen change "
                         "which way and how fast the crown moves the paddle."),
            ("Easy, Normal or Hard", "Choose under Mode on the home screen; a new climb starts in that mode. Easy lets "
                                     "you continue as often as you like, Normal gives you one continue, and Hard has none. "
                                     "A continue starts the floor again with fresh lives and your score back to zero. "
                                     "Climbing a whole tower on Hard wins its gold crown."),
            ("Left in the middle of a climb?", "Your climb is saved at the start of every floor. Open the tower again "
                                               "and you carry on from that floor, with the lives you had."),
            ("Your progress", "Stars, crowns, best scores and climbs in progress are saved on your watch. Deleting the "
                              "app deletes them."),
        ],
        "privacy": [
            ("No data collected", "Brickstorm doesn't collect, store or share any personal data. There is no account, "
                                  "no analytics, no advertising and no tracking."),
            ("What stays on your watch", "Your settings, stars, crowns, best scores and any climb in progress are kept "
                                         "only on your watch. The Neon tower reads the watch's time to build the clock "
                                         "on its first floor; that never leaves the watch."),
            ("Purchases", "Anything you buy is bought through the App Store. Apple handles the payment and we never see "
                          "your details."),
        ],
    },
    {
        "slug": "pixel-mtb",
        "name": "Pixel MTB",
        "tagline": "A pixel-art mountain bike game for iPhone.",
        "status": "Coming soon",
        "help": [
            ("Controls", "Hold to crouch and release to pump: let go on the back of a roller to gain speed, or right on "
                         "a lip to pop higher. Drag left and right to balance, wheelie or flip in the air, and flick to "
                         "grab. Tap Retry to go back to the last checkpoint."),
            ("Your progress", "Stars, best scores and times are saved on your iPhone. Deleting the app deletes them."),
        ],
        "privacy": [
            ("No data collected by us", "Pixel MTB doesn't collect or share any personal data with us. There is no "
                                        "account, no analytics, no advertising and no tracking."),
            ("What stays on your iPhone", "Your progress, scores and settings are kept only on your iPhone."),
            ("Game Center", "If you're signed in to Game Center, your scores are sent to Apple's Game Center so they can "
                            "appear on leaderboards with your Game Center name. That's handled by Apple under Apple's own "
                            "privacy policy, and you can turn Game Center off in your iPhone's Settings."),
        ],
    },
    {
        "slug": "rain-check",
        "name": "Rain Check",
        "tagline": "A cosy logic puzzle: give every critter a leaf before the rain.",
        "status": "Coming soon",
        "updated": "11 November 2026",
        "help": [
            ("New to it?", "Tap the ? on the home screen or in a level for How to play, a short walkthrough of every "
                           "rule on a tiny board. You can open it again any time."),
            ("No sound?", "Rain Check follows your iPhone's Silent switch, so it plays quietly when your phone is on "
                          "Silent. You can also mute it with the speaker button on the home screen."),
            ("Bought Rain Check+ on another device?", "Open Rain Check+ from the home screen and tap Restore purchase, "
                                                       "signed in with the same Apple Account. Family Sharing is included."),
            ("Your progress", "Levels, streaks, your Garden Diary and settings are saved on your iPhone. Deleting the "
                              "app deletes them."),
        ],
        "privacy": [
            ("In short", "Rain Check has no account and we don't collect your personal data ourselves. The free version "
                         "shows ads from Google AdMob, and Google collects some information to show and measure those "
                         "ads, as described below. Rain Check+ removes the banner and the ads between levels."),
            ("What stays on your iPhone", "Your levels, streaks, Garden Diary, hearts, acorns, fireflies and settings "
                                          "are kept only on your iPhone. We never receive them. Deleting the app deletes them."),
            ("Advertising (Google AdMob)", "To show ads, Google's AdMob service may collect your device's advertising "
                                           "identifier, your IP address and an approximate location worked out from it, "
                                           "the type of device and software you use, and how you interact with the ads. "
                                           "Google uses this to choose, show and measure ads and to prevent fraud. "
                                           "If you're in the UK or the European Economic Area, the game asks for your "
                                           "consent before ads can be personalised. On iPhone, the advertising identifier "
                                           "is only shared if you allow tracking when Apple's prompt asks. Ads are limited "
                                           "to content suitable for all ages. How Google uses this information is explained at "
                                           '<a href="https://policies.google.com/technologies/partner-sites">How Google uses '
                                           "information from sites or apps that use its services</a>."),
            ("Your choices", "You can change your ad consent at any time from Privacy choices in the game's settings. "
                             "You can stop tracking for every app in your iPhone's Settings, under Privacy & Security, "
                             "then Tracking. Buying Rain Check+ removes the banner and the ads between levels; ads you "
                             "choose to watch for a reward are always optional."),
            ("Purchases", "Rain Check+ is bought through the App Store. Apple handles the payment and we never see your "
                          "details. We only learn from Apple, on your iPhone, whether Rain Check+ is unlocked."),
            ("Children", "Rain Check is a game for all ages, but it isn't made specifically for children. We don't knowingly "
                         "collect personal information from children."),
        ],
    },
    {
        "slug": "bonehead",
        "name": "Bonehead",
        "tagline": "A quick card game with magic cards and a crypt full of skeletons.",
        "status": "Coming soon",
        "contact": "hello@beautifuldistraction.com",
        "updated": "17 December 2026",
        "help": [
            ("How do I play?", "Play a card the same or higher than the one on the pile. If you can't, you pick up the pile. "
                               "Get rid of your hand, then your three face-up cards, then the three face down. The last one "
                               "holding cards is the Bonehead. How to Play in the game's menu walks you through it."),
            ("What do the magic cards do?", "A 2 is Reset: it goes on anything and starts the pile again. An 8 is Ghost: it goes on "
                                            "anything, and the card beneath still sets the rule. A 9 is Undercut: the next card "
                                            "has to be 9 or lower. A 10 is Inferno: it burns the pile and you go again."),
            ("Those aren't the rules I know", "Everybody learned this game slightly differently. Some opponents change the rules "
                                              "too, and you're told how before the cards are dealt."),
            ("Can I play offline?", "Yes. The whole game is on your iPhone or iPad. Only ads and buying Bonehead Plus need a connection."),
            ("Can I play against friends?", "Not directly: Bonehead is a one-player game. The Daily Deal is the same for everybody "
                                            "each day, so you can share your result and compare."),
            ("No sound?", "Bonehead follows the silent mode on your iPhone or iPad. The volume sliders for music and sound effects are in Options."),
            ("Already bought Bonehead Plus?", "On a new device, open Options, then Game, then Bonehead Plus, and tap Restore Purchase, "
                                              "signed in with the same Apple Account."),
            ("Daily reminder", "Turn it on or off, or change the time, in Options under Game. If it won't turn on, allow "
                               "notifications for Bonehead in your device's Settings."),
            ("Your progress", "Tables won, chips, streaks and settings are saved on your device. Deleting the app deletes them."),
        ],
        "privacy": [
            ("In short", "Bonehead has no account, and we never ask for your name, email or anything else about you. The free "
                         "version shows ads from Google AdMob. The game also uses Google's Firebase Analytics to count things like which "
                         "tables people win and lose. Google collects some information to do both, as described below. Bonehead Plus "
                         "removes the ads."),
            ("What stays on your device", "Your tables, chips, streaks, Daily Deal results and settings are kept only on your iPhone or iPad. "
                                          "Daily reminders are set on the device too. If you turn on Tilt the Skulls, the game uses the motion "
                                          "sensors to tip the heap of skulls; that is never recorded or sent. Deleting the app deletes all of it."),
            ("Advertising (Google AdMob)", "To show ads, Google's AdMob service may collect your device's advertising "
                                           "identifier, your IP address and an approximate location worked out from it, "
                                           "the type of device and software you use, and how you interact with the ads. "
                                           "It may also send crash and performance information. "
                                           "Google uses this to choose, show and measure ads and to prevent fraud. "
                                           "If you're in the UK or the European Economic Area, the game asks for your "
                                           "consent before ads can be personalised. The advertising identifier "
                                           "is only shared if you allow tracking when Apple's prompt asks. Ads are limited "
                                           "to content suitable for all ages. How Google uses this information is explained at "
                                           '<a href="https://policies.google.com/technologies/partner-sites">How Google uses '
                                           "information from sites or apps that use its services</a>."),
            ("Analytics (Google Firebase)", "When a game starts or ends, or an ad finishes, the app sends a short note about that game: for example which table it was, "
                                            "how many were playing, whether you won and how long it took. We use it to see which tables are too "
                                            "hard or too easy. Google's service also records basic facts such as when the app is "
                                            "opened or updated, any purchase, the type of device and software, and an approximate location. It "
                                            "ties these to a random identifier for your copy of the app, not to your name. If you allow tracking "
                                            "when Apple's prompt asks, it can also use your advertising identifier. This works the same way with Bonehead Plus."),
            ("Your choices", "If you're in the UK or the European Economic Area, you can change your ad consent at any time in the game: open Options, "
                             "then Game, then Ads &amp; Privacy. You can stop tracking for every app in your device's Settings, "
                             "under Privacy &amp; Security, then Tracking. Buying Bonehead Plus removes all ads."),
            ("Purchases", "Bonehead Plus is bought through the App Store. Apple handles the payment and we never see your "
                          "details. The game only learns from Apple whether Bonehead Plus is unlocked."),
            ("Sharing a result", "When you share a Daily Deal result, your device's own share menu opens and you choose where it goes. We don't see it."),
            ("Children", "Bonehead isn't made specifically for children. We don't knowingly collect personal information from children."),
        ],
    },
]



def page(title, description, up, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="{up}images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@500;700&family=Covered+By+Your+Grace&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header class="site">
  <a class="brand" href="{up}">
    <img src="{up}images/moth.svg" alt="" width="60" height="51">
    <span>{STUDIO}</span>
  </a>
</header>
<main>
{body}
  <footer>© 2026 {STUDIO}</footer>
</main>
</body>
</html>
"""


def app_head(app, up, subtitle, current):
    support = "./" if current == "support" else "../"
    privacy = "privacy/" if current == "support" else "./"
    sc = ' aria-current="page"' if current == "support" else ""
    pc = ' aria-current="page"' if current == "privacy" else ""
    status = f' <span class="tag">{app["status"]}</span>' if app["status"] else ""
    store = f"""  <p><a class="store" href="{app['store']}">Download on the App Store</a></p>\n""" if app.get("store") and current == "support" else ""
    return f"""
  <div class="app-head">
    <img src="{up}images/{app['slug']}-icon.png" alt="{app['name']} icon">
    <div>
      <h1>{app['name']}</h1>
      <p>{subtitle}{status}</p>
    </div>
  </div>
{store}  <nav class="sub">
    <a href="{support}"{sc}>Support</a>
    <a href="{privacy}"{pc}>Privacy policy</a>
  </nav>
"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)


for app in APPS:
    contact = app.get("contact", CONTACT)
    mail = f'<a href="mailto:{contact}">{contact}</a>'
    help_html = "".join(f"  <p><strong>{q}:</strong> {a}</p>\n" if not q.endswith("?") else f"  <p><strong>{q}</strong> {a}</p>\n"
                        for q, a in app["help"])
    write(f"{app['slug']}/index.html", page(f"{app['name']} Support", f"Help and contact for {app['name']}.", "../",
          app_head(app, "../", app["tagline"], "support") + f"""
  <h2 id="contact">Get in touch</h2>
  <p>Questions, bugs or ideas? Email {mail}. If something isn't working, say which device and software version you're using.</p>

  <h2 id="help">Common questions</h2>
{help_html}"""))
    privacy_html = "".join(f"  <h2>{h}</h2>\n  <p>{p}</p>\n" for h, p in app["privacy"])
    write(f"{app['slug']}/privacy/index.html", page(f"{app['name']} Privacy", f"Privacy policy for {app['name']}.", "../../",
          app_head(app, "../../", "Privacy policy", "privacy") + privacy_html + f"""
  <h2>Changes and contact</h2>
  <p>If this policy changes, the new version will be posted on this page. Questions about privacy: {mail}.</p>
  <p class="small">Last updated {app.get("updated", UPDATED)}.</p>
"""))
print("built", 2 * len(APPS), "pages")
