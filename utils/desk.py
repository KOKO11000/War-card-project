def create_card(rank:str,suite:str) -> dict:
    
    value = 0
    
    card_dict = {"rank" : rank,
                  "suite":suite,
                 }
    
        
    
    if rank  == "1":
        value = 1
    if rank == "2":
         value = 2
    if rank == "3":
         value = 3
    if rank == "4":
         value = 4
    if rank == "5":
         value = 5
    if rank == "6":
         value = 6
    if rank == "7":
         value = 7
    if rank == "8":
         value = 8
    if rank == "9":
         value = 9
    if rank == "10":
         value = 10
    if rank == "J":
         value = 11
    if rank == "Q":
         value = 12
    if rank == "K":
         value = 13
    if rank == "A":
         value = 14
        
    if suite in suite == "H":
        card_dict["suite"] = "H"
    elif suite in suite == "D":
        card_dict["suite"] = "D"
    elif suite in suite == "C":
        card_dict["suite"] = "C"
    elif suite in suite == "S":
        card_dict["suite"] = "S"

    card_dict["value"] = value
    return card_dict

create_card("J","C")

def compare_cards(p1_card:dict, p2_card:dict) -> str:

     if p1_card > p2_card:
          return f"The winner is: {p1_card}"
     elif p2_card > p1_card:
          return f"The winner is: {p2_card}"
     elif p1_card == p2_card:
          return "WAR!!!"
compare_cards(create_card("2","H"),create_card("5","D"))
    #  return 
def create_deck() -> list[dict]:
     return
def shuffle(deck:list[dict]) -> list[dict]:
      return