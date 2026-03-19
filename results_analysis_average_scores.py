import os
import pickle as pkl
import numpy as np
import matplotlib.pyplot as plt

# Path to the folder containing results
results_dir = os.path.join("results", "Results-expected-scores1-random-seq")

# List all .pkl files in that folder (there may exist files of other type inside this dir)
pkl_files = [f for f in os.listdir(results_dir) if f.endswith(".pkl")]

# Dictionary to hold all results, keyed by filename
all_results = {}

# Load each pickle file
for file_name in pkl_files:
    file_path = os.path.join(results_dir, file_name)
    with open(file_path, "rb") as f:
        all_results[file_name] = pkl.load(f)


# Flatten all scores across sequences
def flatten_scores(results_dict):
    return np.array([
        score
        for seq_scores in results_dict.values()  # iterate over each sequence
        for score in seq_scores  # iterate over all scores of that sequence
    ])


# Calculate win / tie / loss percentages
def calculate_win_tie_percentages(scores):
    if scores.size == 0:
        return 0, 0, 0, 0, 0

    wins = np.sum(scores > 0)
    ties = np.sum(scores == 0)
    losses = np.sum(scores < 0)
    total = len(scores)

    win_pct = (wins / total) * 100
    tie_pct = (ties / total) * 100
    loss_pct = (losses / total) * 100

    return wins, ties, losses, win_pct, tie_pct


# Overall statistics across all methods of weight vector creation
all_scores = np.array([
    score
    for wvcm_results in all_results.values()  # iterate over each weight vector method
    for seq_scores in wvcm_results.values()  # iterate over each sequence
    for score in seq_scores
])

# Calculate outlier percentage with thresholds -9, 9
overall_outlier_mask = (all_scores <= -9) | (all_scores >= 9)
overall_outlier_count = np.sum(overall_outlier_mask)
overall_outlier_pct = (overall_outlier_count / len(all_scores)) * 100 if len(all_scores) > 0 else 0

# Also count the number of wins and losses when achieving an outlier score
extreme_wins = np.sum(all_scores >= 9)
extreme_losses = np.sum(all_scores <= -9)

overall_avg = np.mean(all_scores) if all_scores.size else 0
overall_std = np.std(all_scores, ddof=1) if all_scores.size > 1 else 0
interval_90 = np.percentile(all_scores, [5, 95]) if all_scores.size else (0, 0)
interval_90 = [int(round(x)) for x in interval_90]

# Calculate overall win/tie percentages
overall_wins, overall_ties, overall_losses, overall_win_pct, overall_tie_pct = calculate_win_tie_percentages(all_scores)

print("=== Overall statistics across all WVCM ===")
print(f"Total games analyzed: {len(all_scores):,}")
print(f"Wins: {overall_wins:,} ({overall_win_pct:.2f}%)")
print(f"Ties: {overall_ties:,} ({overall_tie_pct:.2f}%)")
print(f"Losses: {overall_losses:,} ({100 - overall_win_pct - overall_tie_pct:.2f}%)")
print(f"Average score: {overall_avg:.3f}")
print(f"Standard deviation: {overall_std:.3f}")
print(f"90% interval of scores: {interval_90[0]} to {interval_90[1]}")
print(f"Scores outside (-9,9): {overall_outlier_count:,} games ({overall_outlier_pct:.2f}%)")
print(f"  → Extreme wins (score≥9): {extreme_wins:,}")
print(f"  → Extreme losses (score≤-9): {extreme_losses:,}")

print("\n" + "-" * 60 + "\n")

# Statistics for each weight vector creation method separately
for file_name, results_dict in all_results.items():
    scores = flatten_scores(results_dict)

    # Calculate outlier percentage for this method of creating the weight vector
    outlier_mask = (scores <= -9) | (scores >= 9)
    outlier_count = np.sum(outlier_mask)
    outlier_pct = (outlier_count / len(scores)) * 100 if len(scores) > 0 else 0
    extreme_wins_wvcm = np.sum(scores >= 9)
    extreme_losses_wvcm = np.sum(scores <= -9)

    avg_score = np.mean(scores) if scores.size else 0
    std_score = np.std(scores, ddof=1) if scores.size > 1 else 0
    interval_90_wvcm = np.percentile(scores, [5, 95]) if scores.size else (0, 0)
    interval_90_wvcm = [int(round(x)) for x in interval_90_wvcm]

    # Calculate win/tie percentages for this WVCM
    wins, ties, losses, win_pct, tie_pct = calculate_win_tie_percentages(scores)

    # Extract weight vector method name from filename
    wvcm_name = file_name.replace("Player1_random_seq_with_", "").replace("_results.pkl", "")

    print(f"=== Statistics for {wvcm_name} ===")
    print(f"Total games: {len(scores):,}")
    print(f"Wins: {wins:,} ({win_pct:.2f}%)")
    print(f"Ties: {ties:,} ({tie_pct:.2f}%)")
    print(f"Losses: {losses:,} ({100 - win_pct - tie_pct:.2f}%)")
    print(f"Average score: {avg_score:.3f}")
    print(f"Standard deviation: {std_score:.3f}")
    print(f"90% interval of scores: {interval_90_wvcm[0]} to {interval_90_wvcm[1]}")
    print(f"Scores outside (-9,9): {outlier_count:,} games ({outlier_pct:.2f}%)")
    print(f"  → Extreme wins (score≥9): {extreme_wins_wvcm:,}")
    print(f"  → Extreme losses (score≤-9): {extreme_losses_wvcm:,}")
    print("\n" + "-" * 60 + "\n")

# Create and save individual histograms in "results" folder
print("\n" + "=" * 80)
print("CREATING AND SAVING INDIVIDUAL HISTOGRAMS...")
print("=" * 80)

# Define bins for all histograms (25 bins from -12.5 to 12.5)
bins = np.arange(-12.5, 13.5, 1)

# 1. Save Overall histogram
print(f"\nSaving overall histogram...")
plt.figure(figsize=(10, 6))
plt.hist(all_scores, bins=bins, edgecolor='black', alpha=0.7, color='steelblue')
plt.title(
    f'Overall Score Distribution\n(N = {len(all_scores):,}, Mean = {overall_avg:.2f}, Outliers = {overall_outlier_pct:.1f}%)',
    fontsize=14)
plt.xlabel('Score', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.xticks(np.arange(-12, 13, 1))
plt.grid(True, alpha=0.3)
plt.xlim(-13, 13)
plt.tight_layout()

# Save in results folder
overall_path = os.path.join(results_dir, "overall_histogram.png")
plt.savefig(overall_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"  Saved: {overall_path}")

# 2. Save individual WVCM histograms
for file_name, results_dict in all_results.items():
    scores = flatten_scores(results_dict)
    wvcm_name = file_name.replace("Player1_random_seq_with_", "").replace("_results.pkl", "")

    print(f"\nSaving histogram for {wvcm_name}...")

    # Calculate stats for this WVCM
    avg = np.mean(scores) if scores.size > 0 else 0
    outlier_mask = (scores <= -9) | (scores >= 9)
    outlier_pct = (np.sum(outlier_mask) / len(scores)) * 100 if len(scores) > 0 else 0

    # Create and save histogram
    plt.figure(figsize=(10, 6))
    plt.hist(scores, bins=bins, edgecolor='black', alpha=0.7, color='skyblue')
    plt.title(f'{wvcm_name} Score Distribution\n(N = {len(scores):,}, Mean = {avg:.2f}, Outliers = {outlier_pct:.1f}%)',
              fontsize=14)
    plt.xlabel('Score', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.xticks(np.arange(-12, 13, 1))
    plt.grid(True, alpha=0.3)
    plt.xlim(-13, 13)
    plt.tight_layout()

    # Save in results folder
    hist_path = os.path.join(results_dir, f"{wvcm_name}_histogram.png")
    plt.savefig(hist_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {hist_path}")

# Show the combined figure for quick viewing
print("\n" + "=" * 80)
print("DISPLAYING COMBINED VIEW (not saved)...")
print("=" * 80)

# Create a figure with 7 subplots for display only
fig, axes = plt.subplots(2, 4, figsize=(16, 8))
fig.suptitle('Score Distributions for Player 1 with Random Sequences', fontsize=16, y=1.02)

# Flatten axes for easier iteration
axes_flat = axes.flatten()

# 1. Overall histogram in combined view
ax = axes_flat[0]
ax.hist(all_scores, bins=bins, edgecolor='black', alpha=0.7, color='steelblue')
ax.set_title('Overall', fontsize=12, fontweight='bold')
ax.set_xlabel('Score')
ax.set_ylabel('Frequency')
ax.set_xticks(np.arange(-12, 13, 2))
ax.grid(True, alpha=0.3)
ax.set_xlim(-13, 13)

# Add text with key stats
stats_text = f'N = {len(all_scores):,}\nMean = {overall_avg:.2f}\nOutliers = {overall_outlier_pct:.1f}%'
ax.text(0.05, 0.95, stats_text, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

# 2. Individual WVCM histograms in combined view
for idx, (file_name, results_dict) in enumerate(all_results.items(), 1):
    if idx >= 7:  # We only have 7 spots (0-6), skip if more
        break

    scores = flatten_scores(results_dict)
    wvcm_name = file_name.replace("Player1_random_seq_with_", "").replace("_results.pkl", "")

    ax = axes_flat[idx]
    ax.hist(scores, bins=bins, edgecolor='black', alpha=0.7, color='skyblue')

    # Calculate stats for this WVCM
    avg = np.mean(scores) if scores.size > 0 else 0
    outlier_mask = (scores <= -9) | (scores >= 9)
    outlier_pct = (np.sum(outlier_mask) / len(scores)) * 100 if len(scores) > 0 else 0

    ax.set_title(wvcm_name, fontsize=12, fontweight='bold')
    ax.set_xlabel('Score')
    ax.set_ylabel('Frequency')
    ax.set_xticks(np.arange(-12, 13, 2))
    ax.grid(True, alpha=0.3)
    ax.set_xlim(-13, 13)

    # Add text with key stats
    stats_text = f'N = {len(scores):,}\nMean = {avg:.2f}\nOutliers = {outlier_pct:.1f}%'
    ax.text(0.05, 0.95, stats_text, transform=ax.transAxes, fontsize=9,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

# Hide the empty subplot (8th position if we have exactly 7 plots)
if len(all_results) + 1 == 7:
    axes_flat[7].set_visible(False)

plt.tight_layout()
plt.show()

print("\n" + "=" * 80)
print("ALL HISTOGRAMS SAVED SUCCESSFULLY IN RESULTS FOLDER!")
print("=" * 80)