"""Builds the pages into the repository root.  Run: python3 src/build.py https://your-address"""
import json, sys, pathlib, html
from urllib.parse import quote
from stays import STAYS, TOWNS
from prices import PRICES, CHECKED
from planner import trips, SECTION

DOMAIN = (sys.argv[1] if len(sys.argv) > 1 else "").rstrip("/")
OUT = pathlib.Path(__file__).resolve().parent.parent
(OUT / "destinations").mkdir(parents=True, exist_ok=True)
NAME = "Rudrapath Tour & Travels"
IG = "https://www.instagram.com/rudrapath_tour_travels"
e = html.escape

# slug, name, region, category, days, best time, colour1, colour2, intro, highlights, getting there, plan
D = [
 ("kedarnath","Kedarnath","Uttarakhand","Pilgrimage","5 to 6 days","May to June, September to October","#1b4f72","#7fb3d5",
  "A high Himalayan temple of Lord Shiva, one of the twelve Jyotirlingas, reached by a mountain trek from Gaurikund.",
  ["Kedarnath Temple darshan","Trek from Gaurikund, about 16 to 18 km","Guptkashi and Triyuginarayan temples"],
  "Road from Haridwar or Rishikesh to Sonprayag, then the trek. Pony, palki and helicopter services run in season.",
  ["Haridwar or Rishikesh to Guptkashi","Drive to Sonprayag and trek to Kedarnath","Morning darshan and trek down","Return drive to Rishikesh or Haridwar","Buffer day for weather"]),
 ("char-dham-yatra","Char Dham Yatra","Uttarakhand","Pilgrimage","10 to 12 days","May to June, September to October","#5b2c6f","#d7a86e",
  "The four Himalayan shrines of Yamunotri, Gangotri, Kedarnath and Badrinath in one journey.",
  ["Yamunotri and Gangotri","Kedarnath Jyotirlinga","Badrinath Temple and Mana village"],
  "Starts from Haridwar, Rishikesh or Dehradun by road. Government yatra registration is required.",
  ["Haridwar to Barkot","Yamunotri darshan","Drive to Uttarkashi","Gangotri darshan","Drive to Guptkashi","Trek to Kedarnath","Return to Guptkashi","Drive to Badrinath","Badrinath and Mana","Return to Rishikesh"]),
 ("kashi-ayodhya","Varanasi and Ayodhya","Uttar Pradesh","Pilgrimage","4 to 5 days","October to March","#a04000","#f5b041",
  "Kashi Vishwanath darshan, the evening Ganga aarti on the ghats and the Ram Mandir in Ayodhya.",
  ["Kashi Vishwanath Temple","Ganga aarti at Dashashwamedh Ghat","Ram Mandir, Ayodhya"],
  "Fly or take a train to Varanasi; Ayodhya is a few hours away by road or rail.",
  ["Arrive in Varanasi, evening aarti","Dawn boat ride and Kashi Vishwanath","Drive to Ayodhya","Ram Mandir darshan and departure"]),
 ("ujjain-omkareshwar","Ujjain and Omkareshwar","Madhya Pradesh","Pilgrimage","3 to 4 days","October to March","#7b241c","#e59866",
  "Two Jyotirlingas in one short trip: Mahakaleshwar in Ujjain and Omkareshwar on the Narmada.",
  ["Mahakaleshwar Temple and Bhasma Aarti","Mahakal Lok corridor","Omkareshwar island temple"],
  "Indore is the nearest major airport; Ujjain is well connected by rail.",
  ["Arrive in Indore and drive to Ujjain","Mahakaleshwar darshan and local temples","Drive to Omkareshwar","Return to Indore"]),
 ("kashmir","Kashmir","Jammu and Kashmir","Mountains","5 to 7 days","April to October; December to February for snow","#0e6655","#a3e4d7",
  "Shikara rides on Dal Lake, Mughal gardens and the meadows of Gulmarg and Pahalgam.",
  ["Dal Lake houseboat","Gulmarg gondola","Pahalgam valleys"],
  "Fly into Srinagar, or travel by road from Jammu.",
  ["Arrive in Srinagar, shikara ride","Gulmarg day trip","Drive to Pahalgam","Pahalgam valleys","Mughal gardens and departure"]),
 ("himachal-manali","Shimla and Manali","Himachal Pradesh","Mountains","6 to 7 days","March to June, December to February","#154360","#aed6f1",
  "Pine hills, the Mall Road, Solang Valley and the Atal Tunnel road to Lahaul.",
  ["Shimla Mall Road and Ridge","Solang Valley","Atal Tunnel and Sissu"],
  "Road from Chandigarh or Delhi; flights to Chandigarh, Shimla or Kullu.",
  ["Chandigarh to Shimla","Shimla sightseeing","Drive to Manali","Solang Valley","Atal Tunnel and Sissu","Return"]),
 ("rajasthan","Rajasthan","Jaipur, Jodhpur, Udaipur","Heritage","6 to 8 days","October to March","#943126","#f8c471",
  "Forts, palaces, desert evenings and lake city sunsets across royal Rajasthan.",
  ["Amber Fort, Jaipur","Mehrangarh Fort, Jodhpur","Lake Pichola, Udaipur"],
  "Fly or take a train to Jaipur, then travel by private road transfer.",
  ["Arrive in Jaipur","Amber Fort and old city","Drive to Jodhpur","Mehrangarh Fort","Drive to Udaipur via Ranakpur","Lake Pichola and departure"]),
 ("kerala","Kerala","South India","Beaches and nature","5 to 7 days","September to March","#145a32","#7dcea0",
  "Tea gardens in Munnar, a backwater houseboat in Alleppey and beaches to finish.",
  ["Munnar tea estates","Alleppey houseboat","Kovalam or Varkala beach"],
  "Fly into Kochi or Thiruvananthapuram.",
  ["Kochi to Munnar","Munnar sightseeing","Drive to Thekkady","Alleppey houseboat","Beach day and departure"]),
]

FAQ = [
 ("How do I book a trip with Rudrapath Tour & Travels?","Fill in the trip request form with your destination, dates and number of travellers, then send it to us. We reply with an itinerary and a quote. Your booking is confirmed once you approve the quote and pay the advance."),
 ("How can I pay?","By UPI, bank transfer, or card or payment link. Pay 50% in advance to confirm and the balance before your trip starts, or pay in full at once."),
 ("Can I cancel and get a refund?","If you cancel 15 days or more before the trip, the advance is refunded in full; 7 to 14 days before, half of it; less than 7 days before, none of it. Approved refunds are paid within 7 working days."),
 ("How much does a tour package cost?","The price depends on travel dates, group size, hotel category and transport. Send a request and we will prepare a quote for your trip. There is no charge for asking."),
 ("Can you customise the itinerary?","Yes. Tell us how many days you have, your pace and any places you want to add or skip."),
 ("When is the Char Dham Yatra open?","The shrines usually open around late April or May and close around October or November. Exact dates are announced each year, so check them before you book travel."),
 ("Is registration needed for Kedarnath and Char Dham?","Yes. The Uttarakhand government requires yatra registration for pilgrims. Ask us about it when you send your request."),
 ("Is the Kedarnath trek suitable for senior citizens?","The trek is long and at high altitude. Get a doctor's advice first. Pony, palki and helicopter options are available in season, subject to availability and weather."),
 ("Do you arrange group, family and couple tours?","Choose your group size and trip type in the request form and tell us what you need."),
 ("What documents should I carry?","Carry a government photo ID for every traveller, your booking confirmation and, for pilgrimage routes that need it, your yatra registration."),
 ("What happens if the weather disrupts the plan?","Mountain roads and helicopter services can close at short notice. Keep a spare day. If the trip cannot go ahead, we offer a new date or refund the amount we can recover. See our cancellation and refund policy."),
]

def out(url, text):
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{text}</a>'

def stays_block(slug):
    rows = ""
    for name, area, kind, src in STAYS[slug]:
        q = quote(f"{name} {area}")
        rows += (f'<div class="panel stay"><span class="tag">{kind}</span><h3>{e(name)}</h3><p class="meta">{e(area)} · found on {src}</p><p class="links">'
                 + out("https://www.google.com/maps/search/?api=1&query=" + q, "Google Maps")
                 + out("https://www.tripadvisor.in/Search?q=" + q, "Tripadvisor reviews") + '</p></div>')
    more = "".join(f'<p class="links"><b>More in {e(t)}:</b>'
        + out(f"https://www.airbnb.co.in/s/{quote(t)}--India/homes", "Airbnb homestays")
        + out("https://www.google.com/maps/search/?api=1&query=" + quote("hotels in " + t), "Hotels on Google Maps")
        + out("https://www.tripadvisor.in/Search?q=" + quote("hotels in " + t), "Tripadvisor") + '</p>' for t in TOWNS[slug])
    return (f'<div class="steps">{rows}</div>{more}<p class="meta">These are suggestions, not partners, and we have not inspected them. '
            'Check current ratings, prices and availability on the linked sites.</p>')

NOTICE = (f"These are other companies' online prices seen on {CHECKED}, not our prices. Some may be out of date. "
          "Fares change daily. Ask us for your quote.")

def price_block(slug):
    p = PRICES[slug]
    def table(cap, rows):
        return (f'<div class="tablewrap"><table><caption>{cap}</caption><tbody>'
                + "".join(f'<tr><th scope="row">{e(a)}</th><td><b>{e(b)}</b></td><td>{out(u, e(s))}</td></tr>' for a,b,s,u in rows)
                + '</tbody></table></div>')
    h = table("Travel, one way per adult", [(f"{m}: {r}", pr, s, u) for m,r,pr,s,u in p["travel"]])
    missing = [m for m in ("Train","Bus","Flight") if m not in {t[0] for t in p["travel"]}]
    if missing: h += f'<p class="meta">{" and ".join(missing)} fare: ask us.</p>'
    h += table("Tour packages, per person", p["packages"])
    h += table("Hotel, per night", [p["hotel"]]) if p["hotel"] else '<p class="meta">Hotel price: ask us.</p>'
    return h + f'<p class="meta">{e(NOTICE)}</p>'

def art(c1, c2, category):
    extra = {"Pilgrimage":'<path d="M170 118V78l30-34 30 34v40z" fill="#fff" opacity=".92"/><path d="M200 44V24l18 6-18 7" stroke="#f0b44c" stroke-width="3" fill="#f0b44c"/><path d="M192 118v-18a8 8 0 0116 0v18z" fill="'+c1+'"/>',
             "Heritage":'<path d="M130 118V76h14v-10h12v10h14v-18q30-34 60 0v18h14V66h12v10h14v42z" fill="#fff" opacity=".92"/>',
             "Beaches and nature":'<path d="M110 118q50-16 100 0t190-4v26H0v-24q60 14 110 2z" fill="#fff" opacity=".8"/><path d="M280 116q-4-40 8-62" stroke="#fff" stroke-width="6" fill="none"/><path d="M288 54q-34-14-48 8q24-10 48-8q8-30 40-20q-26 2-40 20q30-6 40 20q-18-18-40-20z" fill="#fff"/>'}.get(category,"")
    return (f'<svg viewBox="0 0 400 140" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="140" fill="{c2}"/>'
            f'<circle cx="320" cy="36" r="18" fill="#fdebd0"/><path d="M0 140V96L90 34l70 58 60-48 100 72 40-24 40 30v18z" fill="{c1}"/>'
            f'<path d="M90 34L68 50l14-2 9 8 10-9 12 4zM220 44l-17 14 12-2 7 7 8-8 11 3z" fill="#fff"/>{extra}</svg>')

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</","<\\/") + '</script>'

def head(title, desc, path, root, schema, keywords):
    abs_ = ""
    if DOMAIN:
        abs_ = (f'<link rel="canonical" href="{DOMAIN}/{path}">\n<meta property="og:url" content="{DOMAIN}/{path}">\n'
                f'<meta property="og:image" content="{DOMAIN}/og.png">\n<meta name="twitter:image" content="{DOMAIN}/og.png">\n')
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<meta name="claude:search" content="Travel booking website with a day-by-day travel planner, destination guides, a trip request form and FAQs for pilgrimage and holiday tours in India. Teal and amber travel agency design.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(keywords)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b4f4c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(NAME)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
{abs_}<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}styles.css">
{"".join(ld(s) for s in schema)}
</head>
<body>
'''

LOGO = '<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 23l8-12 4 6 3-4 7 10z" fill="currentColor"/><circle cx="21" cy="9" r="2.5" fill="#f0b44c"/></svg>'

def nav(home):
    return f'''<div class="brandbar"><div class="wrap">
<a class="logo" href="{home or "#top"}">{LOGO}{e(NAME)}</a>
<nav aria-label="Main"><a href="{home}#destinations">Destinations</a><a href="{home}#planner">Travel planner</a><a href="{home}#how">How it works</a><a href="{home}#book">Book a trip</a><a href="{home}#payment">Payment</a><a href="{home}#faq">FAQ</a><a href="{home}#contact">Contact</a></nav>
</div></div>
'''

def foot(root, prefix):
    links = "".join(f'<a href="{prefix}{d[0]}.html">{e(d[1])} tour</a>' for d in D)
    return f'''<footer class="wrap"><div class="flinks">{links}<a href="{root}index.html#refund">Cancellation and refunds</a></div>
<p>© {e(NAME)}. Trip timings and routes are general guidance. Prices, availability and dates are confirmed in your quote.</p></footer>
<script src="{root}config.js"></script>
<script src="{root}app.js"></script>
'''

ORG = {"@context":"https://schema.org","@type":"TravelAgency","name":NAME,"sameAs":[IG],"areaServed":"IN","telephone":"+919932974706","email":"rudrapathtourtravels@gmail.com",
       "description":"Tour and travel booking for pilgrimage yatras and holiday packages across India."}
if DOMAIN: ORG.update({"url":DOMAIN+"/","image":DOMAIN+"/og.png"})

cats = ["All"] + list(dict.fromkeys(d[3] for d in D))
cards = "".join(f'''<article class="card dest" data-cat="{e(d[3])}">{art(d[6],d[7],d[3])}<div class="body">
<span class="tag">{e(d[3])}</span><h3><a href="destinations/{d[0]}.html">{e(d[1])} tour package</a></h3>
<p class="meta">{e(d[2])} · {e(d[4])}</p><p>{e(d[8])}</p>
<details><summary>Sample plan and best time</summary><p class="meta">Best time: {e(d[5])}</p><ol>{"".join(f"<li>{e(x)}</li>" for x in d[11])}</ol></details>
<details><summary>Travel, package and hotel prices</summary>{price_block(d[0])}</details>
<details><summary>Hotels and homestays</summary><ul>{"".join(f"<li>{e(x[0])} <span class='meta'>({x[2]}, {e(x[1])})</span></li>" for x in STAYS[d[0]])}</ul><p class="meta"><a href="destinations/{d[0]}.html#stays">Maps, reviews and Airbnb links</a></p></details>
<div class="actions end2"><button type="button" class="primary plan" data-dest="{e(d[1])}">Plan this trip</button><button type="button" class="book" data-dest="{e(d[1])}">Get a quote</button></div></div></article>''' for d in D)
options = "".join(f"<option>{e(d[1])}</option>" for d in D) + "<option>Somewhere else</option>"

schema = [ORG,
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
 {"@context":"https://schema.org","@type":"ItemList","name":"Tour destinations","itemListElement":[{"@type":"ListItem","position":i+1,"name":d[1]+" tour package", **({"url":f"{DOMAIN}/destinations/{d[0]}.html"} if DOMAIN else {})} for i,d in enumerate(D)]}]

HOT = '<script type="module">' + (pathlib.Path(__file__).parent / "hot.js").read_text().strip() + '</script>'

CUSTOM = '<fieldset class="c12 form custom"><legend>Customise your package (optional)</legend>\n<div class="f c4"><label for="r-budget">Budget per person (₹)</label><input type="number" id="r-budget" name="budget" min="0" inputmode="numeric" placeholder="Any amount"></div>\n<div class="f c4"><label for="r-meals">Meals</label><select id="r-meals" name="meals"><option value="">Suggest for me</option><option>Breakfast only</option><option>Breakfast and dinner</option><option>All meals</option><option>No meals</option></select></div>\n<div class="f c4"><label for="r-local">Local transport</label><select id="r-local" name="transport"><option value="">Suggest for me</option><option>Private car</option><option>Shared vehicle</option><option>Tempo traveller or coach</option><option>I will arrange it</option></select></div>\n<div class="c12 checks"><label class="check"><input type="checkbox" id="x-0" name="extras" value="Sightseeing">Sightseeing</label><label class="check"><input type="checkbox" id="x-1" name="extras" value="Temple darshan help">Temple darshan help</label><label class="check"><input type="checkbox" id="x-2" name="extras" value="Helicopter booking">Helicopter booking</label><label class="check"><input type="checkbox" id="x-3" name="extras" value="Airport or station pickup">Airport or station pickup</label><label class="check"><input type="checkbox" id="x-4" name="extras" value="Senior citizen assistance">Senior citizen assistance</label></div>\n<div class="f c6"><label for="r-pay">Payment plan</label><select id="r-pay" name="payment"><option>50% advance, balance before the trip</option><option>Full payment at once</option></select></div><div class="f c6"><label for="r-paym">Payment method</label><select id="r-paym" name="method"><option value="">Decide later</option><option>UPI</option><option>Bank transfer</option><option>Card or payment link</option></select></div>\n</fieldset>\n'

index = head(f"{NAME} | Char Dham, Kedarnath and India Tour Packages",
 "Book Char Dham, Kedarnath, Kashi, Kashmir, Himachal, Rajasthan and Kerala tour packages with Rudrapath Tour & Travels. Free travel planner and quotes.",
 "", "", schema,
 "Rudrapath Tour and Travels, travel booking, travel planner, India trip planner, tour packages India, Char Dham Yatra package, Kedarnath tour, Kashi Ayodhya tour, Kashmir tour package, Manali package, Rajasthan tour, Kerala holiday") + nav("") + f'''
<header class="top" id="top"><div class="wrap">
<h1>Char Dham yatra and India tour packages, planned for you</h1>
<p>Pick a destination and tell us your dates. Rudrapath Tour &amp; Travels sends back an itinerary and a quote before you pay anything.</p>
</div></header>
<div class="wrap lift"><form class="panel form" id="search">
<div class="f c4"><label for="s-dest">Where to</label><select id="s-dest">{options}</select></div>
<div class="f c3"><label for="s-date">Travel date</label><input type="date" id="s-date"></div>
<div class="f c2"><label for="s-pax">Travellers</label><input type="number" id="s-pax" min="1" max="60" value="2"></div>
<div class="f c3 end"><button class="primary" type="submit">Plan my trip</button></div>
</form></div>
<main class="wrap">
<section class="blk" id="destinations"><h2>Popular destinations</h2><p class="sub">Pilgrimage yatras and holidays. Each plan can be changed to suit you.</p>
<div class="chips" role="group" aria-label="Filter destinations">{"".join(f'<button type="button" class="filter" data-cat="{e(c)}" aria-pressed="{str(c=="All").lower()}">{e(c)}</button>' for c in cats)}</div>
<div class="cards">{cards}</div></section>
{SECTION.replace("{options}", options)}<section class="blk" id="how"><h2>How booking works</h2><div class="steps">
<div class="panel"><b>1. Plan and send your request</b><p>Use the travel planner or go straight to the booking form.</p></div>
<div class="panel"><b>2. Get your plan and quote</b><p>Check the day-by-day plan, inclusions and cancellation terms.</p></div>
<div class="panel"><b>3. Confirm and travel</b><p>Approve the quote and pay the 50% advance to confirm your booking.</p></div></div></section>
<section class="blk" id="book"><h2>Book your trip</h2><p class="sub">Nothing is charged at this step.</p>
<form class="panel form req" id="rform" name="trip-request" data-netlify="true" netlify-honeypot="company">
<input type="hidden" name="form-name" value="trip-request"><p hidden><label>Leave empty <input name="company"></label></p>
<div class="f c6"><label for="r-dest">Destination</label><select id="r-dest" name="destination">{options}</select></div>
<div class="f c6"><label for="r-from">Travelling from</label><input type="text" id="r-from" name="from" list="cities" placeholder="Any city" required><datalist id="cities"><option value="Delhi"><option value="Mumbai"><option value="Kolkata"><option value="Bengaluru"><option value="Chennai"><option value="Hyderabad"><option value="Pune"><option value="Ahmedabad"><option value="Lucknow"><option value="Patna"><option value="Siliguri"><option value="Guwahati"></datalist></div>
<div class="f c3"><label for="r-date">Travel date</label><input type="date" id="r-date" name="date"></div>
<div class="f c3"><label for="r-flex">Date flexibility</label><select id="r-flex" name="flexibility"><option value="">Exact date</option><option>A few days either side</option><option>A week either side</option><option>Any day that month</option><option>Dates not decided yet</option></select></div>
<div class="f c3"><label for="r-days">Number of days</label><input type="number" id="r-days" name="days" min="1" max="60" value="5"></div>
<div class="f c3"><label for="r-pax">Travellers</label><input type="number" id="r-pax" name="travellers" min="1" max="60" value="2"></div>
<div class="f c4"><label for="r-mode">Travel by</label><select id="r-mode" name="mode"><option value="">Suggest the best</option><option>Flight</option><option>Train</option><option>Bus</option><option>I will arrange it</option></select></div>
<div class="f c4"><label for="r-hotel">Hotel preference</label><select id="r-hotel" name="hotel"><option>Budget</option><option selected>Standard</option><option>Deluxe</option><option>Dharamshala or homestay</option></select></div>
<div class="f c4"><label for="r-type">Trip type</label><select id="r-type" name="type"><option>Family</option><option>Senior citizens</option><option>Couple</option><option>Friends or group</option><option>Solo</option><option>Business</option></select></div>
{CUSTOM}<div class="f c6"><label for="r-name">Your name</label><input type="text" id="r-name" name="name" autocomplete="name" required></div>
<div class="f c6"><label for="r-phone">Mobile number</label><input type="tel" id="r-phone" name="phone" autocomplete="tel" required></div>
<div class="f c12"><label for="r-notes">Anything else</label><textarea id="r-notes" name="notes" placeholder="Helicopter booking, wheelchair help, vegetarian meals"></textarea></div>
<div class="c12" id="r-planbox" hidden><label for="r-plan" class="legend">Your plan, sent with this request</label><textarea id="r-plan" name="plan" rows="8" readonly></textarea><button type="button" id="r-unplan">Remove plan</button></div>
<div class="c12 actions"><button type="submit" class="primary" id="r-send">Send trip request</button><span class="status" id="r-status" role="status"></span></div>
<div class="c12" id="r-fallback" hidden><label for="r-text" class="legend">Your request. Send it on WhatsApp or by email, or copy it.</label><textarea id="r-text" readonly rows="10"></textarea>
<div class="actions"><a class="btn primary" id="r-wa" target="_blank" rel="noopener" hidden>Open WhatsApp</a><a class="btn" id="r-mail" hidden>Open email app</a><a class="btn" id="r-gmail" target="_blank" rel="noopener" hidden>Open in Gmail</a><button type="button" id="r-copy">Copy request</button><a class="btn" href="{IG}" target="_blank" rel="noopener">Open Instagram</a></div></div>
</form></section>
<section class="blk" id="payment"><h2>Payment options</h2><p class="sub">Pay 50% in advance to confirm your booking, and the balance before your trip starts. You can also pay in full at once.</p>
<div class="steps"><div class="panel"><h3>UPI</h3><p>Google Pay, PhonePe, Paytm or any UPI app. <span id="upi-id">We send our UPI ID on WhatsApp with your quote.</span></p></div>
<div class="panel"><h3>Bank transfer</h3><p>NEFT or IMPS. We send the account details on WhatsApp with your quote.</p></div>
<div class="panel"><h3>Card or payment link</h3><p>Ask for a payment link and we send it on WhatsApp.</p></div></div>
<p class="note">Pay only after you have received your quote. Check that payment details come from our number, +91 99329 74706, and never share your OTP or UPI PIN.</p><p>Before you pay, read our <a href="#refund">cancellation and refund policy</a>.</p></section>
<section class="blk" id="refund"><h2>Cancellation and refund policy</h2><p class="sub">Days are counted back from the date your trip starts. To cancel, message us on WhatsApp at +91 99329 74706.</p>
<div class="panel"><div class="tablewrap"><table><caption>If you cancel</caption><tbody>
<tr><th scope="row">15 days or more before the trip</th><td><b>Full advance refunded</b></td></tr>
<tr><th scope="row">7 to 14 days before the trip</th><td><b>Half of the advance refunded</b></td></tr>
<tr><th scope="row">Less than 7 days before the trip</th><td><b>No refund of the advance</b></td></tr>
</tbody></table></div>
<p>If you have paid in full, these rules cover the 50% advance part. Ask us how the balance is refunded before you pay in full.</p>
<h3>If we cancel</h3><p>If we cancel your trip for our own reasons, you get back everything you paid us.</p>
<h3>Weather, landslides and closures</h3><p>If weather, a landslide, a road or temple closure or a similar event stops the trip, we offer you a new date or refund the amount we can recover.</p>
<h3>When you get your money</h3><p>Approved refunds are paid within 7 working days.</p></div></section>
<section class="blk" id="faq"><h2>Frequently asked questions</h2>
{"".join(f'<details class="panel qa"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)}</section>
<section class="blk" id="contact"><h2>Contact us</h2><p class="sub">Questions before you book? Message us.</p>
<div class="cards"><div class="panel"><h3>Instagram</h3><p><a href="{IG}" target="_blank" rel="noopener">@rudrapath_tour_travels</a></p></div></div><div class="cards" id="contact-extra"></div></section>
</main>
''' + foot("", "destinations/") + '<script src="trips.js"></script>\n<script src="planner.js"></script>\n' + HOT + "\n</body>\n</html>\n"
(OUT / "index.html").write_text(index)

for d in D:
    slug,name,region,cat,days,best,c1,c2,intro,hi,get,plan = d
    path = f"destinations/{slug}.html"
    title = f"{name} Tour Package ({days}) | Rudrapath Travels"
    desc = f"{name} tour package from {NAME}: hotels, homestays, {days} plan, best time to visit ({best}), how to reach and a free quote."
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home", **({"item":DOMAIN+"/"} if DOMAIN else {})},
        {"@type":"ListItem","position":2,"name":name, **({"item":f"{DOMAIN}/{path}"} if DOMAIN else {})}]}
    trip = {"@context":"https://schema.org","@type":"TouristTrip","name":name+" tour package","description":intro,"provider":ORG}
    page = head(title, desc, path, "../", [crumbs, trip], f"{name} tour package, {name} trip, {name} best time, {region} tour, {NAME}") + nav("../index.html") + f'''
<header class="top"><div class="wrap"><p><a href="../index.html">Home</a> › {e(name)}</p><h1>{e(name)} tour package</h1><p>{e(intro)}</p></div></header>
<main class="wrap">
<div class="banner-art">{art(c1,c2,cat)}</div>
<section class="blk"><h2>Trip at a glance</h2><div class="steps"><div class="panel"><b>Where</b><p>{e(region)}</p></div><div class="panel"><b>Duration</b><p>{e(days)}</p></div><div class="panel"><b>Best time</b><p>{e(best)}</p></div></div></section>
<section class="blk"><h2>Highlights</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in hi)}</ul></section>
<section class="blk"><h2>How to reach {e(name)}</h2><p>{e(get)}</p></section>
<section class="blk" id="prices"><h2>{e(name)} prices: train, bus, flight, packages</h2>{price_block(slug)}</section>
<section class="blk" id="stays"><h2>Hotels and homestays for {e(name)}</h2>{stays_block(slug)}</section>
<section class="blk"><h2>Sample itinerary</h2><ol>{"".join(f"<li>{e(x)}</li>" for x in plan)}</ol><p class="meta">The plan changes with your dates, starting city and weather.</p>
<p class="actions"><a class="btn primary" href="../index.html#plan-{slug}">Plan my {e(name)} trip</a><a class="btn" href="../index.html#book">Get a quote</a></p></section>
</main>
''' + foot("../", "") + "</body>\n</html>\n"
    (OUT / path).write_text(page)

(OUT/"trips.js").write_text("// Generated by src/build.py from src/planner.py\nwindow.TRIPS = " + json.dumps(trips(D, STAYS), ensure_ascii=False, indent=1) + ";\n")
base = DOMAIN or "https://YOUR-DOMAIN"
urls = [""] + [f"destinations/{d[0]}.html" for d in D]
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{base}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
(OUT/"favicon.svg").write_text(LOGO.replace('width="30" height="30"','xmlns="http://www.w3.org/2000/svg"').replace("currentColor","#0b6f6a"))
