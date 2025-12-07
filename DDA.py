import turtle

def draw_DDA(x1, y1, x2, y2):
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    
    x_inc = dx / steps
    y_inc = dy / steps
    
    x, y = x1, y1

    for _ in range(steps + 1):
        t.goto(round(x), round(y))   # move to pixel
        t.dot(4, "black")            # draw pixel
        x += x_inc
        y += y_inc

    turtle.done()

draw_DDA(-100, -50, 150, 100)
