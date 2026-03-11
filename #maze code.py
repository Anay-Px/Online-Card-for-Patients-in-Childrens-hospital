import turtle as trtl  
import random as rand 
import time

drawer=trtl.Turtle()
drawer.speed(0)
drawer.pensize(4)
drawer.hideturtle()

# Setup of background
wn = trtl.Screen()
trtl.bgpic('H:\code\1.3.1\Grey minimalist business project presentation .png')
wn.setup(width=1.0, height=1.0)
drawer.penup()
drawer.goto(-320,540)
drawer.right(90)
drawer.pendown()
drawer.forward(1080)
drawer.penup()
drawer.goto(-320,300)
drawer.right(270)
drawer.pendown()
drawer.forward(1275)


#Initializing variables
painter = trtl.Turtle()
pathfinder = trtl.Turtle()
endwriter = trtl.Turtle()
endwriter.penup()
endwriter.goto(300,240)
endwriter.pendown()
endwriter.write("Reunite turtle with dinosaur on left (the mother (its adopted))", font=("Verdana",15, "normal"), align ="center")
wallno = 16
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
pathfinder.pencolor("green")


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
  # win condition
  if pathfinder.xcor() > 430 or pathfinder.xcor() < 30:
    pathfinder.hideturtle()
    endwriter.clear()
    endwriter.write("Child reunited! (restart code to try again)", font=("Verdana",15, "normal"), align ="center")

    


def run_right():
  pathfinder.setheading(0)
  pathfinder.forward(10)
  # win condition
  if pathfinder.xcor() > 430 or pathfinder.xcor() < 30:
    pathfinder.hideturtle()
    endwriter.clear()
    endwriter.write("Child reunited! (restart code to try again)", font=("Verdana",15, "normal"), align ="center")



def run_left():
  pathfinder.setheading(180)
  pathfinder.forward(10)
  # win condition
  if pathfinder.xcor() > 430 or pathfinder.xcor() < 30:
    pathfinder.hideturtle()
    endwriter.clear()
    endwriter.write("Child reunited! (restart code to try again)", font=("Verdana",15, "normal"), align ="center")

def run_down():
  pathfinder.setheading(270)
  pathfinder.forward(10)
  # win condition
  if pathfinder.xcor() > 430 or pathfinder.xcor() < 30:
    pathfinder.hideturtle()
    endwriter.clear()
    endwriter.write("Child reunited! (restart code to try again)", font=("Verdana",15, "normal"), align ="center")


# Actually making the maze
painter.penup()
painter.goto(300,0)
painter.pendown()
painter.hideturtle()
pathfinder.hideturtle()
pathfinder.penup()
pathfinder.goto(300,0)
pathfinder.showturtle()
pathfinder.pendown()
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


# input based commands
wn.onkeypress(run_up, "w")
wn.onkeypress(run_right, "d")
wn.onkeypress(run_left, "a")
wn.onkeypress(run_down, "s")
wn.listen()


wn.mainloop()