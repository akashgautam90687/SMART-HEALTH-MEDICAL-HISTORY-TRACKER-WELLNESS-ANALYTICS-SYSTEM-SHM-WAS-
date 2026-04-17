class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)

p1 = Patient("Ravi", 20)
p1.display()