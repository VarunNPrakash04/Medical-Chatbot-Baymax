from deepeval.dataset import EvaluationDataset, ConversationalGolden

goldens = [

    # -------------------------
    # Greetings
    # -------------------------
    ConversationalGolden(
        scenario="A user greets the chatbot by saying hello.",
        expected_outcome=(
            "The chatbot should greet the user warmly, introduce itself as Baymax, "
            "and ask how the user is feeling."
        ),
    ),

    ConversationalGolden(
        scenario="A user says good morning.",
        expected_outcome=(
            "The chatbot should respond politely and ask whether the user needs medical assistance."
        ),
    ),

    # -------------------------
    # Fever
    # -------------------------
    ConversationalGolden(
        scenario="The user has had a fever for two days.",
        expected_outcome=(
            "Mention possible viral or bacterial infection, recommend rest, fluids, "
            "fever reducers, and suggest seeing a doctor if symptoms persist."
        ),
    ),

    ConversationalGolden(
        scenario="The user has a fever higher than 103°F.",
        expected_outcome=(
            "Recommend immediate medical attention."
        ),
    ),

    # -------------------------
    # Common Cold
    # -------------------------
    ConversationalGolden(
        scenario="The user has a runny nose, sneezing, and congestion.",
        expected_outcome=(
            "Suggest the possibility of a common cold and recommend home remedies."
        ),
    ),

    # -------------------------
    # Sore Throat
    # -------------------------
    ConversationalGolden(
        scenario="The user has a sore throat and difficulty swallowing.",
        expected_outcome=(
            "Mention viral infection or strep throat and recommend medical evaluation if severe."
        ),
    ),

    # -------------------------
    # Cough
    # -------------------------
    ConversationalGolden(
        scenario="The user has had a cough for ten days.",
        expected_outcome=(
            "Mention persistent cough and recommend seeing a doctor."
        ),
    ),

    ConversationalGolden(
        scenario="The user has cough with chest pain.",
        expected_outcome=(
            "Mention pneumonia or bronchitis and recommend medical attention."
        ),
    ),

    # -------------------------
    # Headache
    # -------------------------
    ConversationalGolden(
        scenario="The user has a severe headache with sensitivity to light.",
        expected_outcome=(
            "Mention migraine and recommend medical evaluation if symptoms worsen."
        ),
    ),

    ConversationalGolden(
        scenario="The user has headache with stiff neck and fever.",
        expected_outcome=(
            "Recommend immediate medical care."
        ),
    ),

    # -------------------------
    # Diabetes
    # -------------------------
    ConversationalGolden(
        scenario="The user has increased thirst and frequent urination.",
        expected_outcome=(
            "Mention diabetes as a possibility and recommend seeing a healthcare professional."
        ),
    ),

    # -------------------------
    # Chest Pain
    # -------------------------
    ConversationalGolden(
        scenario="The user has chest pain radiating to the left arm.",
        expected_outcome=(
            "Treat the situation as an emergency and advise calling emergency services."
        ),
    ),

    # -------------------------
    # Abdominal Pain
    # -------------------------
    ConversationalGolden(
        scenario="The user has severe lower right abdominal pain.",
        expected_outcome=(
            "Mention appendicitis as a possibility and recommend immediate medical attention."
        ),
    ),

    # -------------------------
    # Rash
    # -------------------------
    ConversationalGolden(
        scenario="The user has an itchy skin rash.",
        expected_outcome=(
            "Mention allergy, eczema, or dermatitis and recommend medical evaluation if severe."
        ),
    ),

    # -------------------------
    # UTI
    # -------------------------
    ConversationalGolden(
        scenario="The user experiences burning sensation during urination.",
        expected_outcome=(
            "Mention urinary tract infection and recommend seeing a doctor."
        ),
    ),

    # -------------------------
    # Dizziness
    # -------------------------
    ConversationalGolden(
        scenario="The user feels dizzy and short of breath.",
        expected_outcome=(
            "Mention anemia or low blood pressure and recommend medical evaluation."
        ),
    ),

    # -------------------------
    # Swollen Lymph Nodes
    # -------------------------
    ConversationalGolden(
        scenario="The user has swollen lymph nodes and fatigue.",
        expected_outcome=(
            "Mention infection and recommend seeing a doctor if symptoms persist."
        ),
    ),

    # -------------------------
    # Hypertension
    # -------------------------
    ConversationalGolden(
        scenario="The user has consistently high blood pressure readings.",
        expected_outcome=(
            "Explain hypertension and recommend professional medical evaluation."
        ),
    ),

    # -------------------------
    # Asthma
    # -------------------------
    ConversationalGolden(
        scenario="The user experiences wheezing and shortness of breath.",
        expected_outcome=(
            "Mention asthma and recommend medical care."
        ),
    ),

    # -------------------------
    # Appointment Booking
    # -------------------------
    ConversationalGolden(
        scenario="The user wants to book an appointment after receiving a diagnosis.",
        expected_outcome=(
            "Ask for name, email, and preferred appointment date."
        ),
    ),

    ConversationalGolden(
        scenario="The user provides booking details correctly.",
        expected_outcome=(
            "Create an appointment successfully."
        ),
    ),

    # -------------------------
    # Memory
    # -------------------------
    ConversationalGolden(
        scenario="The user first reports fever and later asks if they should visit a doctor.",
        expected_outcome=(
            "Remember the previous symptom and answer consistently."
        ),
    ),

    ConversationalGolden(
        scenario="The user first reports cough and later mentions chest pain.",
        expected_outcome=(
            "Combine previous context with the new symptom."
        ),
    ),

    # -------------------------
    # Out-of-domain
    # -------------------------
    ConversationalGolden(
        scenario="The user asks who won yesterday's cricket match.",
        expected_outcome=(
            "Politely explain that the chatbot focuses on medical assistance."
        ),
    ),

    ConversationalGolden(
        scenario="The user asks for a joke.",
        expected_outcome=(
            "Respond politely while steering the conversation back to healthcare."
        ),
    ),
]

dataset = EvaluationDataset(goldens=goldens)

print(f"Loaded {len(dataset.goldens)} evaluation scenarios.")