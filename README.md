# Pine Haven Transient House — website (portfolio concept)

**Made for:** transient houses, small hotels, Airbnb hosts and homestays
**Sample property:** Pine Haven, a fictional transient house in Baguio City
**Version:** 2.2, 9 December 2026

A mobile-first, one-page website for a Baguio transient house. Guests (couples, families and barkadas) see:

- rooms by pax, with whole-room rates
- inclusions and house rules
- travel times from the house
They can also start straight from the hero: pick dates and pax, and the site writes one clear message to the owner. A "For owners" section at the bottom explains that the design works for any small place to stay, and how to get one.

**Everything is in `index.html`:** content, styles, script, illustrations and fonts. Upload that one file to publish. Keep the name `index.html`, because static hosts open that file first.

> Pine Haven is not a real property. The footer says so, and the page carries `noindex`.

## Files in this folder

| File | What it is |
|---|---|
| `index.html` | The whole website. This is the only file you upload. |
| `README.md` | This guide |
| `TESTS.md` | What was tested, the results, and what wasn't tested |
| `ASSETS.md` | Where every image and font came from, and their licences |
| `licenses/` | Font licence texts (SIL Open Font License) |
| `tests/run_tests.py` | 126 automated browser checks |
| `tests/screenshots/` | Full-page screenshots at 360, 390, 768 and 1440 px |

## Page sections, in order

Search `index.html` for `=== SECTION NAME ===` to jump to a section. Each section's CSS sits right above its HTML.

| # | Section | Who it's for | What it does |
|---|---|---|---|
| 1 | Header | Guests | Logo, links (Rooms, Inclusions, Location, For owners) and Ask about dates. On phones, one **Menu** button opens a frosted panel. |
| 2 | Hero | Guests | A large illustration of the house at dusk with the headline over it, a "From ₱1,500 a night" pill, and an **inquiry bar** (check-in, check-out, pax). |
| 3 | Rooms and rates | Guests | Swipeable room cards: pax, beds, own CR, rate per room per night |
| 4 | Inclusions and house rules | Guests | Check-in and check-out, what's included, rules |
| 5 | Location and getting around | Guests | Area sketch and travel times to Burnham Park, Session Road and SM |
| 6 | Ask if your dates are open | Guests | The inquiry helper. It writes the message for the guest to copy. |
| 7 | For owners | **Owners** | Made for transient houses, small hotels, Airbnb hosts and homestays, what the site includes, and how to contact you |
| 8 | Footer | Everyone | Brand, Explore, Website made for, Your stay, Contact (the owner's details on a live site), Back to top |
| 9 | Bottom bar | Phone guests | Rate and Ask about dates within thumb reach |

## How the hero works

- **The picture is the house.** It's a wide illustration (1600 × 940) whose size is set from the hero's height. On phones and tablets the house is centred. On wide screens it sits on the right, so the headline has clear space on the left. A dark fade at the bottom (and on the left, on desktop) keeps the white text readable.
- **The inquiry bar** copies its dates and pax into the full form, picks the smallest room that fits the group (5 pax picks the Group Suite), writes the message, and scrolls to it. If the dates are wrong, it scrolls to the form and shows the error there.
- **Swapping in a real photo:** replace the `<svg class="hero-scene">` with `<img class="hero-scene" src="..." alt="...">`, add `object-fit: cover` to `.hero-scene`, and remove the "Illustration" pill.

## Transient wording used on the page

| Term | Meaning |
|---|---|
| **pax** | Number of people. "Good for 4 pax" means the room fits 4. |
| **Own CR** | Private bathroom (comfort room) |
| **Whole-room rate** | The rate is per room per night, not per head. Every room card says "Whole room", because it's the first thing guests ask. |
| **Barkada** | A group of friends. The hero names both families and barkadas, the two main transient groups. |

## Where to change things

| To change… | Where in `index.html` |
|---|---|
| A room's rate | The card's `data-rate="2600"` **and** the visible `₱2,600` on the same card |
| Pax and name | `data-capacity`, `data-name`, plus the "Good for N pax" chip and the `<h3>` |
| Inclusions, rules | `INCLUSIONS AND HOUSE RULES` |
| Travel times | `.nearby` list in `LOCATION` |
| Your email and portfolio link | `FOR OWNERS` (the "Want one for your place?" card) |
| Owner contact for a live site | `SITE_CONFIG` at the top of the `<script>` |
| Colours, buttons | Tokens in the first `<style>`, and the `BUTTONS` section |

The last test fails if a card's visible rate, pax or name doesn't match its `data-` attributes, so you can't forget one of the two places.

## Going live for a real client

1. Collect the owner's approved Messenger link, phone, email and map pin.
2. In `SITE_CONFIG`, set `mode: "live"` and fill them in. Only `https://` links are accepted. Anything missing or unsafe stays hidden ("fails closed"). In live mode, phones also get a **Share…** button that opens the share sheet straight to Messenger.
3. Replace every sample: rooms, rates, rules, travel times and photos. The script fills the footer's Contact column from `SITE_CONFIG`. For visitors without JavaScript, also type the details into that list in the HTML. Then remove or rewrite the **For owners** section and the footer's concept note, since those are for your portfolio.
4. Remove `<meta name="robots" content="noindex, nofollow">` only when the owner approves going public.
5. Test every contact route with the owner on a real phone before a paid launch.

## Publishing and rollback

Upload `index.html` to any static host: Cloudflare Pages, Netlify, Vercel, GitHub Pages, or Nginx on your M710q. Then open the public link on your phone and go through one full inquiry. Keep the file in Git and tag each version you publish (`git tag v2.1`). To undo a bad publish, upload the previous tag's file.

## Case study (for your portfolio)

**Problem:** Baguio transient houses take bookings by hand through Messenger. Guests browse on their phones and ask the same questions before they get to dates: per room or per head? Can 5 of us fit? Can we cook? Is there parking?

**What I built:** a mobile-first single page that answers those questions first, then writes one complete inquiry (room, dates, nights, pax) for the guest to copy. It has no booking engine, no payments and sends nothing, so it's cheap to run and honest to sell. It's designed to adapt to transient houses, small hotels, Airbnb hosts and homestays.

**Research:** Agoda and Booking.com are the most visited hotel sites in the Philippines (Semrush). From their mobile pages I took a sticky price bar, image-first room cards, facts shown as chips, and nearby places with travel times. OTA listings for Hotel Veniz in Baguio lead with distance to Burnham Park and Session Road, which is why the location section lists nearby places.

**Evidence:** 126 automated browser checks pass, axe-core finds 0 violations, and Lighthouse mobile scored Performance 99, Accessibility 100 and Best Practices 100, with zero layout shift. All of this was emulated, not run on a real phone.

**Results:** none yet. It's a concept.
