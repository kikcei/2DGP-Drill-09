from pico2d import *

import game_world
import grass
from boy import Boy
from grass import Grass,Grass1


# Game object class here


def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False
        else:
            boy.handle_event(event)


def reset_world():
    global world
    global boy

    grass = Grass()
    game_world.add_object(grass, 2)

    boy = Boy()
    game_world.add_object(boy, 1)

    grass = Grass1()
    game_world.add_object(grass, 0)



def update_world():
   game_world.update_world()


def render_world():
    clear_canvas()
    game_world.draw_world()
    update_canvas()


running = True



open_canvas()
reset_world()
# game loop
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.01)
# finalization code
close_canvas()
