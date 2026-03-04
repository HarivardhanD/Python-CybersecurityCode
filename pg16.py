# program to check cpu usage

import psutil

for proc in psutil.process_iter(['pid','name','cpu_percent']):
    if proc.info['cpu_percent'] > 5:
        print("high cpu usage:", proc.info)
    else:
        print("Low usage:", proc.info)