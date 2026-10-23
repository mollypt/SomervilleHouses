import requests
import numpy as np
from dotenv import load_dotenv
import os
from sklearn.cluster import KMeans
from collections import Counter
import cv2 
from pathlib import Path
import csv
from pathlib import Path


load_dotenv()
API_KEY = os.getenv("API_KEY")

# Define the API endpoint URL
url =  f"https://maps.googleapis.com/maps/api/streetview"
params = {
    "size": "600x400",
    # "location": "47 PAULINA ST, Somerville, MA",
    "return_error_code": "true",
    "key": API_KEY,
}

def getAddresses(streetFile):
    addresses = []
    with open(streetFile) as f:
        for line in f: 
            addresses.append(line.strip())
    return addresses

def request_img(address, out_dir):
    params["location"] = f"{address}, Somerville, MA"
    response = requests.get(url, params=params)

    if response.status_code == 200:
        with open(f"{out_dir}/{address.replace(' ', '-')}.jpg", "wb") as f:
            f.write(response.content)

        print("Image saved.")
    else:
        print("Failed:", response.status_code)
        print(response.text)
 

if __name__ == "__main__":
    dir = Path("addresses")
    for entry in dir.iterdir():
        if entry.is_file() and '.DS_Store' not in str(entry):
            street = str(entry).split("/")[1].split(".txt")[0]
            addresses = getAddresses(str(entry))
            image_dir = Path(f"images/{street}")
            if image_dir.is_dir():
                print('Folder for ', street, "images already exists.")
            else: 
                image_dir.mkdir(parents=True, exist_ok=True)
                for addr in addresses:
                    request_img(addr, str(image_dir))
