# temp email detection using publci disposable email list

import requests

domain = input("ENTER EMAIL:").split("@")[-1]

url = "https://raw/githubuseraccount.com/7c/fakefilter.main/txt/data.txt"

data = requests.get(url).text.splitlines()

if domain in data:
        print("Disposable email detected")
else :
        print("Likely real ")