from datetime import date
from data import PLANETS

EARTH_GRAVITY = 9.8
JUMP_VELOCITY = 3.5


def kg_to_lbs(weight_kg):
    return weight_kg * 2.20462


def lbs_to_kg(weight_lbs):
    return weight_lbs / 2.20462


def calculate_planet_weight(weight_kg, gravity_ratio):
    return weight_kg * gravity_ratio


def calculate_earth_age(dob):

    today = date.today()

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    return age


def calculate_planet_age(earth_age, orbital_period):

    if orbital_period is None:
        return "∞ Years\nSource of Time"

    value = round(
        earth_age / orbital_period,
        2
    )

    return f"{value} years"


def calculate_jump_height(gravity_ratio):

    g = gravity_ratio * EARTH_GRAVITY

    if g <= 0:
        return 0

    height = (
        JUMP_VELOCITY ** 2
    ) / (2 * g)

    return round(height, 2)


def escape_message(gravity_ratio):

    if gravity_ratio <= 1:
        return "You CAN escape! 🚀"

    elif gravity_ratio <= 3:
        return "Escape would be difficult 🚀"

    return "You cannot escape this gravity 😅"


def generate_planet_result(
    planet_name,
    weight_kg,
    earth_age=None
):

    planet = PLANETS[planet_name]

    gravity = planet["gravity"]
    orbit = planet["orbit"]

    return {
        "name": planet_name,
        "emoji": planet["emoji"],
        "weight": round(
            calculate_planet_weight(
                weight_kg,
                gravity
            ),
            2
        ),
        "age": (
            calculate_planet_age(
                earth_age,
                orbit
            )
            if earth_age is not None
            else None
        ),
        "jump_height": calculate_jump_height(
            gravity
        ),
        "escape": escape_message(
            gravity
        ),
        "gravity": gravity,
        "color": planet["color"]
    }


def generate_all_results(
    weight_kg,
    earth_age=None
):

    return [
        generate_planet_result(
            planet,
            weight_kg,
            earth_age
        )
        for planet in PLANETS
    ]


def get_extremes(results):

    lightest = min(
        results,
        key=lambda x: x["weight"]
    )

    heaviest = max(
        results,
        key=lambda x: x["weight"]
    )

    return (
        lightest["name"],
        heaviest["name"]
    )