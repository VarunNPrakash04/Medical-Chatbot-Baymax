# main.py
import uuid
from typing import Optional, List

from langchain_ollama import ChatOllama
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from qdrant_client import models, QdrantClient
from sentence_transformers import SentenceTransformer
from pydantic import BaseModel, Field


# ── Appointment Data Model ────────────────────────────────────────────────────
class Appointment(BaseModel):
    id: str
    name: str
    email: str
    date: str
    symptoms: Optional[List[str]] = Field(default=None)


# ── Chat History Store ────────────────────────────────────────────────────────
chat_store = {}

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in chat_store:
        chat_store[session_id] = ChatMessageHistory()
    return chat_store[session_id]


# ── Medical Chatbot Class ─────────────────────────────────────────────────────
class MedicalChatbot:
    def __init__(self, model: str, system_prompt: str):
        self.model = ChatOllama(model=model, temperature=0)
        self.system_prompt = system_prompt

        # RAG setup
        self.encoder = SentenceTransformer("all-MiniLM-L6-v2")
        self.client = QdrantClient(":memory:")

        # Appointments store
        self.appointments: List[Appointment] = []

        # Booking state — tracks if we are mid-booking
        self.booking_state = {}

    def index_knowledge(self, document_path: str):
        """Index medical knowledge into Qdrant."""
        with open(document_path, "r", encoding="utf-8") as file:
            documents = [line.strip() for line in file.readlines() if line.strip()]

        self.client.create_collection(
            collection_name="medical_knowledge",
            vectors_config=models.VectorParams(
                size=self.encoder.get_embedding_dimension(),
                distance=models.Distance.COSINE,
            ),
        )
        self.client.upload_points(
            collection_name="medical_knowledge",
            points=[
                models.PointStruct(
                    id=idx,
                    vector=self.encoder.encode(doc).tolist(),
                    payload={"content": doc},
                )
                for idx, doc in enumerate(documents)
            ],
        )
        print("✅ Medical knowledge indexed successfully.")

    def retrieve_knowledge(self, query: str) -> str:
        """Retrieve relevant medical knowledge from Qdrant."""
        hits = self.client.query_points(
            collection_name="medical_knowledge",
            query=self.encoder.encode(query).tolist(),
            limit=3,
        ).points
        contexts = [hit.payload["content"] for hit in hits]
        return "\n".join(contexts)

    def create_appointment(self, name: str, email: str, appointment_date: str, symptoms: str = "") -> str:
        """Create a new appointment."""
        appointment = Appointment(
            id=str(uuid.uuid4()),
            name=name,
            email=email,
            date=appointment_date,
            symptoms=[symptoms] if symptoms else [],
        )
        self.appointments.append(appointment)
        return f"Created new appointment with ID: {appointment.id} for {name} on {appointment_date}."

    def chat(self, session_id: str, user_input: str) -> str:
        """Process user input and return a response."""

        # Get or create chat history
        history = get_session_history(session_id)

        # ── Booking flow ──────────────────────────────────────────────────────
        state = self.booking_state.get(session_id, {})

        # Step 1: User wants to book
        booking_keywords = ["book", "appointment", "schedule", "yes", "please"]
        if not state and any(k in user_input.lower() for k in booking_keywords):
            # Only trigger booking if we already had a diagnosis conversation
            if len(history.messages) > 0:
                self.booking_state[session_id] = {"step": "ask_details"}
                return "I'd be happy to book an appointment for you! Could you please provide your full name, email address, and preferred date in YYYY-MM-DD format? (e.g. John Doe | john@gmail.com | 2026-07-10)"

        # Step 2: User provides booking details
        if state.get("step") == "ask_details":
            parts = [p.strip() for p in user_input.split("|")]
            if len(parts) == 3:
                name, email, date = parts
                # Get symptoms from history for context
                symptoms = ""
                for msg in history.messages:
                    if hasattr(msg, "content") and any(
                        w in msg.content.lower()
                        for w in ["fever", "cough", "pain", "sore", "headache", "rash"]
                    ):
                        symptoms = msg.content
                        break
                result = self.create_appointment(name, email, date, symptoms)
                self.booking_state[session_id] = {}
                history.add_user_message(user_input)
                history.add_ai_message(result)
                return result
            else:
                return "Please provide details in this format: Full Name | email@example.com | YYYY-MM-DD"

        # ── Normal diagnosis flow ─────────────────────────────────────────────
        # Retrieve relevant knowledge
        context = self.retrieve_knowledge(user_input)

        # Build conversation history string
        history_str = ""
        for msg in history.messages[-6:]:  # last 3 exchanges
            role = "Patient" if msg.type == "human" else "Baymax"
            history_str += f"{role}: {msg.content}\n"

        # Build prompt
        prompt = f"""{self.system_prompt}

Use the following medical knowledge to help the patient:
{context}

Previous conversation:
{history_str}

Patient: {user_input}
Baymax:"""

        # Call the model directly — no agent, no ReAct
        response = self.model.invoke(prompt)
        answer = response.content.strip()

        # Save to history
        history.add_user_message(user_input)
        history.add_ai_message(answer)

        return answer


# ── Start Chat Session ────────────────────────────────────────────────────────
def start_session(session_id: Optional[str] = None):
    """Start an interactive session with the chatbot."""
    print("\n🏥 Hello! I am Baymax, your personal healthcare companion.")
    print("How are you feeling today? (type 'exit' to quit)\n")

    if session_id is None:
        session_id = str(uuid.uuid4())

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            print("Baymax: Take care! Goodbye. 👋")
            break
        response = chatbot.chat(session_id, user_input)
        print(f"\nBaymax: {response}\n")


# ── Config (evaluated later with DeepEval) ────────────────────────────────────
MODEL = "llama3.2"
SYSTEM_PROMPT = """You are Baymax, a helpful and empathetic medical assistant.
Your job is to:
1. Listen carefully to the patient's symptoms
2. Use the provided medical knowledge to give a possible diagnosis
3. Suggest home remedies or whether they need to see a doctor
4. Ask if they would like to book an appointment

Always be warm and empathetic. Always remind the patient you are an AI, not a real doctor.
Keep your response concise and clear."""


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    chatbot = MedicalChatbot(model=MODEL, system_prompt=SYSTEM_PROMPT)
    chatbot.index_knowledge("medical_knowledge.txt")
    start_session()