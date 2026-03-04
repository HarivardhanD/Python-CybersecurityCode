# PASSWORD CHECK USING API CALL BY HAVEIBEENPAWNED

import hashlib, requests

password = input ("Enter pass :")

sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
print(sha1)
prefix = sha1[:5]
suffix = sha1[5:]

url = f"https://api.pwnedpasswords.com/range/{prefix}"
res = requests.get(url)

found = False
for line in res.text.splitlines():
    hash_suffix, count = line.split(":")
    if hash_suffix == suffix:
        print("password leaked", count, "times!")
        found = True
        break
if not found:
        print("good pass")