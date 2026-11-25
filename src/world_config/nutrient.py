from enum import IntEnum

class Nutrient(IntEnum):
    FUEL = 0
    MINERAL = 1


Nutrients = {
    Nutrient.FUEL : {
        "kind"   : "hotspot",
        "min"    : 10,
        "max"    : 30,
        "regen"  : 0.004,
        "count"  : 4,
        "radius" :[4,8]
    },
    Nutrient.MINERAL : {
        "kind"   : "hotspot",
        "max"    : 30,
        "regen"  : 0.005,
        "count"  : 6,
        "radius" : [2,7]
    }
}