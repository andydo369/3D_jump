# Ursina 3D Game Engine
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
player = FirstPersonController()

# Objects
platform = Entity(model="cube", scale=(50,1,50), collider="box", texture="white_cube", texture_scale=(50,50))

# Start
reset = False
def start():
    global reset

    locations = set()
    for i in range(300):
        x = random.randrange(-24,24,2)
        y = 0
        z = random.randrange(-24,24,2)
        locations.add((x,y,z))

    final_goal = random.choice(list(locations))
    locations.remove(final_goal)

    for location in locations:
        cube_width = 2
        cube_height = random.randrange(3,8,1)
        cube_depth = 1
        block = Entity(model="cube", scale=(cube_width,cube_height,cube_depth),texture="brick", color=color.blue, collider="box", position=location)
        if reset:
            locations.clear()
            block.kill()
    
    return final_goal

goal = Entity(model="sphere", scale=2, color=color.orange, position=start(), texture="shore", collider="mesh")
countdown_time = 30



timer_text = Text(text=f"{countdown_time}", t=30)





# Update

def update():
    global countdown_time
    if distance(player.position, goal.position) < 1:
        Text(text="You Win!", scale=0.4, origin=(0,0))
        application.pause()
        return
    
    if held_keys["escape"]:
        application.quit()

    if player.y < -10:
        player.position = (0, 15, 0)

    if held_keys["e"]:
        player.jump_height = 10
    
    if held_keys["q"]:
        player.speed = 10

    if held_keys["r"]:
        reset = True
        start()

    countdown_time -= time.dt
    timer_text.text = str(round(countdown_time, 1))
    if countdown_time < 0 :
        Text(text="You Lose!")
        application.pause()
        return



if __name__ == "__main__":
    app.run()