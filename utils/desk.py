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
                  "rank" : "J",
                  "suite" : "H",
                  "value": 11,
                  "rank" : "Q",
                  "suite" : "H",
                  "value": 12,
                  "rank" : "K",
                  "suite" : "H",
                  "value": 13,
                  "rank" : "A",
                  "suite" : "H",
                  "value": 14,
                 }
    if suite in suite == "H":
        card_dict["suite"] = "H"
    elif suite in suite == "D":
        card_dict["suite"] = "D"
    elif suite in suite == "C":
        card_dict["suite"] = "C"
    elif suite in suite == "S":
        card_dict["suite"] = "S"
    return card_dict
create_card("A","C")
def compare_cards(p1_card:dict, p2_card:dict) -> str:
     return
def create_deck() -> list[dict]:
     return
def shuffle(deck:list[dict]) -> list[dict]:
      return