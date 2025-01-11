import time
from turtle import  Turtle,Screen
from snake import Snake
from  food import Food
from scoreboard import  Scoreboard
from wall_touch import Wall_stop
t = Turtle()
screen = Screen()
screen.setup(height=600,width=600)
screen.title("My Snake Game")
screen.bgcolor('black')
screen.tracer(0)
snake = Snake()
food = Food()

scoreboard = Scoreboard()
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(fun=snake.down, key="Down")
screen.onkey(fun=snake.right, key="Right")
screen.onkey(fun=snake.left, key="Left")
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.xcor() >280 or snake.head.xcor() <-280 or snake.head.ycor() >280 or snake.head.ycor() <-280 :
        wall = Wall_stop()
        game_is_on = False
    if snake.head.distance(food)<15:
        food.refresh()
        scoreboard.new_score()
        snake.extends_snake()
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) <10:
            game_is_on = False
            wall = Wall_stop()


screen.exitonclick()