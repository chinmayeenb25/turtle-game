from turtle import Turtle
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("turtle")


        self.goto(STARTING_POSITION)
        self.setheading(90)
    def move(self):
        new_x=self.xcor()
        new_y=self.ycor()+MOVE_DISTANCE
        self.goto(new_x,new_y)
    def is_at_finish(self):
       if self.ycor()>FINISH_LINE_Y:
           return True
       else:
           return False
    def goto_start(self):
        self.goto(STARTING_POSITION)

