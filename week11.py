import pandas as pd

data = {
    "Name": ["Ravi", "Sita"],
    "Temp": [98.6, 99.2]
}

df = pd.DataFrame(data)

print(df)
print("Average Temp:", df["Temp"].mean())