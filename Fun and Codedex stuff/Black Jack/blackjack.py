import random

ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
values = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10, "A": 11
}


def new_shoe(decks=4):
    shoe = ranks * (4 * decks)
    random.shuffle(shoe)
    return shoe


def score(hand):
    total = sum(values[r] for r in hand)
    aces = hand.count("A")
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total


def is_blackjack(hand):
    return len(hand) == 2 and score(hand) == 21


def fmt(hand, hide_first=False):
    if hide_first:
        return f"[??] {hand[1]}"
    return " ".join(hand) + f" ({score(hand)})"


def play():
    chips = 100
    shoe = new_shoe()

    while chips > 0:
        if len(shoe) < 30:
            print("\nReshuffling shoe...")
            shoe = new_shoe()

        print(f"\n--- Chips: ${chips} ---")
        while True:
            try:
                bet = int(input("Place your bet: "))
                if 1 <= bet <= chips:
                    break
            except ValueError:
                pass
            print(f"Enter a number between 1 and {chips}.")

        chips -= bet
        hands = [[shoe.pop(), shoe.pop()]]
        bets = [bet]
        dealer = [shoe.pop(), shoe.pop()]

        print(f"Dealer: {fmt(dealer, hide_first=True)}")

        insurance = 0
        if dealer[1] == "A" and chips >= bet // 2 and bet >= 2:
            if input(f"Insurance for ${bet // 2}? (y/n): ").lower() == "y":
                insurance = bet // 2
                chips -= insurance

        if is_blackjack(dealer):
            print(f"Dealer has Blackjack! {fmt(dealer)}")
            if insurance:
                print(f"Insurance pays ${insurance * 3}!")
                chips += insurance * 3
            if is_blackjack(hands[0]):
                print("Push! You also have Blackjack.")
                chips += bets[0]
            else:
                print("Dealer wins.")
            continue
        elif insurance:
            print("No dealer Blackjack. Insurance lost.")

        if is_blackjack(hands[0]):
            payout = int(bets[0] * 2.5)
            chips += payout
            print(f"Your hand: {fmt(hands[0])} -> Blackjack! You win ${payout - bets[0]}!")
            continue

        i = 0
        while i < len(hands):
            hand = hands[i]
            while score(hand) < 21:
                label = f"Hand {i + 1}" if len(hands) > 1 else "Your hand"
                print(f"\n{label}: {fmt(hand)} | Bet: ${bets[i]}")

                options = ["[H]it", "[S]tand"]
                can_double = len(hand) == 2 and chips >= bets[i]
                can_split = (
                    len(hands) == 1
                    and len(hand) == 2
                    and values[hand[0]] == values[hand[1]]
                    and chips >= bets[i]
                )
                if can_double:
                    options.append("[D]ouble")
                if can_split:
                    options.append("S[p]lit")

                move = input(f"Choose ({', '.join(options)}): ").strip().lower()

                if move == "h":
                    hand.append(shoe.pop())
                elif move == "s":
                    break
                elif move == "d" and can_double:
                    chips -= bets[i]
                    bets[i] *= 2
                    hand.append(shoe.pop())
                    print(f"Doubled down: {fmt(hand)}")
                    break
                elif move == "p" and can_split:
                    chips -= bets[i]
                    hands = [[hand[0], shoe.pop()], [hand[1], shoe.pop()]]
                    bets = [bets[i], bets[i]]
                    hand = hands[i]
                    if hand[0] == "A":
                        print(f"Split Aces: {fmt(hands[0])} | {fmt(hands[1])}")
                        i = len(hands)
                        break
                else:
                    print("Invalid option.")
            i += 1

        if any(score(h) <= 21 for h in hands):
            while score(dealer) < 17:
                dealer.append(shoe.pop())

        print(f"\nDealer final: {fmt(dealer)}")
        d_score = score(dealer)

        for idx, hand in enumerate(hands):
            p_score = score(hand)
            prefix = f"Hand {idx + 1}: " if len(hands) > 1 else "Result: "
            if p_score > 21:
                print(f"{prefix}{fmt(hand)} -> Bust! Lost ${bets[idx]}.")
            elif d_score > 21 or p_score > d_score:
                chips += bets[idx] * 2
                print(f"{prefix}{fmt(hand)} -> Win! +${bets[idx]}.")
            elif d_score > p_score:
                print(f"{prefix}{fmt(hand)} -> Dealer wins. Lost ${bets[idx]}.")
            else:
                chips += bets[idx]
                print(f"{prefix}{fmt(hand)} -> Push. Bet returned.")

    print("\nYou're out of chips! Game over.")


if __name__ == "__main__":
    play()
