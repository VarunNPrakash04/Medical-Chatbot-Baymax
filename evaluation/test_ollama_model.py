from ollama_model import OllamaModel

model = OllamaModel()

print("Model Name:", model.get_model_name())

response = model.generate(
    "Say hello in one sentence."
)

print(response)