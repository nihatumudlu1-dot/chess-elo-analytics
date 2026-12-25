import csv
from dataclasses import dataclass
from pathlib import Path
import matplotlib.pyplot as plt


@dataclass
class Match:
    date: str
    opponent: str
    opponent_rating: float
    result: float  # 1.0 = win, 0.5 = draw, 0.0 = loss


def expected_score(rating: float, opponent_rating: float) -> float:
    return 1.0 / (1.0 + 10.0 ** ((opponent_rating - rating) / 400.0))


def run_tracker(csv_path: str, initial_rating: float = 1800.0, k_factor: float = 24.0) -> list[float]:
    rating = initial_rating
    history = [rating]

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            match = Match(
                date=row["date"],
                opponent=row["opponent"],
                opponent_rating=float(row["opponent_rating"]),
                result=float(row["result"]),
            )
            exp = expected_score(rating, match.opponent_rating)
            rating = rating + k_factor * (match.result - exp)
            history.append(round(rating, 2))

    return history


def plot_history(history: list[float], output_path: str = "elo_progress.png") -> None:
    plt.figure(figsize=(8, 4.5))
    plt.plot(range(len(history)), history, marker="o")
    plt.title("Rating Progression")
    plt.xlabel("Match #")
    plt.ylabel("Rating")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


if __name__ == "__main__":
    sample = Path("data/matches.csv")
    history = run_tracker(str(sample))
    plot_history(history)
    print("Final rating:", history[-1])
    print("History:", history)
