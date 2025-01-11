from turtle import  Turtle
class Wall_stop(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(90,-10)
        self.write(arg=" Game Over ", move=False, align="right",font=("Courier",25,"italic"))



