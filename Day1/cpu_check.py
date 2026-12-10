cpu = int(input("enter the cpu"))

if cpu > 50:
    print("cpu over load")

elif cpu > 20 and cpu < 50:
    print("sent alert to admin")

else:
    print("cpu is normal")
