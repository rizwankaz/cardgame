import random

def make_deck():
    return [x for x in range(1,14) for _ in range(4)]

def parse_card(card):
    card = card.strip().upper()
    if card == 'A':
        return 1
    elif card == 'J':
        return 11
    elif card == 'Q':
        return 12
    elif card == 'K':
        return 13
    else:
        return int(card)

def expected_mean(observed, remaining, k):
    obs_sum = sum(observed)
    remaining_mean = sum(remaining) / len(remaining)
    return (obs_sum + k * remaining_mean) / 7

def expected_median_mc(observed, remaining, k, n_samples = 100000):
    if k == 0:
        return float(sorted(observed)[3])
    medians = []
    for _ in range(n_samples):
        draw = random.sample(remaining, k)
        hand = sorted(observed + draw)
        medians.append(hand[3])
    return sum(medians) / len(medians)

def optimal_guess(observed, deck):
    remaining = deck.copy()
    for card in observed:
        remaining.remove(card)
    k = 7 - len(observed)
    return expected_mean(observed, remaining, k), expected_median_mc(observed, remaining, k)

def main():
    deck = make_deck()
    strings = []
    values = []

    print("enter cards as: A 2 3 ... J Q K")

    print("\ndraw two cards:")
    cards = input("> ").split()
    strings.extend(cards)
    values.extend(parse_card(card) for card in cards)

    mean_g, median_g = optimal_guess(values, deck)
    print(f"seen: {' '.join(strings)}")
    print(f"guess mean: {mean_g:.3f}, guess median: {median_g:.3f}")

    print("\ndraw three more cards:")
    cards = input("> ").split()
    strings.extend(cards)
    values.extend(parse_card(card) for card in cards)

    mean_g, median_g = optimal_guess(values, deck)
    print(f"seen: {' '.join(strings)}")
    print(f"guess mean: {mean_g:.3f}, guess median: {median_g:.3f}")

    print("\ndraw last card:")
    cards = input("> ").split()
    strings.extend(cards)
    values.extend(parse_card(card) for card in cards)

    mean_g, median_g = optimal_guess(values, deck)
    print(f"seen: {' '.join(strings)}")
    print(f"guess mean: {mean_g:.3f}, guess median: {median_g:.3f}")

    print("\nfinal card:")
    cards = input("> ").strip()
    strings.extend(cards)
    values.extend(parse_card(card) for card in cards)

    actual_mean = sum(values) / 7
    actual_median = sorted(values)[3]

    print(f"hand: {' '.join(strings)}")
    print(f"actual mean: {actual_mean:.3f}, actual median: {actual_median}")

if __name__ == "__main__":
    main()
