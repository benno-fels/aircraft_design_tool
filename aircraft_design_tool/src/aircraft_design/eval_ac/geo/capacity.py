
import math


def capacity_main(ac_def, ac_geo):

    #
    # fuselage
    #
    decks_capa_dict = {}
    V_fuel_fus = 0
    V_cargo_fus = 0
    n_pax_fus = 0

    for deck_name in ac_geo["fus"]["decks"]:
        deck_geo = ac_geo["fus"]["decks"][deck_name]
        deck_def = ac_def["fus"][deck_name]

        deck_capacity_dict = calc_deck_capacity(deck_def, deck_geo)
        decks_capa_dict[deck_name] = deck_capacity_dict

        V_fuel_fus += deck_capacity_dict["V_fuel"]
        V_cargo_fus += deck_capacity_dict["V_cargo"]
        n_pax_fus += deck_capacity_dict["n_pax"]

    #
    # wing fuel
    #

    V_fuel_center = ac_geo["wing"]["fuel_center"]
    V_fuel_wing = ac_geo["wing"]["fuel_wing"]

    rho_fuel = ac_def["general"]["rho_fuel"]

    fuel_wing   = rho_fuel * V_fuel_wing
    fuel_center = rho_fuel * V_fuel_center
    fuel_tot    = rho_fuel * (V_fuel_wing + V_fuel_center + V_fuel_fus)

    #
    # output
    #

    return {
        "decks": decks_capa_dict,
        "V_cargo": V_cargo_fus,
        "n_pax": n_pax_fus,

        "fuel_wing": fuel_wing,
        "fuel_center": fuel_center,
        "fuel_total": fuel_tot, 
    }




def calc_deck_capacity(deck_def, deck_geo):

    share_PAX   = deck_def["share_PAX"]
    share_cargo = deck_def["share_cargo"]
    share_fuel  = deck_def["share_fuel"]

    #
    #  cargo and fuel
    #

    Vol = deck_geo["h"] * deck_geo["w"]
    Vol *= (deck_geo["x_end"] - deck_geo["x_start"]) * .8

    V_cargo = Vol * share_cargo
    V_fuel  = Vol * share_fuel

    #
    # passenger
    #
    l_seat  = .8
    w_seat  = .45
    w_aisle = .5

    l_pax = (deck_geo["x_end"] - deck_geo["x_start"]) * share_PAX
    n_rows = math.floor(l_pax / l_seat * .85)

    w_deck = deck_geo["w"]
    w_block = (w_aisle + 6 * w_seat)
    n_blocks = math.floor(w_deck / w_block)

    w_rest = w_deck - w_block * n_blocks - w_aisle
    n_seats_rest = math.floor(w_rest / w_seat)

    seat_per_row = n_blocks *6 + n_seats_rest
    n_aisle = math.ceil(seat_per_row / 6)
    n_pax = seat_per_row * n_rows

    #
    # output
    #

    return {
        "V_fuel": V_fuel,
        "V_cargo": V_cargo,
        "pax_per_row": seat_per_row,
        "n_aisle": n_aisle,
        "n_pax": n_pax,
    }






