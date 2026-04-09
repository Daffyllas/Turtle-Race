import turtle
import time
import random



COLORS = ["red", "green", "cyan", "brown", "blue", "orange", "yellow", "pink", "purple", "black"]
WIDTH,HEIGHT = 500,500



def pick_number_of_racers():
    racers = 0
    while True :
        racers = input("Enter the number of racers (2-10) : ")
        if racers.isdigit() :
            racers = int(racers)
        else :
            print("Add a valid number of racers (2-10)")
            continue


        if 2 <= racers <= 10 :
            return racers
        else :
            print("Number not in range")




def init_turtle():
   
    screen = turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title("Turtle Race")



def race(colors) :
    turtles = create_racers(colors)
    while True :
        for racer in turtles :
            distance = random.randrange(1,20)
            racer.forward(distance)

            x,y = racer.pos()
            if y >= HEIGHT // 2-10 :
                return colors[turtles.index(racer)]



def create_racers(colors) :
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, colors in enumerate(colors) :
       racer = turtle.Turtle()
       racer.color(colors)
       racer.shape("turtle")
       racer.left(90)
       racer.penup()
       racer.setpos(-WIDTH//2 + (i+1) * spacingx, -HEIGHT//2 + 20)
       racer.pendown()
      
       turtles.append(racer)
       time.sleep(1)
    return turtles








       
       
   



racers = pick_number_of_racers()

init_turtle()

random.shuffle(COLORS)
colors = COLORS[:racers]


winner = race(colors)
print(winner)

time.sleep(20)
