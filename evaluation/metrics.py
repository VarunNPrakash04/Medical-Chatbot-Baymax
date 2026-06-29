from deepeval.models import OllamaModel
from deepeval.metrics import TurnRelevancyMetric

judge = OllamaModel(
    model="llama3.2",
    base_url="http://localhost:11434",
)

metrics = [
    TurnRelevancyMetric(
        model=judge,
        threshold=0.7,
    )
]