from random import randint
import time
# -------------------------- SETUP --------------------------------------------------------------------
# minimum time in seconds between two accepted button presses
COOLDOWN = 15

# time in seconds between two automatic gauge decreases
TICK_INTERVAL = 10

# a gauge below this value counts as low (used to compute the pet state)
LOW_THRESHOLD = 33

# gauges, each between GAUGE_MIN and GAUGE_MAX
GAUGE_MAX = 100
GAUGE_MIN = 0
hunger = randint(50, 100)
mood = randint(50, 100)
energy = randint(50, 100)

# boost a button press gives to its gauge, between EFFECT_MIN and EFFECT_MAX
EFFECT_MIN = 15
EFFECT_MAX = 30

# amount lost by the other gauge when an action is performed (energy for eat and play, hunger for sleep)
SIDE_COST = 5

# amount lost by the gauges when an interval of time has passed
DECAY_MIN = 1
DECAY_MAX = 5

# current time at launch, used to initialize last_tick and last_press
now = time.monotonic()

# value of the last automatic gauge decrease, starts at the current time when the game launches
last_tick = now
# value of the last accepted button press, starts at now - COOLDOWN so the first press is accepted
last_press = now - COOLDOWN
# --------------------------------------------------------------------------------------------------------

# sleep function
def sleep():
    # access global gauges
    global energy
    global hunger
    # boost setup
    boost = randint(EFFECT_MIN, EFFECT_MAX)
    # update gauges
    energy = min(GAUGE_MAX, energy + boost)
    hunger = max(GAUGE_MIN, hunger - SIDE_COST)

# eat function
def eat():
    # access global gauges
    global hunger
    global energy
    # boost setup
    boost = randint(EFFECT_MIN, EFFECT_MAX)
    # update gauges
    hunger = min(GAUGE_MAX, hunger + boost)
    energy = max(GAUGE_MIN, energy - SIDE_COST)

# play function
def play():
    # access global gauges
    global mood
    global energy
    # boost setup
    boost = randint(EFFECT_MIN, EFFECT_MAX)
    # update gauges
    mood = min(GAUGE_MAX, mood + boost)
    energy = max(GAUGE_MIN, energy - SIDE_COST)


# tick function
def tick():
    # access global gauges
    global last_tick
    global hunger
    global mood
    global energy
    # decay variable setup
    hunger_decay = randint(DECAY_MIN, DECAY_MAX)
    mood_decay = randint(DECAY_MIN, DECAY_MAX)
    energy_decay = randint(DECAY_MIN, DECAY_MAX)
    # update gauges
    hunger = max(GAUGE_MIN, hunger - hunger_decay)
    mood = max(GAUGE_MIN, mood - mood_decay)
    energy = max(GAUGE_MIN, energy - energy_decay)
    # update last_tick
    last_tick = now


# state verification function
def state():
    # gauges list
    gauges_list = [hunger, mood, energy]
    # number of gauges below the threshold
    low_count = 0
    # count the low gauges
    for gauge in gauges_list:
        if gauge < LOW_THRESHOLD:
            low_count += 1
    # decide the state from the number of gauges below the threshold
    if low_count == 3:
        return "dead"
    elif low_count == 2:
        return "critical"
    elif low_count == 1:
        return "lacking"
    else:
        return "healthy"

# check the cooldown and restart it if the press is accepted
def try_action():
    global last_press
    if now - last_press >= COOLDOWN:
        # press is accepted
        last_press = now
        return True
    # press is not accepted
    return False