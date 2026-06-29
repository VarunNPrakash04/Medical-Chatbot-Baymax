from deepeval.test_case import ConversationalTestCase


def print_summary(test_cases):
    print("\n" + "=" * 60)
    print("Evaluation Summary")
    print("=" * 60)

    print(f"Total Test Cases: {len(test_cases)}")

    for i, tc in enumerate(test_cases, start=1):
        print(f"\nConversation {i}")
        print("-" * 40)

        for turn in tc.turns:
            print(f"{turn.role.upper()}: {turn.content}")

    print("\n" + "=" * 60)