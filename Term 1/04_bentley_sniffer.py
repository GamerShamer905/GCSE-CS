import time
import random
def greeting():
    print("Waking Up Bentley")
    time.sleep(3)
    print("""
                .--~~,__
    :-....,-------`~~'._.'
    `-,,,  ,_      ;'~U'
    _,-' ,'`-__; '--.
    (_/'~~      ''''(;
    """)
    print("Bentley is awake")
def obstacle_list():
    obstacles = []
    for i in range(12):
        obstacles.append("")
    boot = random.randint(1,9)
    sock = random.randint(1,9)
    while boot == sock or boot + 1 == sock or boot - 1 == sock:
        sock = random.randint(1,9)
    obstacles[sock] = "s"
    obstacles[boot] = "b"
    obstacles[11] = "o"
    obstacles[0] = "B"
    return obstacles
def distance_ahead(obstacles):
    bentley_index = obstacles.index("B")
    boot_index = obstacles.index("b")
    sock_index = obstacles.index("s")
    ball_index = obstacles.index("o")
    if boot_index - bentley_index < 0 or sock_index - bentley_index < 0:
        return ball_index - bentley_index - 1
    elif boot_index - bentley_index < sock_index - bentley_index:
        return boot_index - bentley_index - 1
    elif boot_index - bentley_index > sock_index - bentley_index:
        return sock_index - bentley_index - 1
def what_is_ahead(distance_ahead, obstacles):
    if obstacles[obstacles.index("B")+distance_ahead+1] == "s":
        return "sock"
    elif obstacles[obstacles.index("B")+distance_ahead+1] == "b":
        return "boot"
    elif obstacles[obstacles.index("B")+distance_ahead+1] == "o":
        return "ball"
def move_bentley(distanced_moved, obstacles):
    bentley_position = obstacles.index("B")
    obstacles[bentley_position] = ""
    obstacles[bentley_position+distanced_moved] = "B"
    return energy_lost(distance_moved, False)
def energy_lost(distance_moved, moved_around_object):
    energy = distance_moved*5 + 4
    if moved_around_object == True:
        energy = energy + 10
    return energy
def move_around(obstacles):
    bentley_location = obstacles.index("B")
    obstacles[bentley_location] = ""
    obstacles[bentley_location+2] = "B"
    return energy_lost(2, True)


energy = 100
obstacles = obstacle_list()
greeting()

print("UH OH, Bentley wants the ball, but there is some stuff in his way!, help him get to the ball.")
while True:
    print(obstacles)
    if energy <= 20:
        print("Bentley is tired, he is going to sleep")
        dog = r"""
                                                Z
                                            z
                _.--~~~~~--._              z
            ,-'             `-. .--~~,__
            ,'   ,--.            `--`~~'._.'
        /    (    )               ;'~U' df5'
            \    `--'           ,-'---.\/.---'-.
        :-....,--(_/'~~_________(_____ /\ _____)
        """

        print(dog)
        break
    distance = distance_ahead(obstacles)
    next_obj = what_is_ahead(distance, obstacles)
    print(f"There is a {next_obj} {distance} move(s) ahead")
    if distance == 0:
        print('"RUFF RUFF" - translating - "There is something in the way!"')
        print("Let's make Bentley move around!")
        while True:
            check = input('Lets make Bentley move around! - Type in "move around"!')
            if check != "move around":
                print('Bentley does not know what that means, can you type in "move around"?')
            else:
                print(obstacles)
                break
        energy = energy - move_around(obstacles)
    while True:
        try:
            distance_moved = int(input("How much should Bentley move?: "))
            if distance_moved > distance:
                print('"ARF ARF" - translated - "There is something in the way!"')
                break
            if distance_moved > 0 and distance_moved < 6:
                energy = energy - move_bentley(distance_moved, obstacles)
                break
        except:
            print("Uh oh, bentley was confused, can you give him a number from 1 - 5")
