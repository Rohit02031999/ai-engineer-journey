import asyncio, httpx
from city_location import CityLocation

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
    asyncio.run(city_location_inst.main(city_list))
except ValueError:
    print("Invalid value. Please enter a correct value.")
except Exception as e:
    print(f"{e}")