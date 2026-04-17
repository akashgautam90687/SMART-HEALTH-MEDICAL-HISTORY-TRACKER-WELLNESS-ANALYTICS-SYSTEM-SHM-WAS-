def add_vital(temp, bp):
    return {"temp": temp, "bp": bp}

def display(vitals):
    for v in vitals:
        print(v)

vitals = []
vitals.append(add_vital(98.6, "120/80"))
vitals.append(add_vital(99.2, "130/85"))

display(vitals)def add_vital(temp, bp):
    return {"temp": temp, "bp": bp}

def display(vitals):
    for v in vitals:
        print(v)

vitals = []
vitals.append(add_vital(98.6, "120/80"))
vitals.append(add_vital(99.2, "130/85"))

display(vitals)