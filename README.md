## Results

FraudGuard ranks IEEE-CIS transactions by predicted fraud risk and sends
the top 500 to a review queue. I selected a depth-3 decision tree based on
how many fraud cases it caught within 500 reviews on the validation set.

| Metric | Validation | Later test period |
|---|---:|---:|
| Transactions reviewed | 500 | 500 |
| Fraud caught | 100 | 74 |
| False alerts | 400 | 426 |
| Precision | 20.0% | 14.8% |
| Recall | 3.29% | 2.40% |

The review queue stayed within budget in both periods. On the later data,
the same 500 reviews found 26 fewer fraud cases. The tree also assigned
identical scores to some transactions, so TransactionID was used to break
ties at the queue boundary.

The later test result is a follow-up evaluation because that period had
already been used to evaluate an earlier fixed-threshold policy.

## Setup

1. Create a Python environment and install the dependencies in `requirements.txt`.
2. Download the IEEE-CIS dataset and place the CSV files where the notebooks
   expect them.
3. Open `notebooks/02_preprocessing.ipynb` and run it through the model-saving
   and practice-batch export cells. These generate
   `notebooks/artifacts/fraudguard_v1.joblib` and `notebooks/practice_batch.csv`.
4. Run the batch-scoring command below from the project root.

## Run batch scoring

From the `FraudGuard` project folder, run this in PowerShell:

```powershell
.\.venv\Scripts\python.exe .\score_batch.py --model .\notebooks\artifacts\fraudguard_v1.joblib --input .\notebooks\practice_batch.csv --output .\review_queue.csv
```

The input CSV requires `TransactionID`, `TransactionAmt`, `ProductCD`, and
`card4`. The script loads the trained preprocessing pipeline and decision
tree, ranks transactions by fraud score, and exports up to 500 for review.
It breaks score ties by ascending `TransactionID`.

In the example run, the script scored 88,581 transactions and saved 500
reviews to `review_queue.csv`.

Verified that batch scoring reproduces the same 500-row review queue in a fresh Python environment installed from requirements.txt.
