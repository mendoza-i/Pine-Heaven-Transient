# Pine Haven — Transient House (single-file portfolio concept)

A mobile-first, one-page website for a small Baguio transient house. Guests swipe through the rooms, check what's included and what's nearby, then write one clear message to the owner about their dates.

**Everything is in `index.html`:** content, styles, script, illustrations and fonts. Upload that one file to any static host and it works. It loads nothing from other servers.

> Pine Haven is a fictional portfolio concept. The footer says so, and the page carries `noindex`. That keeps it out of search results, but it is not privacy protection.

## Run it

```bash
python3 -m http.server 8001
```

Open http://localhost:8001. You can also double-click `index.html`, since everything is inside it.

## How the file is laid out

Search for these comment headings in `index.html`. Each section's CSS sits right above its HTML, so what you're changing is all in one place.

| Comment heading | What it holds |
|---|---|
| `<style>` in `<head>` | Colour tokens (`--pine`, `--cream`…), fonts, base text |
| `BUTTONS` | Every button style: solid, glass, small, round |
| `HEADER`, `HERO` | Logo, section links, headline, the hillside scene |
| `ROOMS` | The three room cards, and the carousel on phones |
| `WHAT'S INCLUDED` | Check-in/out times, amenities, house rules |
| `LOCATION` | Area sketch, nearby travel times, directions |
| `INQUIRY HELPER` | The form and the message preview |
| `CONTACT`, `FOOTER`, `BOTTOM BAR` | Contact block, footer note, phone action bar |
| `<script>` near the end | `SITE_CONFIG` first, then the behaviour |
| Fonts `<style>` at the end of `<head>` | Fraunces and Figtree, stored as text (base64). You don't need to edit this. |

## The buttons (why they feel like Apple's)

- **Depth:** the solid pine buttons have a lighter top edge, a darker bottom edge, a soft shadow underneath and a faint gloss on the top half. Together these read as a raised, lit surface.
- **Glass:** glass buttons are see-through white with `backdrop-filter: blur() saturate()`. The page behind them blurs, like iOS controls.
- **Spring:** pressing shrinks the button quickly (80 ms). Letting go springs it back with a tiny overshoot, using the curve `cubic-bezier(.34, 1.56, .64, 1)`. A value above 1 is what makes it overshoot.
- **iPhone press states:** Safari only shows `:active` styles if the page listens for touches. One line in the script (`touchstart`) handles that.
- **Accessibility:** people who turn on Reduce Motion get no animation. People who turn on Reduce Transparency get solid buttons instead of glass.

## Mobile features

- **Rooms carousel:** one card per swipe, with the next card peeking in. Previous and Next buttons and the arrow keys also work. On wide screens it becomes a 3-column grid.
- **Bottom bar:** shows the lowest rate and an **Ask about dates** button within thumb reach. It hides at the top of the page and when the form is on screen. Big booking sites use the same pattern.
- **Segmented room picker:** a white pill slides to the room you tap. It's built from real radio buttons, so keyboards and screen readers handle it.
- **Guest stepper:** − and + buttons, with a number box you can still type into.
- **iPhone zoom:** inputs use a 16 px font, because smaller text makes iPhones zoom in when you tap a field.
- **Notches and home bars:** `viewport-fit=cover` plus `env(safe-area-inset-*)` padding keep content clear of the notch and the home bar.

## Where to change things

| To change… | Where in `index.html` |
|---|---|
| A room's price | The card's `data-rate="2600"` **and** the visible `₱2,600` on the same card |
| Room size, name | `data-capacity`, `data-name`, plus the "Sleeps" chip and the `<h3>` |
| Times, amenities, rules | `WHAT'S INCLUDED` section |
| Nearby places | `.nearby` list in `LOCATION` |
| Colours | Tokens at the top of the first `<style>` |
| Button look | `BUTTONS` section |
| Message wording | `buildMessage` in the script |
| Contact details | `SITE_CONFIG` at the top of the script |

**Example: set the Family Room to ₱2,800.** Change `data-rate="2600"` to `2800` and `₱2,600` to `₱2,800` on that card. Refresh. The room picker hint updates by itself. The bottom bar always shows the cheapest room, so it won't change for this edit. Test 105 fails if the two numbers on a card don't match.

## Going live with a real client

1. Collect the owner's approved Messenger link, phone, email and map pin.
2. In `SITE_CONFIG`, set `mode: "live"` and fill them in. Only `https://` links are accepted. Anything missing or unsafe is hidden ("fails closed"), so there are never dead buttons.
3. In live mode, phones also get a **Share…** button. It opens the phone's share sheet, so the guest can send the message straight to Messenger.
4. Copy the contact details into the `<noscript>` block, replace every sample (rooms, rates, rules, travel times, illustrations), and change the footer note.
5. Remove `<meta name="robots" content="noindex, nofollow">` only when the owner approves going public.
6. Test every contact route with the owner on a real phone before a paid launch.

## Publishing

Upload `index.html` to any static host: Cloudflare Pages, Netlify, Vercel, GitHub Pages, or Nginx on your M710q. Then open the public link on your phone and go through one full inquiry.

**Rollback:** keep the file in Git and tag each version you publish (`git tag v2.0`). To undo a bad publish, upload the previous tag's file.

## Case study (for your portfolio)

**Problem:** Small Baguio transient houses take bookings by hand through Messenger. Most guests browse on their phones and ask the same questions before they get to dates.

**What I built:** a mobile-first single page that answers those questions first, then writes one complete inquiry for the guest to copy. It has no booking engine, no payments and sends nothing, so it's cheap to run and honest to sell.

**Research:** Agoda and Booking.com are the most visited hotel sites in the Philippines (Semrush). From their mobile pages I took a sticky price-and-action bar, room cards that lead with an image, facts as chips, and nearby places with travel times. OTA listings for Hotel Veniz in Baguio lead with walking distance to Burnham Park and Session Road, which is why the location section lists nearby places.

**Decisions:**
- Room facts live once, on the cards.
- Dates are local calendar days, never UTC.
- Live contact fails closed.
- Apple-style depth and spring motion, switched off for Reduce Motion and Reduce Transparency users.

**Evidence:** 105 automated browser checks pass, axe-core finds 0 violations on phone and desktop, and Lighthouse mobile scored Performance 99–100, Accessibility 100 and Best Practices 100. All of this was emulated, not run on a real phone.

**Results:** none yet. It's a concept.
