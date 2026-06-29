from simulator import simulator
from dataset import dataset

print(f"Loaded {len(dataset.goldens)} goldens")

try:
    test_cases = simulator.simulate(
        goldens=dataset.goldens[:2]
    )

    print("Simulation successful!")
    print(test_cases)

except Exception as e:
    print("Simulation failed:")
    print(type(e).__name__)
    print(e)