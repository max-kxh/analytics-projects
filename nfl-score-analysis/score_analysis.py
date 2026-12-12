"""Describe score margins in a synthetic American-football dataset."""
import argparse
from pathlib import Path

import pandas as pd


def clean_games(raw):
    required = ["game_id", "home_score", "away_score"]
    if not set(required).issubset(raw.columns):
        raise ValueError(f"Expected columns: {', '.join(required)}")
    games = raw[required].copy()
    games["game_id"] = games["game_id"].astype("string").str.strip()
    for column in required[1:]:
        scores = pd.to_numeric(games[column], errors="coerce")
        games[column] = scores.where(scores.between(0, 199) & scores.mod(1).eq(0))
    games = games.dropna(subset=required)
    games = games.loc[games["game_id"].ne("")].drop_duplicates()
    if games["game_id"].duplicated().any():
        raise ValueError("Conflicting scores for at least one game ID.")
    if games.empty:
        raise ValueError("No valid games.")
    return games.assign(margin=(games.home_score - games.away_score).astype(int))


def summarize(games):
    margin = games["margin"]
    home_wins, away_wins = int(margin.gt(0).sum()), int(margin.lt(0).sum())
    decisive = home_wins + away_wins
    return {
        "Games": len(games),
        "Home wins": home_wins,
        "Away wins": away_wins,
        "Ties": int(margin.eq(0).sum()),
        "Home win share (non-ties)": f"{home_wins / decisive:.1%}" if decisive else "n/a",
        "Mean home margin": f"{margin.mean():+.1f} pts",
        "Games decided by 1–8 points": int(margin.abs().between(1, 8).sum()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("synthetic_games.csv"))
    args = parser.parse_args()
    for label, value in summarize(clean_games(pd.read_csv(args.csv))).items():
        print(f"{label}: {value}")
