#maze code

import turtle as trtl  
import random as rand 

#Initializing variables
wn = trtl.Screen()
painter = trtl.Turtle()
wallno = 20
dist = 50
pathdiff = 15
opening_pos = 10
barrier_pos = 20
painter.hideturtle()
painter.speed(0)

# definitions for creating barriers and openings (OPTIMIZATION BABY)
def create_opening(opening_pos):
  painter.forward(opening_pos)
  painter.penup()
  painter.forward(30)
  painter.pendown()

def create_barrier(barrier_pos):
  painter.forward(barrier_pos)
  painter.left(90)
  painter.forward(30)
  painter.right(180)
  painter.forward(30)
  painter.left(90)
  
  
  
#Making the maze
for walls in range (0,wallno):
  #Randomizing values for maze openings and barriers
  opening_pos = rand.randint(15,dist - pathdiff)
  barrier_pos = rand.randint(15,dist - pathdiff)
  
  while (opening_pos - barrier_pos) < pathdiff:
    opening_pos = rand.randint(15,dist - pathdiff)
    barrier_pos = rand.randint(15,dist - pathdiff)

  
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

wn.mainloop()