class Record:
    def __init__(self, id):
        self.id = id

class Patient(Record):
    def __init__(self, id, name):
        super().__init__(id)
        self.name = name

    def show(self):
        print(self.id, self.name)

p = Patient(1, "Ravi")
p.show()