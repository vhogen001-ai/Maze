import turtle
import random
import winsound
import os
import math

turtle.setup(400,500)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("lightgreen")             # Set the background color
tess = turtle.Turtle()               # Create our favorite turtle
maze_maker = turtle.Turtle()         # Create a turtle to draw the maze
tess.penup()                         # This turtle is for moving around
tess.goto(-10, -25)                    # Set starting position (well inside the maze)
tess.setheading(0)                   # Face east
wall_length = 20
width = 10
maze_maker.pensize(3)
maze_maker.penup()
maze_maker.goto(-20,-10)
maze_maker.pendown()
maze_maker.speed(0)

# Create timer turtle
timer_turtle = turtle.Turtle()
timer_turtle.penup()
timer_turtle.goto(100, 200)
timer_turtle.pendown()
timer_turtle.hideturtle()
timer_turtle.speed(0)

# Timer variables
time_remaining = 30
walls = []  # List to store wall positions for collision detection



#build the maze
for i in range(20):
    random_num = random.randint(5, wall_length - 5)
    x = wall_length - random_num
    
    # Record first wall segment
    start_pos = (maze_maker.xcor(), maze_maker.ycor())
    maze_maker.forward(random_num)
    end_pos = (maze_maker.xcor(), maze_maker.ycor())
    walls.append((start_pos, end_pos, maze_maker.heading()))
    
    maze_maker.left(90)
    maze_maker.forward(width*2)
    maze_maker.left(180)
    maze_maker.forward(width*2)
    maze_maker.left(90)
    maze_maker.penup()
    maze_maker.forward(width*2)
    maze_maker.pendown()
    
    # Record second wall segment
    start_pos = (maze_maker.xcor(), maze_maker.ycor())
    maze_maker.forward(x)
    end_pos = (maze_maker.xcor(), maze_maker.ycor())
    walls.append((start_pos, end_pos, maze_maker.heading()))

    maze_maker.right(90)
    wall_length += width
   

# The next four functions are our "event handlers".
def is_collision(x, y, radius=8):
    """Check if position (x, y) collides with any wall"""
    for start, end, heading in walls:
        x1, y1 = start
        x2, y2 = end
        
        # Calculate distance from point to line segment
        dx = x2 - x1
        dy = y2 - y1
        length_sq = dx*dx + dy*dy
        
        if length_sq == 0:
            continue
        
        t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / length_sq))
        closest_x = x1 + t * dx
        closest_y = y1 + t * dy
        
        dist_sq = (x - closest_x)**2 + (y - closest_y)**2
        wall_thickness = 3
        
        if dist_sq < (radius + wall_thickness)**2:
            return True
    
    return False

def update_timer():
    """Update the timer display"""
    global time_remaining
    
    timer_turtle.clear()
    timer_turtle.write(f"Time: {time_remaining}s", align="center", 
                       font=("Arial", 24, "normal"))
    
    if time_remaining > 0:
        time_remaining -= 1
        wn.ontimer(update_timer, 1000)
    else:
        timer_turtle.clear()
        timer_turtle.write("Time's Up!", align="center", 
                          font=("Arial", 24, "normal"))
        
        # Play the FNAF jumpscare sound
        sound_path = os.path.join(os.path.dirname(__file__), "fnaf-jumpscare-sound.wav")
        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        
        # Display the custom image
        end_turtle = turtle.Turtle()
        end_turtle.penup()
        end_turtle.goto(0, 0)
        end_turtle.speed(0)
        
        # Register and display the custom image
        image_path = "gameover.gif"
        wn.addshape(image_path)
        end_turtle.shape(image_path)
        end_turtle.stamp()

def h1():
   # Calculate next position
   next_x = tess.xcor() + 5 * math.cos(math.radians(tess.heading()))
   next_y = tess.ycor() + 5 * math.sin(math.radians(tess.heading()))
   
   # Check for collision
   if is_collision(next_x, next_y, radius=3):
       # Reset to starting position and heading
       tess.goto(-10, -25)
       tess.setheading(0)
   else:
       tess.forward(5)

def h2():
   tess.left(90)

def h3():
   tess.right(90)

def h4():
    wn.bye()                        # Close down the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")

# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.listen()
update_timer()  # Start the timer
wn.mainloop()