
from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(90, 270)
        score = f"score == {self.score}"
        self.color("white")
        self.write(arg=f"Score : {self.score} ", move=False, align="right",font=("Courier",25,"italic"))
    def new_score(self):
        self.score+=1
        self.clear()
        self.write(arg=f"Score : {self.score} ", move=False, align="right",font=("Courier",25,"italic"))








