# Names taken from web search results over travel listing sites, 25 Dec 2026.
# (name, area, "Hotel" | "Homestay", listing site the name came from)
T, TC, B, TH = "Tripadvisor", "Trip.com", "Booking.com", "Thrillophilia"
STAYS = {
 "kedarnath": [("Hotel Raibaar Resort","Guptkashi","Hotel",T),("Kedarnath Eco Retreat","Guptkashi","Hotel",T),("Amardeep Homestay","Guptkashi","Homestay",T),("Rana Homestay","Guptkashi area","Homestay",T)],
 "char-dham-yatra": [("Camp Nirvana Yamunotri","Barkot","Hotel",T),("The Gangotri Homestay","Barkot","Homestay",T),("Amritara The Avadh","Badrinath","Hotel",T),("Sarovar Portico","Badrinath","Hotel",T),("Him-Kim Homestays","Badrinath","Homestay",T)],
 "kashi-ayodhya": [("BrijRama Palace","Varanasi, on the ghats","Hotel",TC),("Trilok Residency","Dashashwamedh, Varanasi","Hotel",TC),("Ramprastha Hotel","Ayodhya","Hotel",T),("Evoke Rambagh","Ayodhya","Hotel",T),("Shri Ram International Home Stay","Ayodhya","Homestay",T)],
 "ujjain-omkareshwar": [("Hotel Satyam","Near Mahakaleshwar, Ujjain","Hotel",T),("Hotel Nandi","Near Mahakaleshwar, Ujjain","Hotel",T),("Shiv Shakti Homestay","Ujjain","Homestay",T),("Hotel Gurukripa Inn","Omkareshwar","Hotel",TC),("MPT Temple View","Omkareshwar","Hotel",TC)],
 "kashmir": [("WelcomHeritage Gurkha Houseboats","Srinagar","Hotel",T),("Dilshad Houseboats","Srinagar","Homestay",T),("Heevan Resort","Kashmir","Hotel",T),("The Garden of Eden Guest House","Pahalgam","Homestay",T)],
 "himachal-manali": [("The Oberoi Cecil","Shimla","Hotel",T),("Welcomhotel by ITC","Shimla","Hotel",T),("Northmoon Homestay","Shimla","Homestay",T),("Hotel Mountain Top","Manali","Hotel",TC),("Drifters Inn","Old Manali","Homestay",B)],
 "rajasthan": [("Samode Haveli","Jaipur","Hotel",T),("Diggi Palace","Jaipur","Hotel",T),("Ratan Vilas","Jodhpur","Hotel",T),("Ajit Bhawan","Jodhpur","Hotel",T),("Jaiwana Haveli","Udaipur","Hotel",T)],
 "kerala": [("Rose Gardens Homestay","Munnar","Homestay",T),("Royal Mist Villa","Munnar","Homestay",T),("Spice Tree Munnar","Munnar","Hotel",T),("Venice Castle Homestay","Alleppey","Homestay",TH),("Kerala Boathouse","Alleppey houseboat","Hotel",B)],
}
# towns used for the area-wide search links
TOWNS = {"kedarnath":["Guptkashi"],"char-dham-yatra":["Barkot","Uttarkashi","Guptkashi","Badrinath"],"kashi-ayodhya":["Varanasi","Ayodhya"],
 "ujjain-omkareshwar":["Ujjain","Omkareshwar"],"kashmir":["Srinagar","Gulmarg","Pahalgam"],"himachal-manali":["Shimla","Manali"],
 "rajasthan":["Jaipur","Jodhpur","Udaipur"],"kerala":["Munnar","Thekkady","Alleppey","Varkala"]}
