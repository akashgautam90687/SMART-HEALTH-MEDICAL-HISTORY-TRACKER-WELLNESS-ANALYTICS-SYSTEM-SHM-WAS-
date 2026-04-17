vitals = []

for i in range(3):
    temp = float(input("Enter Temperature: "))
    bp = input("Enter BP: ")
    vitals.append({"temp": temp, "bp": bp})

print("\nVitals Records:")
for v in vitals:
    print(v)