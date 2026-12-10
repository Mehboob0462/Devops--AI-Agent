import psutil
# import time

#   print(psutil.cpu_percent(interval=1))
#   print(dir(psutil))

threshold = float(input("Enter the cpu threshold: "))
for i in range(5):
    if psutil.cpu_percent(interval=1) < threshold:
        print("CPU is healthy")

   
