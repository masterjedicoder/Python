class Robot:
    def __init__(self, name, color, weight, height):
        self.name = str(name)
        self.color = str(color)
        self.weight = float(weight) if '.' in str(weight) else int(weight)
        self.height = float(height)

    def introduce_self(self):
        print("My name is " + self.name)

# r1 = Robot()
# r1.name = "Tom"
# r1.color = "red"
# r1.weight = 30
#
# r2 = Robot()
# r2.name = "Jerry"
# r2.color = "blue"
# r2.weight = 40

r1 = Robot("Tom", "red", 30.76, 5)
r2 = Robot("Jerry", "blue", 40, 7)

r1.introduce_self()
r2.introduce_self()