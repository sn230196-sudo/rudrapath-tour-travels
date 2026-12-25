# Prices seen in web search results on 25 December 2026. These are other companies'
# listed prices, NOT Rudrapath's. Some source pages were undated or old. Update or remove as needed.
# travel: per adult, one way, from Delhi.  (mode, route, price, source name, url)
CHECKED = "25 December 2026"
_RR = ("Rome2rio", "https://www.rome2rio.com/s/New-Delhi/Haridwar")
_UK = [
 ("Train","Delhi to Haridwar","₹210 to ₹1,600",*_RR),
 ("Bus","Delhi to Haridwar","₹260 to ₹1,500",*_RR),
 ("Flight","Delhi to Dehradun, then road","₹3,800 to ₹7,000",*_RR),
]
_GK = ("Guptkashi budget hotels","₹1,600 to ₹2,550","Goibibo","https://www.goibibo.com/hotels/budget-hotels-in-guptakashi-cg/")
_VNS = ("MakeMyTrip","https://www.makemytrip.com/routeplanner/new-delhi-varanasi")
PRICES = {
 "kedarnath": dict(travel=_UK, hotel=_GK, packages=[
   ("Kedarnath package","₹5,250","Shiv Ganga Travels","https://www.shivgangatravels.com/char-dham-yatra"),
   ("Kedarnath from Haridwar, 3 nights","₹11,500","CareMyTrip","https://www.caremytrip.com/tour/chardham-haridwar")]),
 "char-dham-yatra": dict(travel=_UK, hotel=_GK, packages=[
   ("Char Dham from Haridwar, 9 nights","₹13,900","Shiv Ganga Travels","https://www.shivgangatravels.com/char-dham-yatra"),
   ("Char Dham from Haridwar","₹26,900 plus GST","CareMyTrip","https://www.caremytrip.com/tour/chardham-haridwar")]),
 "kashi-ayodhya": dict(hotel=None, travel=[
   ("Train","Delhi to Varanasi","from ₹400",*_VNS),
   ("Bus","Delhi to Varanasi","from ₹1,062",*_VNS),
   ("Flight","Delhi to Varanasi","from ₹4,920",*_VNS)], packages=[
   ("Ayodhya by bus from Varanasi, 1 night","₹6,611","MakeMyTrip","https://www.makemytrip.com/holidays-india/ayodhya-packages-from-varanasi.html"),
   ("Varanasi, Prayagraj and Ayodhya, 5 nights","₹20,859","MakeMyTrip","https://www.makemytrip.com/holidays-india/ayodhya-packages-from-varanasi.html")]),
 "ujjain-omkareshwar": dict(hotel=None, travel=[
   ("Train","Delhi to Ujjain","₹455 to ₹2,705","ixigo","https://www.ixigo.com/by-train-rail/new-delhi-to-ujjain-by-train"),
   ("Bus","Delhi to Ujjain","₹600 to ₹2,400","Rome2rio","https://www.rome2rio.com/s/New-Delhi/Ujjain"),
   ("Flight","Delhi to Indore, then road","from ₹5,825","IndiGo","https://www.goindigo.in/domestic-flights/delhi-to-indore-flights.html")], packages=[
   ("Mahakaleshwar and Omkareshwar from Varanasi, 1 night","₹7,278","MakeMyTrip","https://www.makemytrip.com/holidays-india/mahakaleshwar-packages-from-varanasi.html"),
   ("Indore and Ujjain from Varanasi, 3 nights","₹14,089","MakeMyTrip","https://www.makemytrip.com/holidays-india/ujjain-packages-from-varanasi.html")]),
 "kashmir": dict(hotel=("Srinagar 3-star hotels","from ₹645","Kayak","https://www.kayak.co.in/Srinagar-Hotels.8066.hotel.ksp"), travel=[
   ("Train","Jammu to Srinagar only (Vande Bharat); add your fare to Jammu","₹855 to ₹1,020","Himalayan Gateways","https://himalayangateways.in/how-to-reach-kashmir/"),
   ("Bus","Jammu to Srinagar only; add your fare to Jammu","₹499 to ₹5,832","redBus","https://www.redbus.in/bus-tickets/jammu-to-srinagar"),
   ("Flight","Delhi to Srinagar","₹5,765 to ₹7,086","EaseMyTrip and IndiGo","https://www.easemytrip.com/flights/delhi-del-to-srinagar-sxr/")], packages=[
   ("Kashmir, typical package","₹23,564 to ₹25,056","MakeMyTrip","https://www.makemytrip.com/holidays-india/kashmir-travel-packages.html")]),
 "himachal-manali": dict(hotel=("Manali 3-star hotels, average","about ₹3,086","Skyscanner","https://www.skyscanner.co.in/hotels/india/manali-hotels/three-star/ci-32576422/sr-3"), travel=[
   ("Bus","Delhi to Manali, Volvo AC","₹1,000 to ₹2,000","Refuje","https://refuje.com/blog/delhi-to-manali-bus-guide-2026")], packages=[
   ("Manali, 4 to 6 nights","₹14,000 to ₹20,000","MakeMyTrip","https://www.makemytrip.com/holidays-india/manali-travel-packages.html"),
   ("Shimla, 4 to 6 nights","₹14,000 to ₹21,000","MakeMyTrip","https://www.makemytrip.com/holidays-india/6nights-shimla-tour-packages.html")]),
 "rajasthan": dict(hotel=None, travel=[
   ("Train","Delhi to Jaipur","₹690 to ₹1,825","Goibibo","https://www.goibibo.com/trains/delhi-to-jaipur-trains/"),
   ("Bus","Delhi to Jaipur","₹300 to ₹900","Goibibo","https://www.goibibo.com/bus/delhi-to-jaipur-bus-tickets/"),
   ("Flight","Delhi to Jaipur","₹2,300 to ₹3,000","MakeMyTrip","https://www.makemytrip.com/flights/new_delhi-jaipur-fare-calendar.html")], packages=[
   ("Rajasthan, 3 nights","₹11,953","MakeMyTrip","https://www.makemytrip.com/holidays-india/rajasthan-travel-packages.html"),
   ("Rajasthan, 5 nights","₹26,423","MakeMyTrip","https://www.makemytrip.com/holidays-india/rajasthan-travel-packages.html")]),
 "kerala": dict(hotel=("Munnar 3-star hotels","₹1,174 to ₹5,393","Trip.com","https://in.trip.com/hotels/star3/city/in/munnar.html"), travel=[
   ("Train","Delhi to Ernakulam (Kochi)","₹910 to ₹2,420","Goibibo","https://www.goibibo.com/trains/delhi-to-kochi-trains/"),
   ("Flight","Delhi to Kochi","₹6,500 to ₹10,000","MakeMyTrip","https://www.makemytrip.com/flights/new_delhi-kochi-fare-calendar.html")], packages=[
   ("Kerala, listed packages","₹14,000 to ₹30,000","MakeMyTrip","https://www.makemytrip.com/holidays-india/kerala-travel-packages.html")]),
}
