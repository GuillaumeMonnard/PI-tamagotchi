import hardware
import game_logic
import time

# main game loop
while True:
    # update game_logic.now to current time
    game_logic.now = time.monotonic()
    # lower the gauges when the tick interval has passed
    if game_logic.now - game_logic.last_tick >= game_logic.TICK_INTERVAL:
        game_logic.tick()
    # check if a button press is waiting on the list
    if hardware.pressed_actions:
        # read the name of the oldest press
        played_action = hardware.pressed_actions[0]
        # accept the press only if the cooldown has passed
        if game_logic.try_action():
            # run the action matching the button
            if played_action == "eat":
                game_logic.eat()
            elif played_action == "play":
                game_logic.play()
            elif played_action == "sleep":
                game_logic.sleep()
        # clear the list
        hardware.pressed_actions.clear()
    # check the state and break the loop if state is "dead"
    if game_logic.state() == "dead":
        print("DEAD")
        break