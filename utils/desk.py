def create_card(rank:str,suite:str) -> dict:
    card_dict = {"rank" : 1,
                  "suite" : "H",
                  "value": 1,
                  "rank" : 2,
                  "suite" : "H",
                  "value": 2,
                  "rank" : 3,
                  "suite" : "H",
                  "value": 3,
                  "rank" : 4,
                  "suite" : "H",
                  "value": 4,
                  "rank" : 5,
                  "suite" : "H",
                  "value": 5,
                  "rank" : 6,
                  "suite" : "H",
                  "value": 6,
                  "rank" : 7,
                  "suite" : "H",
                  "value": 7,
                  "rank" : 8,
                  "suite" : "H",
                  "value": 8,
                  "rank" : 9,
                  "suite" : "H",
                  "value": 9,
                  "rank" : 10,
                  "suite" : "H",
                  "value": 10,
                  "rank" : 11,
                  "suite" : "H",
                  "value": "J",
                  "rank" : 12,
                  "suite" : "H",
                  "value": "Q",
                  "rank" : 13,
                  "suite" : "H",
                  "value": "K",
                  "rank" : 14,
                  "suite" : "H",
                  "value": "S",
                 }
    if suite == "H":
        card_dict.update({"value":"H"})
    elif suite == "D":
        card_dict.update({"value":"D"})
    elif suite == "C":
        card_dict.update({"value":"C"})
    elif suite == "S":
        card_dict.update({"value":"S"})

    return
def compare_cards(p1_card:dict, p2_card:dict) -> str:
     return
def create_deck() -> list[dict]:
     return
def shuffle(deck:list[dict]) -> list[dict]:
      return