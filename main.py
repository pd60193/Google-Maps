
from google.maps import places_v1
import asyncio
import json

async def place_details():
  client = places_v1.PlacesAsyncClient(
     # Instantiates the Places client, passing the API key
     client_options={"api_key": ""}
  )

  # Build the request
  request = places_v1.SearchNearbyRequest(
      included_types=["restaurant"],
      max_result_count=20,
      location_restriction = {
        "circle": {
          "center": {
            "latitude": 37.7937,
            "longitude": -122.3965,
          },
          "radius": 500.0,
        },
      },  )
  # Set the field mask
  fieldMask = "places.displayName,places.formattedAddress"
  # Make the request
  response = await client.search_nearby(request=request, metadata=[("x-goog-fieldmask",fieldMask)])
  return response

async def main():
  response = await place_details()
  for place in response.places:
    print(place.formatted_address)

if __name__ == "__main__":
    asyncio.run(main())
