'''
Scrape residential addresses from somerville.gov
Write street addresses to addresses/{street_name}.txt
'''

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://gis.vgsi.com/somervillema/"

# get street links grouped by first letter
def get_letter_links():
    url = 'https://gis.vgsi.com/somervillema/Streets.aspx?'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    letterPageButtons = soup.find('div', class_="buttonMe") 
    letterPageLinks = []
    for child in letterPageButtons.find_all('a'):
        letterPageLinks.append(child.get("href"))

    return letterPageLinks

def get_street_links(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    streetPageButtons = soup.find(id="list")
    streetPageLinks = []
    for child in streetPageButtons.find_all('a'):
        streetPageLinks.append(child.get("href"))

    return streetPageLinks

def get_addresses(url): 
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    addressList = soup.find(id="list")
    addresses = []
    for child in addressList.find_all('a'):
        addresses.append(child.text.strip().split(" #")[0].replace("/", "-"))

    return set(addresses)

if __name__ == '__main__':
    letterLinks = get_letter_links()
    streetLinks = []
    for letterLink in letterLinks[:2]:
        url = BASE_URL + letterLink
        streetLinks.extend(get_street_links(url))
    
    addresses = {}
    for streetLink in streetLinks:
        street = streetLink.split("Name=")[1]
        url = BASE_URL + streetLink
        addresses[street] = get_addresses(url)

    for street in addresses.keys():
        street_str = street.replace(" ", "_").lower()
        with open(f'addresses/{street_str}.txt', 'w') as file:
            file.write('\n'.join(addresses[street]))

    