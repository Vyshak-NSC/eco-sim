from enum import IntEnum

class Action(IntEnum):
    STAY  = 1
    UP    = 2
    RIGHT = 3
    DOWN  = 4
    LEFT  = 5
    EAT   = 6


DIRECTIONS = {
    Action.STAY:  (0, 0),
    Action.UP:    (0, -1),
    Action.RIGHT: (1, 0),
    Action.DOWN:  (0, 1),
    Action.LEFT:  (-1, 0),
}
