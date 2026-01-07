import sys
import random
from itertools import combinations

def make_deck():
    return [x for x in range(1,14) for _ in range(4)]

def parse_card(card):
    card = card.strip().upper()
    if card == 'A': return 1
    if card == 'J': return 11
    if card == 'Q': return 12
    if card == 'K': return 13
    return int(card)

def expected_mean(observed, remaining, k):
    obs_sum = sum(observed)
    remaining_mean = sum(remaining) / len(remaining)
    return (obs_sum + k * remaining_mean) / 7

def expected_median_mc(observed, remaining, k, n_samples = 5000):
    if k == 0:
        return float(sorted(observed)[3])
    
    if k <= 2:
        total = 0
        count = 0
        for draw in combinations(remaining, k):
            hand = sorted(observed + list(draw))
            total += hand[3]
            count += 1
        return total / count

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

def interactive():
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

def evaluate(n_hands=10000):
    deck = make_deck()

    stages = {
        1: {'mean_error': [], 'median_error': []},
        2: {'mean_error': [], 'median_error': []},
        3: {'mean_error': [], 'median_error': []},
    }

    for i in range(n_hands):
        if i % 200 == 0:
            print(f"{i}/{n_hands}...")
        
        hand = random.sample(deck, 7)
        actual_mean = sum(hand) / 7
        actual_median = sorted(hand)[3]
        
        for stage, n_seen in [(1, 2), (2, 5), (3, 6)]:
            observed = hand[:n_seen]
            mean_g, median_g = optimal_guess(observed, deck)
            stages[stage]['mean_error'].append(mean_g - actual_mean)
            stages[stage]['median_error'].append(median_g - actual_median)
    
    print(f"\nevaluated {n_hands} hands")
    
    for stage, seen in [(1,2), (2,5), (3,6)]:
        mean_error = stages[stage]['mean_error']
        median_error = stages[stage]['median_error']
        mean_bias = sum(mean_error) / len(mean_error)
        mean_mae = sum(abs(e) for e in mean_error) / len(mean_error)
        mean_rmse = (sum(e**2 for e in mean_error) / len(mean_error))**0.5

        median_bias = sum(median_error) / len(median_error)
        median_mae = sum(abs(e) for e in median_error) / len(median_error)
        median_rmse = (sum(e**2 for e in median_error) / len(median_error))**0.5

        print(f"\nstage {stage} ({seen} seen, {7-seen} hidden):")
        print(f"  mean:   bias={mean_bias:+.3f}, mae={mean_mae:.3f}, rmse={mean_rmse:.3f}")
        print(f"  median: bias={median_bias:+.3f}, mae={median_mae:.3f}, rmse={median_rmse:.3f}")

if __name__ == "__main__":
    if "--eval" in sys.argv:
        evaluate(10000)
    else:
        interactive()
