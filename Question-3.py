class Fish:
    def type(self):
        print("fish")


class Shark(Fish):
    def type(self):
        print("shark")


obj_goldfish = Fish()
obj_hammerhead = Shark()

for obj in (obj_goldfish, obj_hammerhead):
    obj.type()
