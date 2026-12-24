HARD = {
    5:  ["H", "H", "H", "H", "H", "H", "H", "H", "H", "H"],
    6:  ["H", "H", "H", "H", "H", "H", "H", "H", "H", "H"],
    7:  ["H", "H", "H", "H", "H", "H", "H", "H", "H", "H"],
    8:  ["H", "H", "H", "H", "H", "H", "H", "H", "H", "H"],
    9:  ["H", "D", "D", "D", "D", "H", "H", "H", "H", "H"],
    10: ["D", "D", "D", "D", "D", "D", "D", "D", "H", "H"],
    11: ["D", "D", "D", "D", "D", "D", "D", "D", "D", "H"],
    12: ["H", "H", "S", "S", "S", "H", "H", "H", "H", "H"],
}
for _total in (13, 14, 15, 16):
    HARD[_total] = ["S", "S", "S", "S", "S", "H", "H", "H", "H", "H"]

SOFT = {
    13: ["H", "H", "H", "D", "D", "H", "H", "H", "H", "H"],
    14: ["H", "H", "H", "D", "D", "H", "H", "H", "H", "H"],
    15: ["H", "H", "D", "D", "D", "H", "H", "H", "H", "H"],
    16: ["H", "H", "D", "D", "D", "H", "H", "H", "H", "H"],
    17: ["H", "D", "D", "D", "D", "H", "H", "H", "H", "H"],
    18: ["S", "Ds", "Ds", "Ds", "Ds", "S", "S", "H", "H", "H"],
}

PAIRS = {
    2:  ["P", "P", "P", "P", "P", "P", "H", "H", "H", "H"],
    3:  ["P", "P", "P", "P", "P", "P", "H", "H", "H", "H"],
    4:  ["H", "H", "H", "P", "P", "H", "H", "H", "H", "H"],
    6:  ["P", "P", "P", "P", "P", "H", "H", "H", "H", "H"],
    7:  ["P", "P", "P", "P", "P", "P", "H", "H", "H", "H"],
    8:  ["P", "P", "P", "P", "P", "P", "P", "P", "P", "P"],
    9:  ["P", "P", "P", "P", "P", "S", "P", "P", "S", "S"],
    10: ["S", "S", "S", "S", "S", "S", "S", "S", "S", "S"],
    11: ["P", "P", "P", "P", "P", "P", "P", "P", "P", "P"],
}

NAMES = {
    "H": "Hit",
    "S": "Stand",
    "D": "Double",
    "Ds": "Double or Stand",
    "P": "Split",
}


def card_value(card):
    if card == "A":
        return 11
    if card in ("J", "Q", "K"):
        return 10
    return int(card)


def hand_total(cards):
    values = [card_value(c) for c in cards]
    total = sum(values)
    aces = values.count(11)
    while total > 21 and aces:
        total -= 10        
        aces -= 1
    return total, aces > 0   


def dealer_column(dealer_card):
    value = card_value(dealer_card)
    return 9 if value == 11 else value - 2


def tables_for(num_decks):
    hard = {k: list(v) for k, v in HARD.items()}
    soft = {k: list(v) for k, v in SOFT.items()}
    pairs = {k: list(v) for k, v in PAIRS.items()}

    if num_decks <= 2:
        hard[11][9] = "D"       

    if num_decks == 1:
        soft[13][2] = "D"     
        soft[14][2] = "D"     
        soft[17][0] = "D"      
        soft[18][9] = "S"        
        pairs[6][5] = "P"       

    return hard, soft, pairs


def basic_action(player_cards, dealer_card, num_decks):
    hard_table, soft_table, pair_table = tables_for(num_decks)
    total, soft = hand_total(player_cards)
    col = dealer_column(dealer_card)

    first_two = len(player_cards) == 2
    if first_two:
        a, b = card_value(player_cards[0]), card_value(player_cards[1])
        if a == b and a != 5:
            return pair_table[a][col]

    if soft:
        if total >= 19:
            action = "S"
        elif total < 13:
            action = "H"
        else:
            action = soft_table[total][col]
    else:
        if total >= 17:
            action = "S"
        elif total <= 8:
            action = "H"
        else:
            action = hard_table[total][col]

    if not first_two:
        if action == "D":
            action = "H"
        elif action == "Ds":
            action = "S"
    return action


def play_suggestion(player_cards, dealer_card, num_decks):
    if dealer_card is None or len(player_cards) < 2:
        return "Waiting for cards"

    total, _ = hand_total(player_cards)
    if total > 21:
        return "Bust"
    if total == 21:
        return "Blackjack!" if len(player_cards) == 2 else "Stand"

    return NAMES[basic_action(player_cards, dealer_card, num_decks)]