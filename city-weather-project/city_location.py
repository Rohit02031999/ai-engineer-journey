import asyncio, httpx
import os
from dotenv import load_dotenv

load_dotenv()

class CityLocation:
    async def getCityLocation(self, city_name, city_details):
        try:
            geolocation_url = os.getenv("GEO_LOCATION_URL")
            location = []
            async with httpx.AsyncClient(timeout=10) as async_req:
                result = await async_req.get(geolocation_url, 
                                            params= {"name": city_name, "count": 1})
                result.raise_for_status()
                data = result.json()
                if "results" in data:
                    location.append(data["results"][0]["latitude"])
                    location.append(data["results"][0]["longitude"])
                    city_details[city_name] = location
                else:
                    raise Exception ("No location found for {} location".format(city_name))
        except httpx.HTTPStatusError:
            print("Something went wrong. Please try again")
        except httpx.RequestError:
            print("Something went wrong. Please try again")
        except Exception as e:
            print(f"{e}")
        return city_details

    async def main(self, city_list):
        city_details = {}
        get_city_location_task = [asyncio.create_task(self.getCityLocation(each_city, city_details)) for each_city in city_list]
        await asyncio.gather(*get_city_location_task, return_exceptions=True)
        return city_details
