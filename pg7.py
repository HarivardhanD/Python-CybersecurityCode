import os
path = input("Enter file path:")
count = 0
for file in os.listdir(path):
    if file.endswith(".txt"):
            count+=1
print(".exe files found",count)