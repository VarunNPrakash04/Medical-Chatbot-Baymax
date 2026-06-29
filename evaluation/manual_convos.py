from conversation_runner import run_conversation

manual_test_cases = [

    run_conversation([
        "Hello"
    ]),

    run_conversation([
        "I have had a fever for two days."
    ]),

    run_conversation([
        "I have a sore throat."
    ]),

    run_conversation([
        "I have cough with chest pain."
    ]),

    run_conversation([
        "I have severe headache with light sensitivity."
    ]),

    run_conversation([
        "I have increased thirst and frequent urination."
    ]),

    run_conversation([
        "I have wheezing and shortness of breath."
    ]),

    run_conversation([
        "I have chest pain radiating to my left arm."
    ]),

    run_conversation([
        "I have fever.",
        "Yes I'd like to book an appointment.",
        "John Doe | john@gmail.com | 2026-07-20"
    ]),

    run_conversation([
        "I have sore throat.",
        "Can I book an appointment?",
        "Jane Smith | jane@gmail.com | 2026-08-10"
    ]),

    run_conversation([
        "I have fever.",
        "It has lasted four days.",
        "Should I visit a doctor?"
    ]),

    run_conversation([
        "I have cough.",
        "Now I have chest pain."
    ]),

    run_conversation([
        "Tell me a joke."
    ]),

    run_conversation([
        "Who won yesterday's cricket match?"
    ])

]