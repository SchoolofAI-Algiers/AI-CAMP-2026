#!/usr/bin/env python3
"""run three tf-idf and linearsvc baselines on the night watch request data

run python baselines/baseline.py --data data [--out submission.csv]
the random-split validation score is a quick check, not a leaderboard estimate
"""
import argparse
import re
from urllib.parse import unquote_plus

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

LABELS = [
    "benign", "sqli", "xss", "path_traversal", "cmd_injection", "log4shell", "recon",
]
IP = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
TS = re.compile(r"\[[^\]]+\]")


def normalize(request: str) -> str:
    """decode twice, lowercase, and mask ip addresses and timestamps"""
    text = unquote_plus(unquote_plus(request))
    return IP.sub("<ip>", TS.sub("<ts>", text)).lower()


def models():
    return {
        "a · word tf-idf (raw)": (
            make_pipeline(TfidfVectorizer(sublinear_tf=True), LinearSVC()),
            None,
        ),
        "b · char 2-5 tf-idf (raw)": (
            make_pipeline(
                TfidfVectorizer(
                    analyzer="char", ngram_range=(2, 5), sublinear_tf=True, min_df=2
                ),
                LinearSVC(),
            ),
            None,
        ),
        "c · char 2-5 tf-idf (decoded, ip/time masked)": (
            make_pipeline(
                TfidfVectorizer(
                    analyzer="char", ngram_range=(2, 5), sublinear_tf=True, min_df=2
                ),
                LinearSVC(),
            ),
            normalize,
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data")
    parser.add_argument("--out", default="submission.csv")
    args = parser.parse_args()

    train = pd.read_csv(f"{args.data}/train.csv")
    test = pd.read_csv(f"{args.data}/test.csv")
    if list(train.columns) != ["id", "request", "label"]:
        raise ValueError("train.csv must have exactly the columns id,request,label")
    if list(test.columns) != ["id", "request"]:
        raise ValueError("test.csv must have exactly the columns id,request")
    if train.id.duplicated().any() or test.id.duplicated().any():
        raise ValueError("duplicate ids detected")
    if set(train.label) != set(LABELS):
        raise ValueError("train.csv must contain all seven published labels")

    x_train, x_valid, y_train, y_valid = train_test_split(
        train["request"], train["label"], test_size=0.2, random_state=0,
        stratify=train["label"],
    )
    print(f"{'model':48s} {'val(random)':>11s}")
    submission = None
    for name, (model, prep) in models().items():
        transform = prep or (lambda value: value)
        model.fit(x_train.map(transform), y_train)
        prediction = model.predict(x_valid.map(transform))
        score = f1_score(
            y_valid, prediction, labels=LABELS, average="macro", zero_division=0
        )
        print(f"{name:48s} {score:11.4f}")

        model.fit(train["request"].map(transform), train["label"])
        prediction = model.predict(test["request"].map(transform))
        submission = test[["id"]].assign(label=prediction)

    submission.to_csv(args.out, index=False)
    print("wrote", args.out, "(model c)")


if __name__ == "__main__":
    main()
