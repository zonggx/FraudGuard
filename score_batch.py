import argparse

import joblib
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description="Build a FraudGuard review queue.")
    parser.add_argument("--model", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    artifact = joblib.load(args.model)
    features = artifact["features"]

    transactions = pd.read_csv(args.input)
    transactions["fraud_score"] = artifact["model"].predict_proba(
        transactions[features]
    )[:, 1]

    review_queue = (
        transactions.sort_values(
            ["fraud_score", "TransactionID"],
            ascending=[False, True],
        )
        .head(artifact["review_limit"])
    )

    review_queue[["TransactionID", "fraud_score"]].to_csv(args.output, index=False)
    print(f"Scored {len(transactions):,} transactions.")
    print(f"Saved {len(review_queue):,} reviews to {args.output}.")


if __name__ == "__main__":
    main()