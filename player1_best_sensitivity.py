import random
import numpy as np
import sequence_creation as sqc
from main import rps_n_rounds

seq1 = ['r', 'p', 's', 'r', 'p', 's', 'r', 'p', 's', 'r', 'p', 's', 'r', 'p', 's', 'r', 'p', 's',
        'r', 's', 'r', 's', 'r', 's', 'r', 's', 's', 's', 's', 's']

w2 = (0.2797832774702264, 0.4220982434088418, 0.29811847912093187)

seq_methods = [
    sqc.random_sequence,
    sqc.group_in_triplets_sequence,
    sqc.adaptive_choice_sequence,
    sqc.max_two_repeats_if_possible_sequence,
    sqc.cyclic_sequence
]


def swap_two_moves(seq: list):
    """Swap two random moves in the sequence"""
    seq_copy = seq.copy()
    a, b = random.sample(range(len(seq_copy)), 2)
    seq_copy[a], seq_copy[b] = seq_copy[b], seq_copy[a]
    return seq_copy


if __name__ == '__main__':
    num_simulations = 100000
    scores = []

    # Run simulations without progress output
    for i in range(num_simulations):
        modified_seq1 = swap_two_moves(seq1)
        s2_func = random.choice(seq_methods)
        seq2 = s2_func(w2, 30)
        score_p1 = rps_n_rounds(modified_seq1, seq2)
        scores.append(score_p1)

    # Convert to numpy array for calculations
    scores_array = np.array(scores)

    baseline_score = 2.2154  # avg score of the optimal sequence in the original simulations

    # Calculate statistics
    mean_score = np.mean(scores_array)
    std_dev = np.std(scores_array, ddof=1)
    median_score = np.median(scores_array)
    min_score = np.min(scores_array)
    max_score = np.max(scores_array)

    # Calculate comparison percentages
    worse_mask = scores_array < baseline_score
    equal_mask = np.abs(scores_array - baseline_score) < 0.5
    better_mask = scores_array > baseline_score

    worse_pct = np.sum(worse_mask) / num_simulations * 100
    equal_pct = np.sum(equal_mask) / num_simulations * 100
    better_pct = np.sum(better_mask) / num_simulations * 100

    # Calculate confidence interval
    z_score = 1.96  # 95% confidence
    margin_of_error = z_score * (std_dev / np.sqrt(num_simulations))
    ci_lower = mean_score - margin_of_error
    ci_upper = mean_score + margin_of_error

    # Calculate score difference and relative change
    score_diff = mean_score - baseline_score
    rel_change = (score_diff / baseline_score) * 100 if baseline_score != 0 else 0

    # Print results in the exact format requested
    print("\n" + "=" * 60)
    print("SIMULATION RESULTS")
    print("=" * 60)

    print(f"\nOriginal sequence baseline score: {baseline_score:.2f}")

    print(f"\nPercentage of times modified sequence scores LOWER than original: {worse_pct:.2f}%")
    print(f"Percentage of times modified sequence scores SIMILAR to original: {equal_pct:.2f}%")
    print(f"Percentage of times modified sequence scores HIGHER than original: {better_pct:.2f}%")

    print(f"\nMean score: {mean_score:.2f}")
    print(f"Standard deviation: {std_dev:.2f}")
    print(f"Median score: {median_score:.2f}")
    print(f"Minimum score: {int(min_score)}")
    print(f"Maximum score: {int(max_score)}")

    print(f"\n95% Confidence Interval for modified sequence score: [{ci_lower:.2f}, {ci_upper:.2f}]")

    print(f"\nScore difference from baseline: {score_diff:+.2f}")
    print(f"Relative change: {rel_change:+.2f}%")