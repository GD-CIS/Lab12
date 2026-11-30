import turtle

class Sun:

    def __init__(self, name, radius, mass, temp, p1, p2):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.p1 = p1
        self.p2 = p2
        self.t = turtle.Turtle()
        self.t.color("yellow")
        self.t.shape("circle")
        self.t.penup()
        self.t.goto(self.p1, self.p2)
        self.t.pendown()
    def get_mass(self):
        return self.mass

    def get_p1(self):
        return self.p1

    def get_p2(self):
        return self.p2

    def __str__(self):
        return f"Name:{self.name}, Mass:{self.mass}"


