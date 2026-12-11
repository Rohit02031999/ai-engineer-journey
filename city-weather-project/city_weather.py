import httpx, asyncio
import os
from dotenv import load_dotenv

load_dotenv()

class CityWeather:
    async def fetchCityWeather(self, city_name, city_location, city_weather):
        try:
            weather_url = os.getenv("WEATHER_URL")
            weather_details = []
            async with httpx.AsyncClient(timeout=10) as async_req:
                result = await async_req.get(weather_url,
                                            params={
                                                "latitude": city_location[0],
                                                "longitude": city_location[1],
                                                "current": "temperature_2m,wind_speed_10m"
                                            })
                result.raise_for_status()
                data = result.json()
                if not data or not "current" in data:
                    raise Exception ("No weather details found for {} location".format(city_name))
                else:
                    weather_details.append(data["current"]["temperature_2m"])
                    weather_details.append(data["current"]["wind_speed_10m"])
                    city_weather[city_name] = weather_details
        except httpx.HTTPStatusError:
            print("Something went wrong. Please try again")
        except httpx.RequestError:
            print("Something went wrong. Please try again")
        except Exception as e:
            print(f"{e}")
        return city_weather

    async def main(self, city_location_map):
        city_weather = {}
        city_weather_task = [asyncio.create_task(self.fetchCityWeather(each_city, city_location_map[each_city], city_weather)) for each_city in city_location_map]
        await asyncio.gather(*city_weather_task, return_exceptions=True)
        return city_weather