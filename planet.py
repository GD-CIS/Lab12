import turtle
class Planet:

    def __init__(self, name, radius, distance, mass, p1, p2, v1, v2, color):
        self.name = name
        self.radius = radius
        self.distance = distance
        self.mass = mass
        self.p1 = p1
        self.p2 = p2
        self.v1 = v1
        self.v2 = v2
        self.t = turtle.Turtle()
        self.t.shape("circle")
        self.t.color(color)
        self.t.penup()
        self.t.goto(self.p1, self.p2)
        self.t.pendown()

    def get_mass(self):
        return self.mass
    def get_distance(self):
        return self.distance
    def get_p1(self):
        return self.p1
    def get_p2(self):
        return self.p2
    def get_v1(self):
        return self.v1
    def get_v2(self):
        return self.v2
    def set_v1(self, new_v1):
        self.v1 = new_v1
    def set_v2(self, new_v2):
        self.v2 = new_v2
    def move_to(self, new_p1, new_p2):
        self.p1 = new_p1
        self.p2 = new_p2
        self.t.goto(self.p1, self.p2)
    def __str__(self):
        return f"Name:{self.name}, Mass:{self.mass}, Position:{self.p1}, {self.p2}"
    def __eq__(self, other):
        return self.name == other.name



