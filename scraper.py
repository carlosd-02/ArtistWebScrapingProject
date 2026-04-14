import requests
from bs4 import BeautifulSoup

import nationinfo

# List of countries to search for in results
nations_list = nationinfo.get_nations()
# The values are setts of demonyms, we need to map each value in each set to their corresponding country
demonym_to_country = nationinfo.demonym_to_country_mapping()


def search_artist(artist_name: str) -> list[str]:
    """
    Search for an artist and return countries found in the results.
    """
    # Using Wikipedia as the data source (minimalist approach)
    url = f"https://en.wikipedia.org/wiki/{artist_name.replace(' ', '_')}"
    
    headers = {"User-Agent": "ArtistWebScraper/1.0"}
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    page_text = soup.get_text()
    found_countries = {}
    for demonym, country in demonym_to_country.items():
        # Count demonym mentions
        demonym_count = page_text.count(demonym)
        if demonym_count > 0:
            found_countries[country] = found_countries.get(country, 0) + demonym_count
        
        # Count country name mentions
        for country in nations_list:
            country_count = page_text.count(country)
            if country_count > 0:
                found_countries[country] = found_countries.get(country, 0) + country_count
    
    print(f"DEBUG: Found countries for '{artist_name}': {found_countries}")
    return found_countries

def main():
    artist = input("Enter artist name: ").strip()
    
    if not artist:
        print("Please enter an artist name.")
        return
    
    countries = search_artist(artist)
    
    if countries:
        print(f"Countries found for '{artist}':")
        for country, count in countries.items():
            print(f" -{country}: {count} mentions")
    else:
        print(f"No countries found for '{artist}'")

if __name__ == "__main__":
    main()