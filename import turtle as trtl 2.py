import turtle as trtl  
import random as rand 

# Initialize variables
wn = trtl.Screen()
painter = trtl.Turtle()
wallno = 20
dist = 50
pathdiff = 15

painter.hideturtle()
painter.speed(0)

# Function to create an opening
def create_opening(length):
    painter.penup()
    painter.forward(length)  # Draw the opening
    painter.pendown()
    painter.forward(30)  # Move down after opening
    painter.penup()
    painter.forward(30)  # Move to the next position

# Function to create a barrier
def create_barrier(length):
    painter.pendown()
    painter.forward(length)  # Draw the barrier
    painter.left(90)
    painter.forward(30)  # Move to the next position
    painter.right(180)  
    painter.forward(30)  # Go back to start of barrier
    painter.left(90)

# Main loop for making the maze
for walls in range(wallno):
    # Randomize values for maze openings and barriers
    opening_pos = rand.randint(15, dist - pathdiff)
    barrier_pos = rand.randint(15, dist - pathdiff)

    while (opening_pos - barrier_pos) < pathdiff:
        opening_pos = rand.randint(15, dist - pathdiff)
        barrier_pos = rand.randint(15, dist - pathdiff)

    # Calculate lengths
    if opening_pos < barrier_pos:
        barrier_length = barrier_pos - opening_pos
        create_opening(opening_pos)
        create_barrier(barrier_length)
        painter.forward(dist - (barrier_pos + opening_pos))  # Move to next position
    else:
        create_barrier(barrier_pos)
        opening_length = opening_pos - barrier_pos
        create_opening(opening_length)
        painter.forward(dist - (barrier_pos + opening_length))  # Move to next position

    # Change in value of length of side, to make spiral
    dist += pathdiff

wn.mainloop()