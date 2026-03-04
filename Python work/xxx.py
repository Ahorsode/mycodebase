import turtle

# Set up the turtle and screen
def setup_turtle():
    """Initialize turtle settings and screen for drawing the flag."""
    screen = turtle.Screen()
    screen.title("French National Flag")
    screen.setup(width=600, height=400)  # Reasonable window size
    t = turtle.Turtle()
    t.speed(0)  # Fastest animation speed
    t.hideturtle()  # Hide the turtle cursor
    return t

# Draw a filled rectangle
def draw_rectangle(t, width, height, color):
    """Draw a filled rectangle with given width, height, and color."""
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()

# Draw the French flag
def draw_french_flag(t):
    """Draw the French flag with three vertical stripes (blue, white, red)."""
    flag_width = 450  # Total flag width
    flag_height = 300  # Flag height
    stripe_width = flag_width // 3  # Width of each stripe

    # Center the flag on the screen
    t.penup()
    t.goto(-flag_width // 2, flag_height // 2)  # Start at top-left corner
    t.pendown()

    # Draw blue stripe
    draw_rectangle(t, stripe_width, flag_height, "blue")
    
    # Move to white stripe position
    t.penup()
    t.forward(stripe_width)
    t.pendown()
    
    # Draw white stripe
    draw_rectangle(t, stripe_width, flag_height, "white")
    
    # Move to red stripe position
    t.penup()
    t.forward(stripe_width)
    t.pendown()
    
    # Draw red stripe
    draw_rectangle(t, stripe_width, flag_height, "red")

# Main function to execute the drawing
def main():
    """Main function to set up and draw the French flag."""
    t = setup_turtle()
    draw_french_flag(t)
    turtle.done()  # Keep the window open

# Run the program
if __name__ == "__main__":
    main()