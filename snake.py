from turtle import Turtle

#from main import segment

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)] # positions of each new turtle(square)
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.segments = []    # appending all the new turtle objects inside a list
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segments(position)

    def add_segments(self,position):
        new_turtle = Turtle(shape="square")
        new_turtle.color("white")
        new_turtle.penup()
        new_turtle.goto(position)  # giving the x position through the list
        self.segments.append(new_turtle)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]

    def extend(self):
        self.add_segments(self.segments[-1].position())


    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):  #starting the range from the reverse till the first with step = -1
            new_x = self.segments[seg_num-1].xcor()     #taking the previous object's x co-ordinates
            new_y = self.segments[seg_num-1].ycor()     #taking the previous object's y co-ordinates
            self.segments[seg_num].goto(new_x,new_y)    #giving these co-ordinates to the current sge_num in the for loop
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(RIGHT)



