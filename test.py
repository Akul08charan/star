import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(2)
t.color("gold","yellow")

def draw_north_star():
    t.begin_fill()
    for i in range(8):
        
        length = 120 if i % 2 == 0 else 60
        
        t.forward(length)
        t.right(155)
        t.forward(length)  # i found this and it lokked good so i wrote the code from it...
        t.left(110) 
    t.end_fill()

draw_north_star()
turtle.done()



                       
