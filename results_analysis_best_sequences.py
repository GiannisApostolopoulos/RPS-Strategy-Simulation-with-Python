import pickle as pkl
import os
from collections import defaultdict
import numpy as np
import matplotlib.pyplot as plt

# Paths
results_dir = os.path.join("results", "Results-best-sequences-fixed-weights")
p1_path = os.path.join(results_dir, "p1_sequences.pkl")
p2_path = os.path.join(results_dir, "p2_sequences.pkl")

# Load results
with open(p1_path, "rb") as file:
    p1_sequences = pkl.load(file)

with open(p2_path, "rb") as file:
    p2_sequences = pkl.load(file)


def analyze_player_sequences(seq_dict, player_name):
    print(f"\n================ {player_name} ================\n")

    seq_stats = {}
    method_stats = defaultdict(lambda: [0, 0, 0])  # wins, ties, losses
    all_scores = []

    # Build sequence stats. Remember that the key in these dicts is of the form: (tuple(seq1), s1_func.__name__),
    # with the first coord being the sequence itself and the second being the method used to generate it
    for (seq, method_name), stats in seq_dict.items():
        wins, ties, losses, total_score = stats
        occurrences = wins + ties + losses
        avg_score = total_score / occurrences if occurrences > 0 else 0

        seq_stats[(seq, method_name)] = {
            "wins": wins,
            "ties": ties,
            "losses": losses,
            "total_score": total_score,
            "avg_score": avg_score,
            "occurrences": occurrences
        }

        method_stats[method_name][0] += wins
        method_stats[method_name][1] += ties
        method_stats[method_name][2] += losses

        # Each game contributes one score value
        all_scores.extend([avg_score] * occurrences)

    total_games = sum(s["occurrences"] for s in seq_stats.values())
    total_wins = sum(s["wins"] for s in seq_stats.values())

    avg_win_rate = total_wins / total_games
    avg_score_total = np.mean(all_scores)
    std_score = np.std(all_scores)

    lower_5, upper_95 = np.percentile(all_scores, [5, 95])

    outlier_threshold = 2 * std_score
    num_outliers = sum(
        1 for s in all_scores if s < -outlier_threshold or s > outlier_threshold
    )
    pct_outliers = (num_outliers / len(all_scores)) * 100

    print(f"Total sequences observed: {len(seq_stats)}")
    print(f"Average number of occurrences per sequence: {total_games / len(seq_stats):.2f}")
    print(f"Maximum occurrences of a single sequence: {max(s['occurrences'] for s in seq_stats.values())}")
    print(f"Total wins for {player_name}: {total_wins}")
    print(f"Average win/loss rate: {avg_win_rate:.3f}")
    print(f"Average score: {avg_score_total:.3f}")
    print(f"Standard deviation of scores: {std_score:.3f}")
    print(f"Interval containing 90% of scores: [{lower_5:.3f}, {upper_95:.3f}]")
    print(f"Percentage of outlier scores (> ±{outlier_threshold:.3f}): {pct_outliers:.2f}%")

    # ----------------------------
    # Best by number of wins
    # ----------------------------
    max_wins = max(s["wins"] for s in seq_stats.values())
    best_by_wins = [k for k, s in seq_stats.items() if s["wins"] == max_wins]

    print(f"\nBest sequence(s) by number of wins ({max_wins} wins):")
    for seq, method in best_by_wins:
        s = seq_stats[(seq, method)]
        print(
            f"{seq} (method: {method}) -> "
            f"Wins={s['wins']}, Losses={s['losses']}, Ties={s['ties']}, "
            f"Total score={s['total_score']}, Occurrences={s['occurrences']}"
        )

    # ----------------------------
    # Best by total score
    # ----------------------------
    max_total_score = max(s["total_score"] for s in seq_stats.values())
    best_by_total = [k for k, s in seq_stats.items() if s["total_score"] == max_total_score]

    print(f"\nBest sequence(s) by total score ({max_total_score} points):")
    for seq, method in best_by_total:
        s = seq_stats[(seq, method)]
        print(
            f"{seq} (method: {method}) -> "
            f"Wins={s['wins']}, Losses={s['losses']}, Ties={s['ties']}, "
            f"Occurrences={s['occurrences']}, Avg score={s['avg_score']:.3f}"
        )

    # ----------------------------
    # Best by win/loss rate (non-trivial)
    # ----------------------------
    non_trivial = {
        k: s for k, s in seq_stats.items()
        if not (s["wins"] == s["occurrences"] and s["occurrences"] <= 5)   # threshold for occurrences is "at least 6"
    }

    max_win_rate = max(
        s["wins"] / s["occurrences"] for s in non_trivial.values()
    )

    best_by_win_rate = [
        k for k, s in non_trivial.items()
        if s["wins"] / s["occurrences"] == max_win_rate
    ]

    print(f"\nBest sequence(s) by win/loss rate (excluding single-occurrence wins):")
    for seq, method in best_by_win_rate:
        s = seq_stats[(seq, method)]
        print(
            f"{seq} (method: {method}) -> "
            f"Win/Loss rate={s['wins'] / s['occurrences']:.3f}, "
            f"Wins={s['wins']}, Occurrences={s['occurrences']}"
        )

    # ----------------------------
    # Top 10 by average score
    # ----------------------------
    top_avg_sequences = sorted(
        seq_stats.items(),
        key=lambda x: x[1]["avg_score"],
        reverse=True
    )[:10]

    print("\nTop 10 sequences by average score:")
    for (seq, method), s in top_avg_sequences:
        win_rate = s["wins"] / s["occurrences"]
        print(
            f"{seq} (method: {method}) -> "
            f"Avg score={s['avg_score']:.3f}, "
            f"Win/Loss rate={win_rate:.3f}, "
            f"Occurrences={s['occurrences']}"
        )

    # ----------------------------
    # Method-level stats
    # ----------------------------
    print("\nWin/Tie/Loss per sequence generation method:")
    for method, stats in method_stats.items():
        print(f"{method}: Wins={stats[0]}, Ties={stats[1]}, Losses={stats[2]}")

    # ----------------------------
    # Histogram
    # ----------------------------
    plt.figure(figsize=(8, 4))
    plt.hist(all_scores, bins=50)
    plt.title(f"{player_name} - Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")

    hist_path = os.path.join(results_dir, f"{player_name}_score_distribution.png")
    plt.savefig(hist_path)
    plt.close()

    print(f"Score distribution histogram saved to: {hist_path}")

    return seq_stats


# Run analysis
p1_stats = analyze_player_sequences(p1_sequences, "Player 1")
p2_stats = analyze_player_sequences(p2_sequences, "Player 2")
