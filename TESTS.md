# Pine Haven Transient House website — test record

**File tested:** `index.html` (single-file site, version 2.2)
**Run on:** 9 December 2026
**Where:** Cloud Linux workspace, headless Google Chrome driven by Playwright. Phone screens were **emulated** (390 px wide with touch). No real phone was available.
**Server:** `python3 -m http.server 8001` in the folder with `index.html`

## Summary

| Area | Result |
|---|---|
| Automated browser checks (`tests/run_tests.py`) | **126 / 126 pass** |
| axe-core 4.14.1 (WCAG 2 A/AA + best practice), phone and desktop | Pass, 0 violations (tests 104–105) |
| Lighthouse 13.7.0, mobile, simulated slow 4G (two runs) | Performance 99, Accessibility 100, Best Practices 100, **SEO 60** (see note) |
| Real iPhone or Android phone | **Not run.** Test on your own phone before publishing. |
| Safari and Firefox | **Not run.** Chrome only. |
| Screen reader | **Not run.** Labels and titles were checked by script only. |
| Browser zoom to 200% | **Not run.** |
| Live contact routes with a real owner | **Not run, by design.** Only fake test values were used. |

**SEO 60 is expected.** The only failing SEO check is the intentional `noindex` tag. Remove it only for an approved real business.

**Lighthouse timings (mobile, simulated slow 4G):**

| Metric | Result |
|---|---|
| First and largest contentful paint | 1.6 s |
| Total blocking time | 0 ms |
| Layout shift (CLS) | 0 |

## What changed in version 2.2, and how it was checked

**Hero redesign (tests 38–45).** The hero is now a large illustration of the house with an inquiry bar.
- The price pill comes from the cheapest room card.
- The whole house stays visible on a 390 px phone.
- Choosing 5 pax picks the Group Suite and fills the full form.
- The message is written straight away, and the page scrolls to it.
- Bad dates show the error at the form.

**Phone menu (tests 46–49).** One Menu button replaces the row of links. It opens a frosted panel. Tapping a link, or pressing Escape, closes it. Without JavaScript it still opens and its links still work (test 112).

**FAQ and Contact removed (test 50).** The owner's contact details now live in the footer. In live mode they're filled in there from `SITE_CONFIG` (tests 115–124).

## Other areas covered

| Area | Tests |
|---|---|
| Room carousel | 51–56 |
| Room buttons, picker and pax stepper | 57–64 |
| Bottom bar | 34–37 |
| Footer | 93–95 |
| Keyboard and focus rings | 99–100 |
| Tap targets of 44 px at all four widths | 3, 9, 15, 21 |
| Reduced motion and transparency | 106–108 |

**Test-harness note:** the no-JavaScript checks run with reduced motion turned on. With JavaScript off, Playwright can't tell when the menu's opening animation has finished, so it won't click inside it. This is a quirk of the test tool, not of the site.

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
| 38 | hero shows the house illustration with a title | Pass | — |
| 39 | hero price pill comes from the cheapest room | Pass | From ₱1,500 a night |
| 40 | the whole house is visible in the phone hero | Pass | [23, 26] |
| 41 | hero pax stepper counts up | Pass | — |
| 42 | hero bar fills the full form and picks a room that fits 5 pax | Pass | — |
| 43 | hero bar writes the message straight away | Pass | — |
| 44 | hero bar scrolls the guest to the message | Pass | — |
| 45 | hero bar with check-out before check-in shows the error at the form | Pass | — |
| 46 | phone header shows a Menu button, not a row of links | Pass | — |
| 47 | Menu opens a panel with the section links | Pass | — |
| 48 | tapping a menu link closes the menu and goes to the section | Pass | — |
| 49 | Escape closes the menu | Pass | — |
| 50 | FAQ and Contact sections are removed | Pass | — |
| 51 | carousel starts at room 1 of 3 | Pass | — |
| 52 | Next shows room 2 | Pass | — |
| 53 | Next again shows room 3 and disables Next | Pass | — |
| 54 | Previous goes back to room 2 | Pass | — |
| 55 | Left arrow key moves the carousel | Pass | — |
| 56 | cards snap one at a time when swiped | Pass | x mandatory |
| 57 | 'family' card button selects that room and focuses it | Pass | — |
| 58 | 'group' card button selects that room and focuses it | Pass | — |
| 59 | 'couple' card button selects that room and focuses it | Pass | — |
| 60 | guest can change the room; the pill slides to it | Pass | matrix(1, 0, 0, 1, 101, 0) |
| 61 | room hint shows capacity and says the rate is a sample | Pass | Family Room: good for up to 4 pax. Sample rate from ₱2,600 a night for the whole room; the owner confirms your total. |
| 62 | + button counts up from empty (1, 2, 3) | Pass | — |
| 63 | − button counts down | Pass | — |
| 64 | − never goes below 1 | Pass | — |
| 65 | check-out before check-in is refused clearly | Pass | Check-out must be at least one day after check-in. |
| 66 | no message while dates are invalid | Pass | — |
| 67 | the bad field is marked invalid | Pass | — |
| 68 | same-day check-out is refused | Pass | — |
| 69 | past check-in is refused | Pass | — |
| 70 | check-in only asks for check-out too | Pass | — |
| 71 | check-out only asks for check-in too | Pass | — |
| 72 | check-in today is allowed | Pass | — |
| 73 | too many guests: explains and suggests a room that fits | Pass | The Couple Room is good for up to 2 pax. For 3 pax, the Family Room fits (good for 4).Switch to the Family Room |
| 74 | 'Switch to' changes the room and clears the error | Pass | — |
| 75 | group bigger than every room is pointed to the owner | Pass | — |
| 76 | guest count '0' is refused | Pass | — |
| 77 | guest count '-2' is refused | Pass | — |
| 78 | guest count '2.5' is refused | Pass | — |
| 79 | valid inputs write the message | Pass | — |
| 80 | exact check-in date, no day shift | Pass | Check-in: Sat, 19 Dec 2026 |
| 81 | check-out date and 2 nights | Pass | — |
| 82 | guests (pax), notes and name included | Pass | — |
| 83 | the whole message shows without scrolling the box | Pass | — |
| 84 | no 'booking confirmed' language | Pass | — |
| 85 | every rate is labelled as a sample | Pass | — |
| 86 | Copy puts the message on the clipboard | Pass | — |
| 87 | copy status says nothing was sent | Pass | — |
| 88 | demo: note shown, no Messenger or Share button | Pass | — |
| 89 | if copying is blocked, the text is selected with instructions | Pass | — |
| 90 | no dates gives a 'not set yet' message | Pass | — |
| 91 | demo directions: no map pin, explains why | Pass | — |
| 92 | no JS errors during the journey | Pass | — |
| 93 | every footer link points to a real section | Pass | — |
| 94 | Back to top returns to the very top | Pass | scrollY=45 |
| 95 | footer has brand, Explore, Your stay and Contact columns | Pass | — |
| 96 | [Pacific/Kiritimati] message dates match what was picked | Pass | — |
| 97 | [America/Los_Angeles] message dates match what was picked | Pass | — |
| 98 | [Pacific/Pago_Pago] message dates match what was picked | Pass | — |
| 99 | keyboard reaches nav, rooms, directions and every form control | Pass | Pine Haven / Rooms / Inclusions / Location / For owners / Ask about dates / q-checkin / q-checkin / q-checkin / q-checki |
| 100 | every keyboard stop shows a visible focus ring | Pass | — |
| 101 | arrow keys move between rooms in the picker | Pass | — |
| 102 | Enter on 'Ask about this room' selects the room | Pass | — |
| 103 | every illustration has a title for screen readers | Pass | — |
| 104 | axe-core desktop: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 105 | axe-core phone: no WCAG 2 A/AA or best-practice violations | Pass | — |
| 106 | fog animation off for reduced-motion users | Pass | — |
| 107 | button spring transition off for reduced-motion users | Pass | — |
| 108 | glass buttons turn solid for reduced-transparency users | Pass | none |
| 109 | no JS: hero, rooms, rules and footer contact readable | Pass | — |
| 110 | no JS: hero bar hidden, a plain 'See rooms and rates' button instead | Pass | — |
| 111 | no JS: plain fallback replaces the helper, no bottom bar | Pass | — |
| 112 | no JS: the Menu still opens and its links jump to sections | Pass | — |
| 113 | no JS: directions explanation opens | Pass | — |
| 114 | no JS: room button goes to the inquiry section | Pass | — |
| 115 | live, nothing configured: no Messenger button | Pass | — |
| 116 | live, nothing configured: no directions button | Pass | — |
| 117 | live, nothing configured: contact says 'being set up', no links | Pass | — |
| 118 | live, configured: Messenger link opens the configured URL in a new tab | Pass | — |
| 119 | live, configured: copy status says to paste in Messenger | Pass | — |
| 120 | live, configured: Messenger, tel and mailto contact links | Pass | ['https://m.me/test-page-example', 'tel:+639123456789', 'mailto:owner@example.com'] |
| 121 | live, configured: phone also shown as text | Pass | — |
| 122 | live, configured: directions uses the approved pin | Pass | — |
| 123 | live, configured: demo note hidden | Pass | — |
| 124 | live, unsafe values are all rejected | Pass | — |
| 125 | a typo in mode falls back to demo | Pass | — |
| 126 | each card's visible price, size and name match its data- attributes | Pass | — |
Full-page screenshots from this run are in `tests/screenshots/`.

## Outstanding issues

- **Real phone:** the page hasn't been checked on one yet. Swipe the rooms and try the hero bar.
- **Photos:** the house and rooms are original illustrations. A real client needs approved photos. The hero is built so a photo can replace the illustration (see README).
- **Sample content:** rates, inclusions, rules and travel times are examples.
- **The ₱ sign:** the embedded fonts don't include it, so the phone draws it from its system font.

## Run the tests yourself

```bash
python3 -m http.server 8001            # terminal 1, in the folder with index.html
pip install playwright && python3 -m playwright install chromium
CHROME="" python3 tests/run_tests.py   # terminal 2
```
