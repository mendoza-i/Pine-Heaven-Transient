# Pine Haven (single-file version) — test record

**Run on:** 9 December 2026
**Where:** Cloud Linux workspace, headless Google Chrome driven by Playwright. Phone screens were **emulated** (390 px wide with touch). No real phone was available.
**Server:** `python3 -m http.server 8001` in the folder with `index.html`

## Summary

| Area | Result |
|---|---|
| Automated browser checks (`tests/run_tests.py`) | **105 / 105 pass** |
| axe-core 4.14.1 (WCAG 2 A/AA + best practice), phone and desktop | Pass, 0 violations (tests 84–85) |
| Lighthouse 13.7.0, mobile, simulated slow 4G | Performance 99–100 over two runs, Accessibility 100, Best Practices 100, **SEO 60** (see note) |
| Real iPhone or Android phone | **Not run.** Please test on your own phone before publishing. |
| Safari and Firefox | **Not run.** Chrome only. Glass buttons use `-webkit-backdrop-filter` for Safari, but this wasn't seen working in Safari. |
| Screen reader | **Not run.** Labels and titles were checked by script, not by ear. |
| Browser zoom to 200% | **Not run.** |
| Live contact routes with a real owner | **Not run, by design.** Only fake test values were used (example.com, a placeholder m.me link). |

**Lighthouse SEO 60 is expected.** The only failing SEO check is "Page is blocked from indexing", which is the `noindex` tag. Remove it only for an approved real business.

**Lighthouse timings (mobile, simulated slow 4G):**

| Metric | Result | Note |
|---|---|---|
| First and largest contentful paint | 1.4–1.5 s | |
| Total blocking time | 0–90 ms | |
| Layout shift (CLS) | 0.035 | Good. Google's limit is 0.1. |

The page is slower to first paint than the earlier multi-file version (0.9 s). That's the trade-off for one file: the fonts (about 80 KB as text) are inside the HTML, so the browser has to download them before it can draw anything.

## Mobile checks done by script (emulated)

- Rooms swipe one card at a time; Previous and Next update "Room X of 3" (tests 34–39).
- The bottom bar appears after the hero, hides at the form, and takes its price from the cheapest room card (tests 30–33).
- The segmented room picker and the guest stepper work (tests 40–47).
- Every tap target is at least 44 px tall at all four widths (tests 3, 9, 15, 21).
- No horizontal page scrolling at 360, 390, 768 or 1440 px.
- Respects reduced motion and reduced transparency (tests 86–88).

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
| 28 | noindex meta present | Pass | — |
| 29 | check-in can't be set before today | Pass | — |
| 30 | bottom bar hidden at the top of the page | Pass | — |
| 31 | bottom bar appears after scrolling past the hero | Pass | — |
| 32 | bottom bar price comes from the cheapest room card | Pass | ₱1,500 / night |
| 33 | bottom bar hides when the inquiry form is on screen | Pass | — |
| 34 | carousel starts at room 1 of 3 | Pass | — |
| 35 | Next shows room 2 | Pass | — |
| 36 | Next again shows room 3 and disables Next | Pass | — |
| 37 | Previous goes back to room 2 | Pass | — |
| 38 | Left arrow key moves the carousel | Pass | — |
| 39 | cards snap one at a time when swiped | Pass | x mandatory |
| 40 | 'family' card button selects that room and focuses it | Pass | — |
| 41 | 'group' card button selects that room and focuses it | Pass | — |
| 42 | 'couple' card button selects that room and focuses it | Pass | — |
| 43 | guest can change the room; the pill slides to it | Pass | matrix(1, 0, 0, 1, 101, 0) |
| 44 | room hint shows capacity and says the rate is a sample | Pass | Family Room: sleeps up to 4. Sample rate from ₱2,600 a night; the owner confirms your total. |
| 45 | + button counts up from empty (1, 2, 3) | Pass | — |
| 46 | − button counts down | Pass | — |
| 47 | − never goes below 1 | Pass | — |
| 48 | check-out before check-in is refused clearly | Pass | Check-out must be at least one day after check-in. |
| 49 | no message while dates are invalid | Pass | — |
| 50 | the bad field is marked invalid | Pass | — |
| 51 | same-day check-out is refused | Pass | — |
| 52 | past check-in is refused | Pass | — |
| 53 | check-in only asks for check-out too | Pass | — |
| 54 | check-out only asks for check-in too | Pass | — |
| 55 | check-in today is allowed | Pass | — |
| 56 | too many guests: explains and suggests a room that fits | Pass | The Couple Room sleeps up to 2. For 3 guests, the Family Room fits (sleeps 4).Switch to the Family Room |
| 57 | 'Switch to' changes the room and clears the error | Pass | — |
| 58 | group bigger than every room is pointed to the owner | Pass | — |
| 59 | guest count '0' is refused | Pass | — |
| 60 | guest count '-2' is refused | Pass | — |
| 61 | guest count '2.5' is refused | Pass | — |
| 62 | valid inputs write the message | Pass | — |
| 63 | exact check-in date, no day shift | Pass | Check-in: Sat, 19 Dec 2026 |
| 64 | check-out date and 2 nights | Pass | — |
| 65 | guests, notes and name included | Pass | — |
| 66 | the whole message shows without scrolling the box | Pass | — |
| 67 | no 'booking confirmed' language | Pass | — |
| 68 | every rate is labelled as a sample | Pass | — |
| 69 | Copy puts the message on the clipboard | Pass | — |
| 70 | copy status says nothing was sent | Pass | — |
| 71 | demo: note shown, no Messenger or Share button | Pass | — |
| 72 | if copying is blocked, the text is selected with instructions | Pass | — |
| 73 | no dates gives a 'not set yet' message | Pass | — |
| 74 | demo directions: no map pin, explains why | Pass | — |
| 75 | no JS errors during the journey | Pass | — |
| 76 | [Pacific/Kiritimati] message dates match what was picked | Pass | — |
| 77 | [America/Los_Angeles] message dates match what was picked | Pass | — |
| 78 | [Pacific/Pago_Pago] message dates match what was picked | Pass | — |
| 79 | keyboard reaches nav, rooms, directions and every form control | Pass | Pine Haven / Rooms / What’s included / Location / Contact / Ask about dates / See the rooms / Ask about your dates / roo |
| 80 | every keyboard stop shows a visible focus ring | Pass | — |
| 81 | arrow keys move between rooms in the picker | Pass | — |
| 82 | Enter on 'Ask about this room' selects the room | Pass | — |
| 83 | every illustration has a title for screen readers | Pass | — |
| 84 | axe-core desktop: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 85 | axe-core phone: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 86 | fog animation off for reduced-motion users | Pass | — |
| 87 | button spring transition off for reduced-motion users | Pass | — |
| 88 | glass buttons turn solid for reduced-transparency users | Pass | none |
| 89 | no JS: rooms, rules and contact readable | Pass | — |
| 90 | no JS: plain fallback replaces the helper, no bottom bar | Pass | — |
| 91 | no JS: nav links jump to sections | Pass | — |
| 92 | no JS: directions explanation opens | Pass | — |
| 93 | no JS: room button goes to the inquiry section | Pass | — |
| 94 | live, nothing configured: no Messenger button | Pass | — |
| 95 | live, nothing configured: no directions button | Pass | — |
| 96 | live, nothing configured: contact says 'being set up', no links | Pass | — |
| 97 | live, configured: Messenger link opens the configured URL in a new tab | Pass | — |
| 98 | live, configured: copy status says to paste in Messenger | Pass | — |
| 99 | live, configured: Messenger, tel and mailto contact links | Pass | ['https://m.me/test-page-example', 'tel:+639123456789', 'mailto:owner@example.com'] |
| 100 | live, configured: phone also shown as text | Pass | — |
| 101 | live, configured: directions uses the approved pin | Pass | — |
| 102 | live, configured: demo note hidden | Pass | — |
| 103 | live, unsafe values are all rejected | Pass | — |
| 104 | a typo in mode falls back to demo | Pass | — |
| 105 | each card's visible price, size and name match its data- attributes | Pass | — |
Full-page screenshots from this run are in `tests/screenshots/`.

## Outstanding issues

- **Not tested on a real phone.** Do this before you share the link: open it on your phone, swipe the rooms, write a message, copy it.
- **Photos:** the rooms and the scene are original illustrations. A real client needs approved photos.
- **Sample content:** rates, times, rules and travel times are examples.
- **Peso sign:** the embedded fonts don't include "₱", so the phone draws that one character from its system font.
- **Live contact without JavaScript:** live contact links are added by the script. Copy the approved details into the `<noscript>` block before launch.

## Run the tests yourself

```bash
python3 -m http.server 8001            # terminal 1, in the folder with index.html
pip install playwright && python3 -m playwright install chromium
CHROME="" python3 tests/run_tests.py   # terminal 2
```

Add `AXE=/path/to/axe.min.js` (from the npm package `axe-core`) to include the accessibility rules.
