import random

def draw_card():
    """Draw a card and return its Baccarat value."""
    card = random.randint(1, 13)

    if card >= 10:
        return 0  # 10, J, Q, K
    return card

def hand_total(cards):
    """Calculate Baccarat hand value."""
    return sum(cards) % 10

def play_round(balance):
    print("\n=== New Round ===")
    print(f"Current balance: ${balance}")

    bet = int(input("Enter your bet: $"))

    while bet > balance or bet <= 0:
        print("Invalid bet.")
        bet = int(input("Enter your bet: $"))

    choice = input("Bet on Player, Banker, or Tie: ").lower()

    player = [draw_card(), draw_card()]
    banker = [draw_card(), draw_card()]

    player_total = hand_total(player)
    banker_total = hand_total(banker)

    print(f"\nPlayer cards: {player} = {player_total}")
    print(f"Banker cards: {banker} = {banker_total}")

    if player_total > banker_total:
        winner = "player"
    elif banker_total > player_total:
        winner = "banker"
    else:
        winner = "tie"

    print(f"\nWinner: {winner.capitalize()}")

    if choice == winner:
        balance += bet
        print(f"You won ${bet}!")
    else:
        balance -= bet
        print(f"You lost ${bet}.")

    return balance

def main():
    print("=== Baccarat Game ===")
    print("Try to grow your balance by betting correctly!")

    balance = 100
    rounds_won = 0
    rounds_lost = 0

    while balance > 0:
        old_balance = balance
        balance = play_round(balance)

        if balance > old_balance:
            rounds_won += 1
        else:
            rounds_lost += 1

        print(f"Balance: ${balance}")

        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            break

    print("\n=== Game Over ===")
    print(f"Final Balance: ${balance}")
    print(f"Wins: {rounds_won}")
    print(f"Losses: {rounds_lost}")

main()