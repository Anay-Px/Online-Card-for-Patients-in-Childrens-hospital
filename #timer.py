#timer.py

import turtle
import time

# Set up the screen
screen = turtle.Screen()
screen.title("Maze Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)

# Score and Timer variables
score = 0
start_time = time.time()
game_duration = 15  # Game lasts `for 15 seconds

# Scoreboard and timer display
scoreboard = turtle.Turtle()
scoreboard.color("white")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(-350, 450)

timer_display = turtle.Turtle()
timer_display.color("white")
timer_display.penup()
timer_display.hideturtle()
timer_display.goto(0, 450)

def update_scoreboard():
    scoreboard.clear()
    scoreboard.write(f"", align="left", font=("Courier", 24, "normal"))
    remaining_time = max(0, game_duration - (time.time() - start_time))
    timer_display.clear()
    timer_display.write(f"Time: {int(remaining_time)}", align="center", font=("Courier", 24, "normal"))

# Main game loop
start_game = True

while start_game:
    # Update the scoreboard
    update_scoreboard()

    # Update score for demo purposes (replace with your game logic)
    if time.time() - start_time < game_duration:
        score = 0  # Increase score every frame (for testing)
    else:
        start_game = False  # End game after time runs out

    screen.update()
    time.sleep(0.1)  # Control frame rate

# Game over message
scoreboard.goto(0, 0)
scoreboard.color("red")
scoreboard.write("Game Over! Did not make it out :( ", align="center", font=("Courier", 36, "normal"))
scoreboard.goto(0, -40)
scoreboard.write(f"Final Score: {score}", align="center", font=("Courier", 24, "normal"))

screen.mainloop()