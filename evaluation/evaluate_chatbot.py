from deepeval import evaluate

from manual_convos import manual_test_cases
from metrics import metrics
from utils import print_summary

print_summary(manual_test_cases)

print("\nRunning Evaluation...\n")

evaluate(
    test_cases=manual_test_cases[:3],
    metrics=metrics,
    hyperparameters={
        "Model": "llama3.2",
        "Embedding": "MiniLM-L6-v2",
        "VectorDB": "Qdrant",
        "Framework": "LangChain",
    }
)