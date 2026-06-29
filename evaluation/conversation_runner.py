import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from deepeval.test_case import ConversationalTestCase, Turn

from main import (
    MedicalChatbot,
    MODEL,
    SYSTEM_PROMPT,
)

# ----------------------------------------------------
# Initialize Baymax
# ----------------------------------------------------

chatbot = MedicalChatbot(
    model=MODEL,
    system_prompt=SYSTEM_PROMPT
)

chatbot.index_knowledge("medical_knowledge.txt")


def run_conversation(user_messages):
    """
    Runs a conversation through your chatbot
    and returns a ConversationalTestCase.
    """

    session_id = str(uuid.uuid4())

    turns = []

    for message in user_messages:

        # User turn
        turns.append(
            Turn(
                role="user",
                content=message
            )
        )

        # Baymax reply
        response = chatbot.chat(
            session_id=session_id,
            user_input=message
        )

        turns.append(
            Turn(
                role="assistant",
                content=response
            )
        )

    return ConversationalTestCase(
        turns=turns
    )