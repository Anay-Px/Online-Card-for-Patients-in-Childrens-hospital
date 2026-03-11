#mazerunning code

import turtle as trtl  
import random as rand 
import time


import turtle as trtl 

# Setup
dino_img = "tuffahhdinobackground."  # Store the file name of your shape
wn = trtl.Screen()
wn.addshape(dino_img)
wn.setup(width=1.0, height=1.0)
# Create the turtle and set its shape
dino = trtl.Turtle()
dino.shape(dino_img)
dino.shapesize()  # Set the shape of the turtle to the image

dino.penup()  # Don't draw a line when moving
dino.goto(0, 0)  # Move to the center of the screen


# Main loop
wn.mainloop()


#Initializing variables
painter = trtl.Turtle()
pathfinder = trtl.Turtle()
wallno = 20
dist = 67
pathdiff = 20
opening_pos = 10
barrier_pos = 20
painter.hideturtle()
painter.speed(0)
painter.pensize(3)

#Initializing player
pathfinder = trtl.Turtle()
pathfinder.shape("turtle")
pathfinder.pencolor("blue")

# Score and Timer variables
score = 0
start_time = time.time()
game_duration = 25  # Game lasts `for 15 seconds

# Scoreboard and timer display
scoreboard = trtl.Turtle()
scoreboard.color("black")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(-350, 450)

timer_display = trtl.Turtle()
timer_display.color("black")
timer_display.penup()
timer_display.hideturtle()
timer_display.goto(0, 450)


#function for timer and scoreboard
def update_scoreboard():
    scoreboard.clear()
    scoreboard.write(f"", align="left", font=("Courier", 24, "normal"))
    remaining_time = max(0, game_duration - (time.time() - start_time))
    timer_display.clear()
    timer_display.write(f"Time: {int(remaining_time)}", align="center", font=("Courier", 24, "normal"))



# definitions for creating barriers and openings (OPTIMIZATION BABY)
def create_opening(opening_pos):
  painter.forward(opening_pos)
  painter.penup()
  painter.forward(40)
  painter.pendown()

def create_barrier(barrier_pos):
  painter.forward(barrier_pos)
  painter.left(90)
  painter.forward(40)
  painter.right(180)
  painter.forward(40)
  painter.left(90)
  

# definitions for movement of runner 
def run_up():
  pathfinder.setheading(90)
  pathfinder.forward(10)

def run_right():
  pathfinder.setheading(0)
  pathfinder.forward(10)

def run_left():
  pathfinder.setheading(180)
  pathfinder.forward(10)

def run_down():
  pathfinder.setheading(270)
  pathfinder.forward(10)


# Actually making the maze

for walls in range (0,wallno):
  #Randomizing values for maze openings and barriers
  opening_pos = rand.randint(20,dist - pathdiff)
  barrier_pos = rand.randint(20,dist - pathdiff)
  
  while (opening_pos - barrier_pos) < pathdiff:
    opening_pos = rand.randint(20,dist - pathdiff)
    barrier_pos = rand.randint(20,dist - pathdiff)

  
  #conditional loop used to fix bug where walls become too long 
  if opening_pos < barrier_pos:
  #Creation of openings
    painter.right(90)
    create_opening(opening_pos)
  
    #creation of barrier
    barrier_pos == barrier_pos - opening_pos 
    create_barrier(barrier_pos)
    painter.forward(dist - (barrier_pos + opening_pos))

  else:
    #creation of barrier first this time
    painter.right(90)
    create_barrier(barrier_pos)

    #opening created second this time
    opening_pos == opening_pos - barrier_pos
    create_opening(opening_pos)
    painter.forward(dist - (barrier_pos + opening_pos))

  #Change in value of lenght of side, to make spiral
    dist += pathdiff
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

    wn.update()
    time.sleep(1)  # Control frame rate
    wn.onkeypress(run_up, "w")
    wn.onkeypress(run_right, "d")
    wn.onkeypress(run_left, "a")
    wn.onkeypress(run_down, "s")
    wn.listen()


# Game over message


wn.mainloop()