from deepeval.models import OllamaModel

judge = OllamaModel(
    model="llama3.2",
    base_url="http://localhost:11434",
)

print(judge.generate("Say hello in one sentence."))