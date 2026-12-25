# Trip planner data. Plain days are the core plan (same as build.py).
# "+1|", "+2|"... are optional days, added in that order when the traveller has more time.
HILL = ["Warm layers and a rain jacket","Sturdy walking shoes","Personal medicines","Photo ID for every traveller"]
YATRA = HILL + ["Yatra registration printout","Torch and power bank"]
PLAIN = ["Light cotton clothes, with a layer for evenings","Shoes that are easy to remove at temples","Photo ID for every traveller","Water bottle and sun protection"]
SEASON_YATRA = "The shrines are usually closed at this time of year. Choose May, June, September or October."
RAIN_HILL = "This is monsoon season in the hills, with a risk of landslides and road closures. Keep spare days."
P = {
 "kedarnath": dict(good=[5,6,9,10], closed=[12,1,2,3], closedNote=SEASON_YATRA, note={7:RAIN_HILL,8:RAIN_HILL,4:"The temple usually opens in late April or May. Check this year's opening date.",11:"The temple usually closes around early November. Check this year's closing date."}, pack=YATRA, days=[
  "Haridwar or Rishikesh to Guptkashi","Drive to Sonprayag and trek to Kedarnath","Morning darshan and trek down","+1|Rest day in Guptkashi, with Triyuginarayan and Ukhimath temples","+2|Day trip to Chopta and Tungnath","Return drive to Rishikesh or Haridwar","Buffer day for weather"]),
 "char-dham-yatra": dict(good=[5,6,9,10], closed=[12,1,2,3], closedNote=SEASON_YATRA, note={7:RAIN_HILL,8:RAIN_HILL,4:"The shrines usually open in late April or May. Check this year's opening dates.",11:"The shrines usually close by November. Check this year's closing dates."}, pack=YATRA, days=[
  "Haridwar to Barkot","Yamunotri darshan","Drive to Uttarkashi","Gangotri darshan","Drive to Guptkashi","Trek to Kedarnath","Return to Guptkashi","+1|Rest day in Guptkashi","Drive to Badrinath","Badrinath and Mana","+2|Spare day for weather and road delays","Return to Rishikesh","+3|Rishikesh: Ganga aarti and Laxman Jhula area"]),
 "kashi-ayodhya": dict(good=[10,11,12,1,2,3], closed=[], closedNote="", note={4:"Days can be very hot. Plan temple visits early.",5:"Days can be very hot. Plan temple visits early.",6:"Days can be very hot. Plan temple visits early."}, pack=PLAIN, days=[
  "Arrive in Varanasi, evening aarti","Dawn boat ride and Kashi Vishwanath","+1|Sarnath and Varanasi's weaving lanes","+2|Prayagraj: Triveni Sangam","Drive to Ayodhya","Ram Mandir darshan and departure"]),
 "ujjain-omkareshwar": dict(good=[10,11,12,1,2,3], closed=[], closedNote="", note={4:"Days can be very hot. Plan temple visits early.",5:"Days can be very hot. Plan temple visits early."}, pack=PLAIN, days=[
  "Arrive in Indore and drive to Ujjain","Mahakaleshwar darshan and local temples","Drive to Omkareshwar","+1|Maheshwar ghats and fort","+2|Mandu palaces day trip","Return to Indore"]),
 "kashmir": dict(good=[4,5,6,7,8,9,10,12,1,2], closed=[], closedNote="", note={}, pack=HILL, days=[
  "Arrive in Srinagar, shikara ride","Gulmarg day trip","+1|Sonamarg day trip","+2|Doodhpathri meadows","Drive to Pahalgam","Pahalgam valleys","Mughal gardens and departure"]),
 "himachal-manali": dict(good=[3,4,5,6,12,1,2], closed=[], closedNote="", note={7:RAIN_HILL,8:RAIN_HILL}, pack=HILL, days=[
  "Chandigarh to Shimla","Shimla sightseeing","+2|Kufri and Naldehra","Drive to Manali","Solang Valley","Atal Tunnel and Sissu","+1|Naggar Castle and Old Manali","+3|Manikaran and Kasol day trip","Return"]),
 "rajasthan": dict(good=[10,11,12,1,2,3], closed=[], closedNote="", note={4:"Days can be very hot. Plan forts early in the morning.",5:"Days can be very hot. Plan forts early in the morning.",6:"Days can be very hot. Plan forts early in the morning."}, pack=PLAIN, days=[
  "Arrive in Jaipur","Amber Fort and old city","+1|Pushkar and Ajmer","Drive to Jodhpur","Mehrangarh Fort","Drive to Udaipur via Ranakpur","+2|Kumbhalgarh Fort day trip","Lake Pichola and departure"]),
 "kerala": dict(good=[9,10,11,12,1,2,3], closed=[], closedNote="", note={6:"This is monsoon season, with heavy rain likely.",7:"This is monsoon season, with heavy rain likely.",8:"This is monsoon season, with heavy rain likely."}, pack=PLAIN+["Umbrella or light rain jacket"], days=[
  "+1|Arrive in Kochi and explore Fort Kochi","Kochi to Munnar","Munnar sightseeing","+2|Eravikulam National Park and tea museum","Drive to Thekkady","Alleppey houseboat","+3|Extra beach day in Varkala or Kovalam","Beach day and departure"]),
}
def trips(D, STAYS):
    from prices import PRICES
    out = {}
    for d in D:
        p = P[d[0]]
        assert [x for x in p["days"] if not x.startswith("+")] == d[11], d[0]
        days = [dict(t=x.split("|")[1], extra=int(x[1])) if x.startswith("+") else dict(t=x, extra=0) for x in p["days"]]
        out[d[1]] = dict(slug=d[0], best=d[5], reach=d[10], good=p["good"], closed=p["closed"], closedNote=p["closedNote"],
                         note=p["note"], pack=p["pack"], days=days, travel=[[t[0], t[1], t[2]] for t in PRICES[d[0]]["travel"]], stays=[[s[0], s[1], s[2]] for s in STAYS[d[0]]])
    return out
SECTION = '''<section class="blk" id="planner"><h2>Travel planner</h2><p class="sub">Build a day-by-day plan, change it to suit you, then send it to us for a quote.</p>
<form class="panel form" id="pform">
<div class="f c4"><label for="p-dest">Destination</label><select id="p-dest">{options}</select></div>
<div class="f c4"><label for="p-from">Starting from</label><input type="text" id="p-from" list="cities" placeholder="Any city"></div>
<div class="f c4"><label for="p-date">Start date</label><input type="date" id="p-date"></div>
<div class="f c4"><label for="p-flex">Date flexibility</label><select id="p-flex"><option value="">Exact date</option><option>A few days either side</option><option>A week either side</option><option>Any day that month</option><option>Dates not decided yet</option></select></div>
<div class="f c3"><label for="p-days">Days</label><input type="number" id="p-days" min="1" max="20" value="5"></div>
<div class="f c3"><label for="p-adults">Adults</label><input type="number" id="p-adults" min="1" max="60" value="2"></div>
<div class="f c3"><label for="p-kids">Children</label><input type="number" id="p-kids" min="0" max="30" value="0"></div>
<div class="f c3"><label for="p-stay">Where to stay</label><select id="p-stay"><option value="">Hotels and homestays</option><option value="Hotel">Hotels</option><option value="Homestay">Homestays</option></select></div>
<div class="f c4"><label for="p-mode">Travel by</label><select id="p-mode"><option value="">Not decided</option><option>Flight</option><option>Train</option><option>Bus</option></select></div>
<div class="c12 actions"><button type="submit" class="primary">Build my plan</button><span class="status" id="p-status" role="status"></span></div>
</form>
<div id="p-out" hidden>
<div class="panel"><h3 id="p-title" tabindex="-1"></h3><p class="meta" id="p-meta"></p><p class="note" id="p-season" hidden></p><p id="p-reach"></p>
<div id="p-list"></div>
<div class="actions"><button type="button" id="p-add">Add a day</button><button type="button" id="p-reset">Reset plan</button></div></div>
<div class="steps">
<div class="panel"><h3>Fares from Delhi</h3><ul id="p-fares"></ul><p id="p-mine" class="links"></p><p class="meta">One way per adult, from other companies' online listings on 25 December 2026. Not our prices.</p></div>
<div class="panel"><h3>Places to stay</h3><ul id="p-stays"></ul><p class="meta">Suggestions only. Check reviews and availability before you decide.</p></div>
<div class="panel"><h3>What to pack</h3><ul id="p-pack"></ul></div>
<div class="panel"><h3>Budget calculator</h3><p class="meta">Enter your own estimates in rupees. Your quote gives the real price.</p>
<div class="bud"><label for="b-room">Room, per night</label><input type="number" id="b-room" min="0" inputmode="numeric"><label for="b-food">Food, per person per day</label><input type="number" id="b-food" min="0" inputmode="numeric"><label for="b-road">Transport, whole group</label><input type="number" id="b-road" min="0" inputmode="numeric"><label for="b-misc">Other, whole group</label><input type="number" id="b-misc" min="0" inputmode="numeric"></div>
<p id="b-total" role="status"></p></div></div>
<div class="actions"><button type="button" class="primary" id="p-send">Get a quote for this plan</button><button type="button" id="p-copy">Copy plan</button><span class="status" id="p-status2" role="status"></span></div>
</div></section>
'''
