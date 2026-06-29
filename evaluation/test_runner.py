from manual_convos import manual_test_cases

print(f"Generated {len(manual_test_cases)} conversations.\n")

for i, tc in enumerate(manual_test_cases, start=1):
    print("=" * 60)
    print(f"Conversation {i}")
    print("=" * 60)

    for turn in tc.turns:
        print(f"{turn.role.upper()}: {turn.content}")

    print()