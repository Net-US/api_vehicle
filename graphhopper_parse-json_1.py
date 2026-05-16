import requests
import urllib.parse

geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"
loc1 = "Padalarang, Bandung Barat"
loc2 = "Padalarang, KBB"
key = "86f08c5b-e518-4387-a7a3-6cefd0bf168b" # Replace with your Graphhopper API key 

url = geocode_url + urllib.parse.urlencode({"q":loc1, "limit": "1", "key":key}) 

replydata = requests.get(url)
json_data = replydata.json()
json_status = replydata.status_code
print(json_data) 
