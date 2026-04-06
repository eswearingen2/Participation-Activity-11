def get_city_country(city, country, population=None):
    output = f"{city.title()}, {country.title()}"
    if population:
        output += f" - population {population}"
    return output