from gpiozero import Button

# button setup
btn_eat = Button(4, bounce_time=0.05)
btn_play = Button(17, bounce_time=0.05)
btn_sleep = Button(22, bounce_time=0.05)

# pressed action memory
pressed_actions = []

# button press handlers
def btn_eat_press():
    pressed_actions.append("eat")

def btn_play_press():
    pressed_actions.append("play")

def btn_sleep_press():
    pressed_actions.append("sleep")

# btn press action
btn_eat.when_pressed = btn_eat_press

btn_play.when_pressed = btn_play_press

btn_sleep.when_pressed = btn_sleep_press
