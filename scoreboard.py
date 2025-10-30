from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as file:
            self.highscore = int(file.read())
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score} High Score : {self.highscore}", False, "center", ("Courier", 24, "normal"))

    def inc_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("data.txt","w") as data:
                data.write(f"{self.highscore}")
        self.score = 0
        self.update_scoreboard()

#    def game_over(self):
#        self.goto(0,0)
#        self.write("Game Over..",False,"center",("Courier",24,"normal"))

