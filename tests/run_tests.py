"""
Pine Haven (single-file version) — browser tests with Playwright + Chrome.

Run from the folder that holds index.html:
    python3 -m http.server 8001          (terminal 1, keep it open)
    python3 tests/run_tests.py           (terminal 2)

Each check prints PASS or FAIL. Exit code 1 if anything fails.
Optional: AXE=/path/to/axe.min.js adds axe-core accessibility rules.
          CHROME=/path/to/chrome picks the browser ("" = Playwright's own Chromium).
"""
import os, re, sys, json
from datetime import date, timedelta
from playwright.sync_api import sync_playwright

URL = os.environ.get("SITE_URL", "http://localhost:8001/")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome") or None
AXE = os.environ.get("AXE", "")
HTML = open("index.html", encoding="utf-8").read()
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

def browser_today(page):
    y, m, d = page.evaluate("(() => { const n = new Date(); return [n.getFullYear(), n.getMonth() + 1, n.getDate()]; })()")
    return date(y, m, d)

iso = lambda d: d.isoformat()
room_of = lambda page: page.evaluate("document.querySelector('#room-picker input:checked').value")

def fresh(page):
    page.goto(URL, wait_until="networkidle")

def pick(page, room):
    page.click(f"label[for=room-{room}]")

def fill_form(page, room=None, cin="", cout="", guests=""):
    if room: pick(page, room)
    page.fill("#checkin", cin)
    page.fill("#checkout", cout)
    page.fill("#guests", guests)
    page.click("#inquiry-form button[type=submit]")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME)

    # ---------------- Layout at the four required widths ----------------
    for w in [360, 390, 768, 1440]:
        ctx = browser.new_context(viewport={"width": w, "height": 860})
        page = ctx.new_page()
        errors, failed = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        fresh(page)
        page.wait_for_timeout(400)
        sw = page.evaluate("document.documentElement.scrollWidth")
        check(f"[{w}px] no horizontal page overflow", sw <= w, f"scrollWidth={sw}")
        # Elements outside the viewport, ignoring the intentional sideways room carousel.
        wide = page.evaluate("""(w) => [...document.querySelectorAll('body *')]
            .filter(e => e.offsetParent !== null && !e.closest('svg') && !e.closest('.visually-hidden') && !e.closest('.room-list') && !e.closest('.nav-list') && !e.closest('.segmented'))
            .filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > w + 1 || r.left < -1); })
            .map(e => e.tagName + '.' + e.className).slice(0, 5)""", w)
        check(f"[{w}px] nothing pokes outside the screen", not wide, ", ".join(wide))
        small = page.evaluate("""() => [...document.querySelectorAll('a, button, input, textarea, summary, .segmented label')]
            .filter(e => e.offsetParent !== null && !e.closest('p') && e.type !== 'radio')
            .filter(e => e.getBoundingClientRect().height < 44)
            .map(e => (e.id || e.textContent.trim()).slice(0, 30))""")
        check(f"[{w}px] every tap target is at least 44px tall", not small, ", ".join(small))
        clipped = page.evaluate("""() => [...document.querySelectorAll('.btn, h1, h2, h3, .rate-amount, .time-value, .chip, .facts li')]
            .filter(e => e.offsetParent !== null && (e.scrollWidth > e.clientWidth + 1))
            .map(e => e.textContent.trim().slice(0, 30))""")
        check(f"[{w}px] no clipped buttons, headings, chips or prices", not clipped, ", ".join(clipped))
        check(f"[{w}px] no console errors", not errors, "; ".join(errors))
        check(f"[{w}px] no failed network requests (single file)", not failed, "; ".join(failed))
        page.screenshot(path=f"tests/screenshots/full-{w}.png", full_page=True)
        ctx.close()

    # ---------------- Single file ----------------
    ctx = browser.new_context(); page = ctx.new_page()
    reqs = []
    page.on("request", lambda r: reqs.append(r.url))
    fresh(page)
    others = [u for u in reqs if not u.rstrip("/").endswith(URL.rstrip("/").split("/")[-1]) and u != URL]
    check("the page makes no requests besides itself (fonts, images, CSS, JS all inside)", not others, ", ".join(others))
    ctx.close()

    # ---------------- Mobile journey (Manila time zone) ----------------
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, timezone_id="Asia/Manila", has_touch=True, is_mobile=True,
                              permissions=["clipboard-read", "clipboard-write"])
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    fresh(page)
    today = browser_today(page)

    check("no top demo banner", page.locator(".demo-banner").count() == 0)
    check("footer says it's a portfolio concept", "portfolio concept" in page.text_content(".site-footer"))
    owners = page.text_content("#for-owners")
    check("'For owners' section names transient houses, small hotels, Airbnb hosts and homestays",
          all(k in owners for k in ["Transient houses", "Small hotels", "Airbnb hosts", "Homestays"]))
    check("header and footer both link to the 'For owners' section",
          page.locator(".nav-list a[href='#for-owners']").count() == 1 and page.locator(".site-footer a[href='#for-owners']").count() == 4)
    check("owner email is shown as text next to the Email me link", "ianmendoza590@gmail.com" in owners and page.locator("#for-owners a[href^='mailto:ianmendoza590@gmail.com']").count() == 1)
    check("page title says transient house", "Transient House" in page.title())
    check("noindex meta present", page.get_attribute("meta[name=robots]", "content").startswith("noindex"))
    check("check-in can't be set before today", page.get_attribute("#checkin", "min") == iso(today))

    # Bottom bar
    check("bottom bar hidden at the top of the page", "is-hidden" in page.get_attribute("#bottom-bar", "class"))
    page.evaluate("window.scrollTo(0, document.querySelector('#rooms').offsetTop + 200)"); page.wait_for_timeout(500)
    check("bottom bar appears after scrolling past the hero", "is-hidden" not in page.get_attribute("#bottom-bar", "class"))
    check("bottom bar price comes from the cheapest room card", page.text_content("#bar-price") == "₱1,500 / night", page.text_content("#bar-price"))
    page.evaluate("window.scrollTo(0, document.querySelector('#inquire').offsetTop)"); page.wait_for_timeout(500)
    check("bottom bar hides when the inquiry form is on screen", "is-hidden" in page.get_attribute("#bottom-bar", "class"))

    # Hero showcase and inquiry bar
    fresh(page)
    check("hero shows the house illustration with a title", page.locator(".hero-scene title").count() == 1 and page.is_visible(".hero-scene .house"))
    check("hero price pill comes from the cheapest room", page.text_content("#from-price") == "From ₱1,500 a night", page.text_content("#from-price"))
    hb = page.evaluate("(() => { const m = document.querySelector('.hero-media').getBoundingClientRect(); const h = document.querySelector('.hero-scene .house').getBoundingClientRect(); return [h.left - m.left, m.right - h.right]; })()")
    check("the whole house is visible in the phone hero", hb[0] >= 0 and hb[1] >= 0, str([round(x) for x in hb]))
    qa, qb = today + timedelta(days=20), today + timedelta(days=22)
    page.fill("#q-checkin", iso(qa)); page.fill("#q-checkout", iso(qb))
    for _ in range(5): page.click("#quick-form [data-step='1']")
    check("hero pax stepper counts up", page.input_value("#q-pax") == "5")
    page.click("#quick-form button[type=submit]"); page.wait_for_timeout(1200)
    qmsg = page.input_value("#message")
    check("hero bar fills the full form and picks a room that fits 5 pax", room_of(page) == "group" and page.input_value("#guests") == "5" and page.input_value("#checkin") == iso(qa))
    check("hero bar writes the message straight away", page.is_visible("#preview-ready") and f"{qa.day} {qa.strftime('%b')} {qa.year}" in qmsg and "Guests: 5 pax" in qmsg)
    check("hero bar scrolls the guest to the message", page.evaluate("(() => { const r = document.getElementById('preview').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; })()"))
    fresh(page)
    page.fill("#q-checkin", iso(qb)); page.fill("#q-checkout", iso(qa))
    page.click("#quick-form button[type=submit]"); page.wait_for_timeout(1200)
    check("hero bar with check-out before check-in shows the error at the form", page.is_visible("#dates-error") and "after check-in" in page.text_content("#dates-error"))

    # Phone menu
    fresh(page)
    check("phone header shows a Menu button, not a row of links", page.is_visible("#menu summary") and page.is_hidden(".nav-inline"))
    page.click("#menu summary"); page.wait_for_timeout(500)
    check("Menu opens a panel with the section links", page.is_visible(".menu-panel") and page.locator(".menu-panel a").count() == 5)
    page.click(".menu-panel >> text=Location"); page.wait_for_timeout(1200)
    check("tapping a menu link closes the menu and goes to the section", not page.evaluate("document.getElementById('menu').open") and page.url.endswith("#location"))
    page.click("#menu summary"); page.keyboard.press("Escape")
    check("Escape closes the menu", not page.evaluate("document.getElementById('menu').open"))
    check("FAQ and Contact sections are removed", page.locator("#faq").count() == 0 and page.locator("#contact").count() == 0)

    # Carousel
    fresh(page)
    check("carousel starts at room 1 of 3", page.text_content("#carousel-count") == "Room 1 of 3" and page.is_disabled("#prev-room"))
    page.click("#next-room"); page.wait_for_timeout(700)
    check("Next shows room 2", page.text_content("#carousel-count") == "Room 2 of 3")
    page.click("#next-room"); page.wait_for_timeout(700)
    check("Next again shows room 3 and disables Next", page.text_content("#carousel-count") == "Room 3 of 3" and page.is_disabled("#next-room"))
    page.click("#prev-room"); page.wait_for_timeout(700)
    check("Previous goes back to room 2", page.text_content("#carousel-count") == "Room 2 of 3")
    page.focus("#room-list"); page.keyboard.press("ArrowLeft"); page.wait_for_timeout(700)
    check("Left arrow key moves the carousel", page.text_content("#carousel-count") == "Room 1 of 3")
    snap = page.evaluate("getComputedStyle(document.querySelector('#room-list')).scrollSnapType")
    check("cards snap one at a time when swiped", "mandatory" in snap, snap)

    # Room buttons → segmented picker
    for room in ["family", "group", "couple"]:
        page.evaluate(f"document.querySelector('[data-room-cta={room}]').scrollIntoView({{inline:'start', block:'center'}})"); page.wait_for_timeout(500)
        page.click(f"[data-room-cta={room}]"); page.wait_for_timeout(900)
        check(f"'{room}' card button selects that room and focuses it", room_of(page) == room and page.evaluate("document.activeElement.id") == f"room-{room}")
    pick(page, "family"); page.wait_for_timeout(600)
    pill = page.evaluate("getComputedStyle(document.querySelector('.seg-pill')).transform")
    check("guest can change the room; the pill slides to it", room_of(page) == "family" and pill not in ("none", "matrix(1, 0, 0, 1, 0, 0)"), pill)
    hint = page.text_content("#room-hint")
    check("room hint shows capacity and says the rate is a sample", "good for up to 4 pax" in hint and "Sample rate" in hint, hint)

    # Stepper
    page.fill("#guests", "")
    page.click("#guests-plus"); page.click("#guests-plus"); page.click("#guests-plus")
    check("+ button counts up from empty (1, 2, 3)", page.input_value("#guests") == "3")
    page.click("#guests-minus")
    check("− button counts down", page.input_value("#guests") == "2")
    page.fill("#guests", "1"); page.click("#guests-minus")
    check("− never goes below 1", page.input_value("#guests") == "1")

    # Dates
    d1, d3 = today + timedelta(days=10), today + timedelta(days=12)
    fill_form(page, "family", iso(d3), iso(d1))
    err = page.text_content("#dates-error")
    check("check-out before check-in is refused clearly", page.is_visible("#dates-error") and "after check-in" in err, err)
    check("no message while dates are invalid", page.is_hidden("#preview-ready"))
    check("the bad field is marked invalid", page.get_attribute("#checkout", "aria-invalid") == "true")
    fill_form(page, "family", iso(d1), iso(d1))
    check("same-day check-out is refused", "after check-in" in page.text_content("#dates-error"))
    fill_form(page, "family", iso(today - timedelta(days=1)), iso(d1))
    check("past check-in is refused", "already passed" in page.text_content("#dates-error"))
    fill_form(page, "family", iso(d1), "")
    check("check-in only asks for check-out too", "check-out date too" in page.text_content("#dates-error"))
    fill_form(page, "family", "", iso(d3))
    check("check-out only asks for check-in too", "check-in date too" in page.text_content("#dates-error"))
    fill_form(page, "family", iso(today), iso(today + timedelta(days=1)))
    check("check-in today is allowed", page.is_hidden("#dates-error") and page.is_visible("#preview-ready"))

    # Guests vs room size
    fill_form(page, "couple", "", "", "3")
    gerr = page.text_content("#guests-error")
    check("too many guests: explains and suggests a room that fits", "good for up to 2 pax" in gerr and "Family Room fits" in gerr, gerr)
    page.click("#guests-error button")
    check("'Switch to' changes the room and clears the error", room_of(page) == "family" and page.is_hidden("#guests-error"))
    fill_form(page, "family", "", "", "9")
    gerr = page.text_content("#guests-error")
    check("group bigger than every room is pointed to the owner", "largest room" in gerr and page.is_visible("#guests-error a[href='#footer-contact']"))
    for bad in ["0", "-2", "2.5"]:
        fill_form(page, "family", "", "", bad)
        check(f"guest count '{bad}' is refused", page.is_visible("#guests-error"))

    # Valid message
    page.fill("#name", "Ana"); page.fill("#notes", "We may arrive after 9 PM.")
    fill_form(page, "family", iso(d1), iso(d3), "4")
    msg = page.input_value("#message")
    wd = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d1.weekday()]
    check("valid inputs write the message", page.is_visible("#preview-ready") and "Family Room" in msg)
    check("exact check-in date, no day shift", f"Check-in: {wd}, {d1.day} {d1.strftime('%b')} {d1.year}" in msg, msg.splitlines()[2])
    check("check-out date and 2 nights", f"{d3.day} {d3.strftime('%b')} {d3.year} (2 nights)" in msg)
    check("guests (pax), notes and name included", "Guests: 4 pax" in msg and "after 9 PM" in msg and "Ana" in msg)
    check("the whole message shows without scrolling the box", page.evaluate("(() => { const t = document.getElementById('message'); return t.scrollHeight <= t.clientHeight + 2; })()"))

    body = page.inner_text("body").lower() + msg.lower()
    check("no 'booking confirmed' language", not re.search(r"(booking|reservation|stay) (is )?confirmed", body))
    check("every rate is labelled as a sample", page.locator(".room .rate-note").count() == 3)

    page.click("#copy-btn"); page.wait_for_timeout(200)
    check("Copy puts the message on the clipboard", page.evaluate("navigator.clipboard.readText()") == msg)
    check("copy status says nothing was sent", "nothing was sent" in page.text_content("#copy-status").lower())
    check("demo: note shown, no Messenger or Share button", page.is_visible("#demo-note") and page.is_hidden("#messenger-link") and page.is_hidden("#share-btn"))
    page.evaluate("() => { navigator.clipboard.writeText = () => Promise.reject(new Error('blocked')); }")
    page.click("#copy-btn"); page.wait_for_timeout(200)
    sel = page.evaluate("(() => { const t = document.getElementById('message'); return t.selectionEnd - t.selectionStart; })()")
    check("if copying is blocked, the text is selected with instructions", sel == len(msg) and "Ctrl+C" in page.text_content("#copy-status"))

    page.fill("#name", ""); page.fill("#notes", "")
    fill_form(page, "couple", "", "", "")
    check("no dates gives a 'not set yet' message", "Dates: not set yet" in page.input_value("#message"))

    page.click(".directions summary")
    check("demo directions: no map pin, explains why", "no real place" in page.text_content(".directions details") and page.locator("a[href*='map']").count() == 0)
    check("no JS errors during the journey", not errors, "; ".join(errors))

    # Footer
    fresh(page)
    links = page.evaluate("[...document.querySelectorAll('.site-footer a[href^=\"#\"]')].map(a => a.getAttribute('href'))")
    missing = [h for h in links if h != "#top" and not page.locator(h).count()]
    check("every footer link points to a real section", len(links) >= 6 and not missing, ", ".join(missing))
    page.click(".site-footer >> text=Back to top")
    try:
        page.wait_for_function("window.scrollY < 50", timeout=5000); back_ok = True
    except Exception:
        back_ok = False
    check("Back to top returns to the very top", back_ok, f"scrollY={page.evaluate('window.scrollY')}")
    check("footer has brand, Explore, Your stay and Contact columns", all(t in page.inner_text(".site-footer") for t in ["Pine Haven", "Explore", "Your stay", "Contact", "Back to top", "Website made for"]))
    ctx.close()

    # ---------------- Time zones ----------------
    for tz in ["Pacific/Kiritimati", "America/Los_Angeles", "Pacific/Pago_Pago"]:
        c = browser.new_context(timezone_id=tz); pg = c.new_page(); fresh(pg)
        t = browser_today(pg); a, b = t + timedelta(days=30), t + timedelta(days=33)
        fill_form(pg, "group", iso(a), iso(b), "6")
        m = pg.input_value("#message")
        check(f"[{tz}] message dates match what was picked", f"{a.day} {a.strftime('%b')} {a.year}" in m and f"{b.day} {b.strftime('%b')} {b.year} (3 nights)" in m)
        c.close()

    # ---------------- Keyboard (desktop) ----------------
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}); page = ctx.new_page(); fresh(page)
    seen, no_ring = [], []
    for _ in range(90):
        page.keyboard.press("Tab")
        info = page.evaluate("""() => { const e = document.activeElement; const s = getComputedStyle(e);
            let ring = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 2;
            if (e.type === 'radio') { const l = document.querySelector('label[for=' + e.id + ']'); const ls = getComputedStyle(l); ring = ls.outlineStyle !== 'none' && parseFloat(ls.outlineWidth) >= 2; }
            return { tag: e.tagName, label: (e.id || e.textContent || '').trim().slice(0, 28), ring }; }""")
        if info["tag"] == "BODY": break
        seen.append(info["label"])
        if not info["ring"]: no_ring.append(info["label"])
    need = ["Rooms", "Ask about this room", "Get directions", "room-couple", "checkin", "checkout", "guests-minus", "guests", "guests-plus", "name", "notes", "Write my message", "q-checkin", "q-pax", "Back to top"]
    check("keyboard reaches nav, rooms, directions and every form control", all(any(x == s or x in s for s in seen) for x in need), " | ".join(seen[:30]))
    check("every keyboard stop shows a visible focus ring", not no_ring, ", ".join(no_ring))
    page.focus("#room-couple"); page.keyboard.press("ArrowRight")
    check("arrow keys move between rooms in the picker", room_of(page) == "family")
    page.focus("[data-room-cta=group]"); page.keyboard.press("Enter"); page.wait_for_timeout(900)
    check("Enter on 'Ask about this room' selects the room", room_of(page) == "group")
    svgs = page.evaluate("[...document.querySelectorAll('main svg[role=img]')].every(s => s.querySelector('title') && s.getAttribute('aria-labelledby'))")
    check("every illustration has a title for screen readers", svgs)
    if AXE and os.path.exists(AXE):
        page.add_script_tag(path=AXE)
        res = page.evaluate("axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'best-practice'] }).then(r => r.violations.map(v => v.id + ' (' + v.nodes.length + ')'))")
        check("axe-core desktop: no WCAG 2 A/AA or best-practice violations", not res, ", ".join(res))
    ctx.close()
    if AXE and os.path.exists(AXE):
        ctx = browser.new_context(viewport={"width": 390, "height": 844}); page = ctx.new_page(); fresh(page)
        page.add_script_tag(path=AXE)
        res = page.evaluate("axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'best-practice'] }).then(r => r.violations.map(v => v.id + ' (' + v.nodes.length + ')'))")
        check("axe-core phone: no WCAG 2 A/AA or best-practice violations", not res, ", ".join(res))
        ctx.close()

    # ---------------- Motion and transparency preferences ----------------
    ctx = browser.new_context(reduced_motion="reduce"); page = ctx.new_page(); fresh(page)
    check("fog animation off for reduced-motion users", page.evaluate("getComputedStyle(document.querySelector('.fog')).animationName") == "none")
    check("button spring transition off for reduced-motion users", page.evaluate("getComputedStyle(document.querySelector('.btn')).transitionDuration").startswith("0s"))
    ctx.close()
    ctx = browser.new_context(); page = ctx.new_page()
    page.emulate_media(forced_colors="none"); fresh(page)
    cdp = ctx.new_cdp_session(page)
    cdp.send("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-reduced-transparency", "value": "reduce"}]})
    bf = page.evaluate("getComputedStyle(document.querySelector('.btn-glass')).backdropFilter")
    check("glass buttons turn solid for reduced-transparency users", bf in ("none", ""), bf)
    ctx.close()

    # ---------------- Without JavaScript ----------------
    # (Reduced motion here only because Playwright can't judge "stable" for a CSS-animated element with JavaScript off.)
    ctx = browser.new_context(java_script_enabled=False, reduced_motion="reduce", viewport={"width": 390, "height": 844}); page = ctx.new_page(); fresh(page)
    check("no JS: hero, rooms, rules and footer contact readable", page.is_visible(".hero-media") and page.is_visible(".room-list") and page.is_visible(".rules") and page.is_visible("#footer-contact"))
    check("no JS: hero bar hidden, a plain 'See rooms and rates' button instead", page.is_hidden("#quick-form") and page.is_visible(".hero >> text=See rooms and rates"))
    check("no JS: plain fallback replaces the helper, no bottom bar", page.is_visible(".inquire-fallback") and page.is_hidden(".inquire-grid") and page.is_hidden("#bottom-bar"))
    page.click("#menu summary"); page.wait_for_timeout(300)
    page.click(".menu-panel >> text=Location"); page.wait_for_timeout(1200)
    check("no JS: the Menu still opens and its links jump to sections", page.url.endswith("#location"))
    page.evaluate("document.querySelector('.directions summary').click()")
    check("no JS: directions explanation opens", page.is_visible(".directions details p"))
    page.evaluate("document.querySelector('[data-room-cta=family]').click()"); page.wait_for_timeout(300)
    check("no JS: room button goes to the inquiry section", page.url.endswith("#inquire"))
    ctx.close()

    # ---------------- Live-mode configuration (controlled test values only) ----------------
    def with_config(mode, messenger="", phone="", email="", maps=""):
        cfg = (f'const SITE_CONFIG = {{ mode: {json.dumps(mode)}, businessName: "Pine Haven", live: {{ '
               f'messengerUrl: {json.dumps(messenger)}, phone: {json.dumps(phone)}, email: {json.dumps(email)}, mapsUrl: {json.dumps(maps)} }} }};')
        start = HTML.index("const SITE_CONFIG"); end = HTML.index("};", start) + 2
        return HTML[:start] + cfg + HTML[end:]
    def live_page(html, **kw):
        c = browser.new_context(permissions=["clipboard-read", "clipboard-write"], **kw); pg = c.new_page()
        pg.route(URL, lambda r: r.fulfill(status=200, content_type="text/html", body=html))
        fresh(pg); return c, pg

    c, pg = live_page(with_config("live"))
    fill_form(pg, "couple", "", "", "2")
    check("live, nothing configured: no Messenger button", pg.is_hidden("#messenger-link"))
    check("live, nothing configured: no directions button", pg.is_hidden("[data-directions]"))
    check("live, nothing configured: contact says 'being set up', no links", "being set up" in pg.text_content("#contact-list") and pg.locator("#contact-list a").count() == 0)
    c.close()

    c, pg = live_page(with_config("live", "https://m.me/test-page-example", "+63 912 345 6789", "owner@example.com", "https://maps.example.com/test-pin"))
    fill_form(pg, "couple", "", "", "2")
    check("live, configured: Messenger link opens the configured URL in a new tab",
          pg.get_attribute("#messenger-link", "href") == "https://m.me/test-page-example" and pg.get_attribute("#messenger-link", "target") == "_blank")
    pg.click("#copy-btn"); pg.wait_for_timeout(200)
    check("live, configured: copy status says to paste in Messenger", "Open Messenger" in pg.text_content("#copy-status"))
    hrefs = pg.evaluate("[...document.querySelectorAll('#contact-list a')].map(a => a.getAttribute('href'))")
    check("live, configured: Messenger, tel and mailto contact links", hrefs == ["https://m.me/test-page-example", "tel:+639123456789", "mailto:owner@example.com"], str(hrefs))
    check("live, configured: phone also shown as text", "+63 912 345 6789" in pg.text_content("#contact-list"))
    check("live, configured: directions uses the approved pin", pg.get_attribute("[data-directions] a", "href") == "https://maps.example.com/test-pin")
    check("live, configured: demo note hidden", pg.is_hidden("#demo-note"))
    c.close()

    c, pg = live_page(with_config("live", "javascript:alert(1)", "call me", "not-an-email", "http://insecure.example.com"))
    check("live, unsafe values are all rejected", pg.locator("#contact-list a").count() == 0 and pg.is_hidden("[data-directions]"))
    c.close()
    c, pg = live_page(with_config("Live", "https://m.me/test-page-example"))
    check("a typo in mode falls back to demo", "Added after owner approval" in pg.text_content("#contact-list") and pg.locator("#contact-list a").count() == 0)
    c.close()

    # ---------------- Content consistency ----------------
    c = browser.new_context(); pg = c.new_page(); fresh(pg)
    mismatch = pg.evaluate("""() => [...document.querySelectorAll('.room')].filter(r =>
        r.querySelector('.rate-amount').textContent.replace(/[^0-9]/g, '') !== r.dataset.rate ||
        r.querySelector('.facts li').textContent.trim() !== 'Good for ' + r.dataset.capacity + ' pax' ||
        r.querySelector('h3').textContent.trim() !== r.dataset.name).map(r => r.dataset.room)""")
    check("each card's visible price, size and name match its data- attributes", not mismatch, ", ".join(mismatch))
    c.close()

    browser.close()

failed = [r for r in results if not r[1]]
print(f"\n{len(results) - len(failed)}/{len(results)} passed")
json.dump([{"name": n, "pass": ok, "detail": d} for n, ok, d in results], open("tests/last-run.json", "w"), indent=1)
sys.exit(1 if failed else 0)
