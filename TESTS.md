# Pine Haven Transient House website — test record

**File tested:** `index.html` (single-file site, version 2.1)
**Run on:** 9 December 2026
**Where:** Cloud Linux workspace, headless Google Chrome driven by Playwright. Phone screens were **emulated** (390 px wide with touch). No real phone was available.
**Server:** `python3 -m http.server 8001` in the folder with `index.html`

## Summary

| Area | Result |
|---|---|
| Automated browser checks (`tests/run_tests.py`) | **116 / 116 pass** |
| axe-core 4.14.1 (WCAG 2 A/AA + best practice), phone and desktop | Pass, 0 violations (tests 95–96) |
| Lighthouse 13.7.0, mobile, simulated slow 4G | Performance 99, Accessibility 100, Best Practices 100, **SEO 60** (see note) |
| Real iPhone or Android phone | **Not run.** Test on your own phone before publishing. |
| Safari and Firefox | **Not run.** Chrome only. |
| Screen reader | **Not run.** Labels and titles were checked by script only. |
| Browser zoom to 200% | **Not run.** |
| Live contact routes with a real owner | **Not run, by design.** Only fake test values were used. |

**Lighthouse SEO 60 is expected.** The only failing check is "Page is blocked from indexing", which is the `noindex` tag. Remove the tag only for an approved real business.

**Lighthouse timings (mobile, simulated slow 4G):**

| Metric | Result |
|---|---|
| First contentful paint | 1.6 s |
| Largest contentful paint | 1.6 s |
| Total blocking time | 30 ms |
| Layout shift (CLS) | 0.035 (Google's "good" limit is 0.1) |

The page is a little slower to first paint than a multi-file site, because the fonts are stored inside the HTML. That's the trade-off for a single file.

**Fixed during this round:**
- Lighthouse flagged that the character-set tag came too late in the file, because the new file-header comment pushed it down. The `<meta charset>` now sits in the first bytes of the file.
- **Back to top** jumped to the start of the content, not the very top of the page. It now scrolls to the very top.

## What the checks cover

- **Rooms carousel (tests 38–43):** swipe, Previous and Next, the "Room X of 3" counter, and the arrow keys.
- **Bottom bar (tests 34–37):** appears after the hero, hides at the form, and shows the cheapest room's rate.
- **Room picker and pax stepper (tests 44–51).**
- **Tap targets (tests 3, 9, 15, 21):** at least 44 px tall at 360, 390, 768 and 1440 px.
- **For owners (tests 28–29):** the section names transient houses, small hotels, Airbnb hosts and homestays, and the header and footer link to it.
- **FAQ and footer (tests 80–86).**
- **Reduced motion and reduced transparency (tests 97–99).**

## Every automated check

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | [360px] no horizontal page overflow | Pass | scrollWidth=360 |
| 2 | [360px] nothing pokes outside the screen | Pass | — |
| 3 | [360px] every tap target is at least 44px tall | Pass | — |
| 4 | [360px] no clipped buttons, headings, chips or prices | Pass | — |
| 5 | [360px] no console errors | Pass | — |
| 6 | [360px] no failed network requests (single file) | Pass | — |
| 7 | [390px] no horizontal page overflow | Pass | scrollWidth=390 |
| 8 | [390px] nothing pokes outside the screen | Pass | — |
| 9 | [390px] every tap target is at least 44px tall | Pass | — |
| 10 | [390px] no clipped buttons, headings, chips or prices | Pass | — |
| 11 | [390px] no console errors | Pass | — |
| 12 | [390px] no failed network requests (single file) | Pass | — |
| 13 | [768px] no horizontal page overflow | Pass | scrollWidth=768 |
| 14 | [768px] nothing pokes outside the screen | Pass | — |
| 15 | [768px] every tap target is at least 44px tall | Pass | — |
| 16 | [768px] no clipped buttons, headings, chips or prices | Pass | — |
| 17 | [768px] no console errors | Pass | — |
| 18 | [768px] no failed network requests (single file) | Pass | — |
| 19 | [1440px] no horizontal page overflow | Pass | scrollWidth=1440 |
| 20 | [1440px] nothing pokes outside the screen | Pass | — |
| 21 | [1440px] every tap target is at least 44px tall | Pass | — |
| 22 | [1440px] no clipped buttons, headings, chips or prices | Pass | — |
| 23 | [1440px] no console errors | Pass | — |
| 24 | [1440px] no failed network requests (single file) | Pass | — |
| 25 | the page makes no requests besides itself (fonts, images, CSS, JS all inside) | Pass | — |
| 26 | no top demo banner | Pass | — |
| 27 | footer says it's a portfolio concept | Pass | — |
| 28 | 'For owners' section names transient houses, small hotels, Airbnb hosts and homestays | Pass | — |
| 29 | header and footer both link to the 'For owners' section | Pass | — |
| 30 | owner email is shown as text next to the Email me link | Pass | — |
| 31 | page title says transient house | Pass | — |
| 32 | noindex meta present | Pass | — |
| 33 | check-in can't be set before today | Pass | — |
| 34 | bottom bar hidden at the top of the page | Pass | — |
| 35 | bottom bar appears after scrolling past the hero | Pass | — |
| 36 | bottom bar price comes from the cheapest room card | Pass | ₱1,500 / night |
| 37 | bottom bar hides when the inquiry form is on screen | Pass | — |
| 38 | carousel starts at room 1 of 3 | Pass | — |
| 39 | Next shows room 2 | Pass | — |
| 40 | Next again shows room 3 and disables Next | Pass | — |
| 41 | Previous goes back to room 2 | Pass | — |
| 42 | Left arrow key moves the carousel | Pass | — |
| 43 | cards snap one at a time when swiped | Pass | x mandatory |
| 44 | 'family' card button selects that room and focuses it | Pass | — |
| 45 | 'group' card button selects that room and focuses it | Pass | — |
| 46 | 'couple' card button selects that room and focuses it | Pass | — |
| 47 | guest can change the room; the pill slides to it | Pass | matrix(1, 0, 0, 1, 101, 0) |
| 48 | room hint shows capacity and says the rate is a sample | Pass | Family Room: good for up to 4 pax. Sample rate from ₱2,600 a night for the whole room; the owner confirms your total. |
| 49 | + button counts up from empty (1, 2, 3) | Pass | — |
| 50 | − button counts down | Pass | — |
| 51 | − never goes below 1 | Pass | — |
| 52 | check-out before check-in is refused clearly | Pass | Check-out must be at least one day after check-in. |
| 53 | no message while dates are invalid | Pass | — |
| 54 | the bad field is marked invalid | Pass | — |
| 55 | same-day check-out is refused | Pass | — |
| 56 | past check-in is refused | Pass | — |
| 57 | check-in only asks for check-out too | Pass | — |
| 58 | check-out only asks for check-in too | Pass | — |
| 59 | check-in today is allowed | Pass | — |
| 60 | too many guests: explains and suggests a room that fits | Pass | The Couple Room is good for up to 2 pax. For 3 pax, the Family Room fits (good for 4).Switch to the Family Room |
| 61 | 'Switch to' changes the room and clears the error | Pass | — |
| 62 | group bigger than every room is pointed to the owner | Pass | — |
| 63 | guest count '0' is refused | Pass | — |
| 64 | guest count '-2' is refused | Pass | — |
| 65 | guest count '2.5' is refused | Pass | — |
| 66 | valid inputs write the message | Pass | — |
| 67 | exact check-in date, no day shift | Pass | Check-in: Sat, 19 Dec 2026 |
| 68 | check-out date and 2 nights | Pass | — |
| 69 | guests (pax), notes and name included | Pass | — |
| 70 | the whole message shows without scrolling the box | Pass | — |
| 71 | no 'booking confirmed' language | Pass | — |
| 72 | every rate is labelled as a sample | Pass | — |
| 73 | Copy puts the message on the clipboard | Pass | — |
| 74 | copy status says nothing was sent | Pass | — |
| 75 | demo: note shown, no Messenger or Share button | Pass | — |
| 76 | if copying is blocked, the text is selected with instructions | Pass | — |
| 77 | no dates gives a 'not set yet' message | Pass | — |
| 78 | demo directions: no map pin, explains why | Pass | — |
| 79 | no JS errors during the journey | Pass | — |
| 80 | FAQ answer opens when tapped | Pass | — |
| 81 | FAQ explains rates are per room, not per head | Pass | — |
| 82 | FAQ says nothing is paid on the website | Pass | — |
| 83 | contact shows Messenger and call cards as pending in demo (no fake numbers) | Pass | — |
| 84 | every footer link points to a real section | Pass | — |
| 85 | Back to top returns to the very top | Pass | scrollY=49 |
| 86 | footer has brand, Explore, Your stay and Contact columns | Pass | — |
| 87 | [Pacific/Kiritimati] message dates match what was picked | Pass | — |
| 88 | [America/Los_Angeles] message dates match what was picked | Pass | — |
| 89 | [Pacific/Pago_Pago] message dates match what was picked | Pass | — |
| 90 | keyboard reaches nav, rooms, directions and every form control | Pass | Pine Haven / Rooms / Inclusions / Location / FAQ / Contact / For owners / Ask about dates / See rooms and rates / Ask ab |
| 91 | every keyboard stop shows a visible focus ring | Pass | — |
| 92 | arrow keys move between rooms in the picker | Pass | — |
| 93 | Enter on 'Ask about this room' selects the room | Pass | — |
| 94 | every illustration has a title for screen readers | Pass | — |
| 95 | axe-core desktop: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 96 | axe-core phone: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 97 | fog animation off for reduced-motion users | Pass | — |
| 98 | button spring transition off for reduced-motion users | Pass | — |
| 99 | glass buttons turn solid for reduced-transparency users | Pass | none |
| 100 | no JS: rooms, rules and contact readable | Pass | — |
| 101 | no JS: plain fallback replaces the helper, no bottom bar | Pass | — |
| 102 | no JS: nav links jump to sections | Pass | — |
| 103 | no JS: directions explanation opens | Pass | — |
| 104 | no JS: room button goes to the inquiry section | Pass | — |
| 105 | live, nothing configured: no Messenger button | Pass | — |
| 106 | live, nothing configured: no directions button | Pass | — |
| 107 | live, nothing configured: contact says 'being set up', no links | Pass | — |
| 108 | live, configured: Messenger link opens the configured URL in a new tab | Pass | — |
| 109 | live, configured: copy status says to paste in Messenger | Pass | — |
| 110 | live, configured: Messenger, tel and mailto contact links | Pass | ['https://m.me/test-page-example', 'tel:+639123456789', 'mailto:owner@example.com'] |
| 111 | live, configured: phone also shown as text | Pass | — |
| 112 | live, configured: directions uses the approved pin | Pass | — |
| 113 | live, configured: demo note hidden | Pass | — |
| 114 | live, unsafe values are all rejected | Pass | — |
| 115 | a typo in mode falls back to demo | Pass | — |
| 116 | each card's visible price, size and name match its data- attributes | Pass | — |
Full-page screenshots from this run are in `tests/screenshots/`.

## Outstanding issues

- **Real phone:** the page hasn't been checked on a real phone yet.
- **Photos:** the illustrations are original art. A real client needs approved photos.
- **Sample content:** rates, inclusions, rules, FAQ answers and travel times are all examples.
- **The ₱ sign:** the embedded fonts don't include it, so the phone draws it from its system font.
- **Your contact details:** the "For owners" section uses your email and portfolio link. Change them in the `FOR OWNERS` section if needed.

## Run the tests yourself

```bash
python3 -m http.server 8001            # terminal 1, in the folder with index.html
pip install playwright && python3 -m playwright install chromium
CHROME="" python3 tests/run_tests.py   # terminal 2
```
