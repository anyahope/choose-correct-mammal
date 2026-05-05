import os
import random
os.environ['SDL_VIDEO_WINDOW_POS']=f'{100}, {100}'

import pgzrun

WIDTH = 1000
HEIGHT = 800

final_level = 8
current_level = 1
game_speed = 6
game_over = False
game_complete = False
mammals = ['cat', 'kangaroo', 'narwhal', 'platypus', 'whale']
other_animals = ['frog', 'kiwi', 'lizard', 'penguin', 'snake']


animals = []
animations = []


def draw():
    screen.blit('background', (0, 0))
    if game_over == True:
        screen.draw.text("Game over, you lose", center = (WIDTH//2, HEIGHT//2), fontsize = 100) #//--> floor division, round to floor whole number
    elif game_complete == True:
        screen.draw.text("Game complete, you win!", center = (WIDTH//2, HEIGHT//2), fontsize = 100 )
    else:
        for animal in animals:
            animal.draw()


def create_animal_actors(number_of_extra_actors): #number_of_extra_actors is the number of non-mammals that are being used in that round
    actors_to_create = [random.choice(mammals)] #mammals only one in each level, only one correct answer
    print(actors_to_create)
    for i in range(number_of_extra_actors):
        other_animal = random.choice(other_animals)
        actors_to_create.append(other_animal)

    #shuffle actors to create list
    random.shuffle(actors_to_create) #shuffle the actors randomises the position of the actors so the position doesn't get repeated each round
    #scroll through each item of the list actors to create and convert them into an actor
    actors = []
    for each_item in actors_to_create:
        #print(each_item, end=' ')
        actor = Actor(each_item)
        actors.append(actor)
    
    #positioning of actors on equal distance
    num_of_gaps = len(actors) + 1
    gap_size = WIDTH // num_of_gaps #floor division
    
    #enumerate: is a function that takes a list as a parameter and returns the index of each element and the element itself for actor
    for index, actor in enumerate(actors): 
        x_pos = (index + 1) * gap_size # (index+1)--> adds the index with one and then multiplies it with the gap size to find x-axis position
        actor.x = x_pos
    return actors

def animate_actors(actors_to_animate): #parameters are new variables that receive data. they are expected to receive data at the time of the calling of the function
    global animations
    for actor in actors_to_animate:
        dur = game_speed - current_level
        actor.anchor = ("center", "bottom")
        animation = animate(actor, duration = dur, on_finished = handle_game_over, y = HEIGHT)
        animations.append(animation)

def handle_game_over():

#call the function
animals = create_animal_actors(current_level)




pgzrun.go() 