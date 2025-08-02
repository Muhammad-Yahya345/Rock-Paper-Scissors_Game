# 🎲 Import random module for making computer choices
import random

# 🏁 Start the game
print("Welcome to Rock, Paper, Scissors!")
print("We will play best of 3.")

# 📌 Main game loop
while True:
    user_score = 0
    computer_score = 0
    round_number = 1

    while user_score < 2 and computer_score < 2:
        print(f"\n🎯 Round {round_number}")
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)

        user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
        while user_choice not in choices:
            print("Invalid choice. Please try again.")
            user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

        print(f"🖥️  Computer chose: {computer_choice}")
        print(f"🧑 You chose: {user_choice}")

        if user_choice == computer_choice:
            print("🤝 It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "rock") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("✅ You win this round!")
            user_score += 1
        else:
            print("❌ Computer wins this round!")
            computer_score += 1

        # Display current scores
        print(f"📊 Current Scores - You: {user_score}, Computer: {computer_score}")
        round_number += 1

    # Final result
    print("\n🏁 Final Scores:")
    print(f"🧑 You: {user_score}")
    print(f"🖥️  Computer: {computer_score}")

    if user_score > computer_score:
        print("🎉 Congratulations! You win the game!")
    else:
        print("💻 Computer wins the game. Better luck next time!")

    # Ask to play again
    play_again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("👋 Thanks for playing! Goodbye!")
        break
