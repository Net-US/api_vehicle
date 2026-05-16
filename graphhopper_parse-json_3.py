import requests
import urllib.parse

route_url = "https://graphhopper.com/api/1/route?"

key = "86f08c5b-e518-4387-a7a3-6cefd0bf168b"


def geocoding(location, key):

    geocode_url = "https://graphhopper.com/api/1/geocode?"

    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key
    })

    replydata = requests.get(url)

    json_data = replydata.json()

    json_status = replydata.status_code

    print("Geocoding API URL for " + location + ":\n" + url)

    if json_status == 200:

        lat = json_data["hits"][0]["point"]["lat"]

        lng = json_data["hits"][0]["point"]["lng"]

    else:

        lat = "null"
        lng = "null"

    return json_status, lat, lng


while True:

    loc1 = input("Starting Location: ")

    if loc1 == "quit" or loc1 == "q":
        break

    orig = geocoding(loc1, key)
    print(orig)

    loc2 = input("Destination: ")

    if loc2 == "quit" or loc2 == "q":
        break

    dest = geocoding(loc2, key)
    print(dest)