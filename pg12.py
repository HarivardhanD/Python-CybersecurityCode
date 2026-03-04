# check for security headers for clikcjacking

import requests

url = input (" Enter URL :")

r = requests.get(url)
print(r.status_code)
headers = ["X-Frame-options", "content-security-policy", "strict - transport -security"]

for h in headers :
        if h in r.headers:
                print(h, " --> PRESENT")
        else:
                print(h, "==> MISSING")