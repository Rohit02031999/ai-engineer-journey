import asyncio, httpx
from city_location import CityLocation
from city_weather import CityWeather

try:
    city_count = int(input("Number of Cities to fetch weather report: "))
    city_list = []
    index = 0

    if(city_count < 1):
        raise ValueError

    while (index < city_count):
        city_name = str(input("City name: "))
        if(city_name.isnumeric()):
            raise Exception ("Invalid city name. Please enter a correct city name.")
        city_list.append(city_name)
        index+=1

    city_location_inst = CityLocation()
    city_location_map = asyncio.run(city_location_inst.main(city_list))
    if not city_location_map:
        raise Exception ("Location not found for the entered cities.")

    city_weather_inst = CityWeather()
    city_weather_map = asyncio.run(city_weather_inst.main(city_location_map))
    print("\n{} out of {} succeeded.".format(len(city_weather_map), len(city_location_map)))

    if len(city_weather_map) > 0:
        print(f"{'City':<10} | {'Temp(C)':<12} | {'Wind(km/h)':<12}")
        for each_city in city_weather_map:
            print(f"{each_city:<10} | {city_weather_map[each_city][0]:<12} | {city_weather_map[each_city][1]:<12}")

except ValueError:
    print("Invalid value. Please enter a correct value.")
except Exception as e:
    print(f"{e}")