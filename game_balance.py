import random
import sequence_creation as sqc
from main import rps_n_rounds

# Weight vectors
w1 = (0.364, 0.202, 0.434)  #weight vector of Player 1
w2 = (0.280, 0.422, 0.298)  # weight vector of  Player 2

# Sequence generation methods
seq_methods = [
    sqc.random_sequence,
    sqc.cyclic_sequence,
    sqc.group_in_triplets_sequence,
    sqc.adaptive_choice_sequence,
    sqc.max_two_repeats_if_possible_sequence
]

method_names = [m.__name__ for m in seq_methods]

# Player 1: method vs method -> [wins, draws, losses]
p1_method_vs_method = {
    m1.__name__: {
        m2.__name__: [0, 0, 0] for m2 in seq_methods
    }
    for m1 in seq_methods
}

total_games = 0
total_draws = 0


# Simulation
if __name__ == "__main__":

    sim_num = 100_000

    for _ in range(sim_num):

        func1 = random.choice(seq_methods)
        func2 = random.choice(seq_methods)

        seq1 = func1(w1)
        seq2 = func2(w2)

        score1 = rps_n_rounds(seq1, seq2)

        total_games += 1

        m1 = func1.__name__
        m2 = func2.__name__

        if score1 > 0:
            p1_method_vs_method[m1][m2][0] += 1
        elif score1 == 0:
            p1_method_vs_method[m1][m2][1] += 1
            total_draws += 1
        else:
            p1_method_vs_method[m1][m2][2] += 1

    # Total draw percentage
    draw_percentage = total_draws / total_games
    print(f"\nTotal draw percentage across all games: {draw_percentage:.2%}\n")

    # Method vs method win rates (for player 1)
    print("Player 1 win & draw rates by method matchup:\n")

    for m1 in method_names:
        print(f"Method: {m1}")
        for m2 in method_names:
            wins, draws, losses = p1_method_vs_method[m1][m2]
            total = wins + draws + losses

            if total == 0:
                win_rate = 0.0
                draw_rate = 0.0
            else:
                win_rate = wins / total
                draw_rate = draws / total

            print(
                f"  vs {m2}: "
                f"win = {win_rate:.2%}, "
                f"draw = {draw_rate:.2%} "
                f"({total} games)"
            )
        print()

