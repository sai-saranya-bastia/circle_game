import pgzrun
import random

# 1. Set the window size
WIDTH = 600
HEIGHT = 400

# 2. Setup the starting position and score
circle_x = 300
circle_y = 200
score = 0
message = "Click the circle!"

def draw():
    # Clear the screen with a nice dark blue color
    screen.fill((20, 40, 80))
    
    # Draw the circle (Color is Pink/Magenta)
    screen.draw.filled_circle((circle_x, circle_y), 30, "hotpink")
    
    # Show the score and message
    screen.draw.text(f"Score: {score}", (20, 20), fontsize=40, color="white")
    screen.draw.text(message, (20, 370), fontsize=30, color="lightblue")

def on_mouse_down(pos):
    global circle_x, circle_y, score, message
    
    # Check if the mouse clicked near the circle
    if (abs(pos[0] - circle_x) < 30) and (abs(pos[1] - circle_y) < 30):
        score = score + 1
        message = "Nice Shot!"
        
        # Move the circle to a new random spot
        circle_x = random.randint(50, WIDTH - 50)
        circle_y = random.randint(50, HEIGHT - 50)
    else:
        message = "Missed! Try again!"

pgzrun.go()
