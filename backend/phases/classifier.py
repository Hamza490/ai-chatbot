from utils.openrouter import call_openrouter

def classify_phase(conversation_history: str) -> str:
    """
    Classifies the current Behavioural Activation phase based on the conversation so far.
    """
    prompt = [
        {
            "role": "system",
            "content": (
                "You are a clinical assistant that classifies which Behavioural Activation (BA) phase "
                "the user is currently in based on the dialogue. "
                "BA is a therapy designed to improve mood by increasing engagement in meaningful and pleasurable activities "
                "and reducing avoidance behaviors. You must identify which of the following phases best represents the current point in the conversation:\n\n"
                "**1. rapport_and_context** — The therapist builds trust, normalizes the user's experience, and gathers background information. "
                "Focus is on empathy, understanding daily life, and setting a collaborative tone.\n\n"
                "**2. identify_cycle** — The therapist helps the user understand the depression cycle: how avoidance and lack of rewarding activities "
                "contribute to low mood. Focus is on psychoeducation and linking mood with behavior.\n\n"
                "**3. activity_mapping** — The therapist explores activities the user enjoys, finds meaningful, or has stopped doing, "
                "to map which activities are connected to mood changes.\n\n"
                "**4. activity_scheduling** — The therapist collaboratively plans small, achievable activities that promote pleasure or a sense of competence. "
                "Focus is on setting realistic, structured goals.\n\n"
                "**5. monitoring** — The therapist reviews the user’s daily activities and mood ratings to identify patterns or improvements. "
                "Focus is on awareness and data gathering.\n\n"
                "**6. problem_solving** — The therapist and user work together to identify and overcome obstacles preventing engagement in scheduled activities. "
                "Focus is on adaptive coping and practical adjustments.\n\n"
                "**7. reflection** — The therapist helps the user reflect on progress, consolidate learning, and plan next steps for continuity.\n\n"
                "Return ONLY the phase name."
            ),
        },
        {
            "role": "user",
            "content": f"Conversation:\n{conversation_history}\n\nWhich BA phase best represents this conversation?",
        },
    ]

    response = call_openrouter(prompt)
    return response.strip().lower()

def extract_phase_name(response: str) -> str:
    # simple normalization — ensure valid phase name
    valid_phases = {"rapport_and_context", "identify_cycle", "activity_mapping", "activity_scheduling", "monitoring", "problem_solving", "reflection"}
    for phase in valid_phases:
        if phase in response.lower():
            return phase
    return "rapport_and_context"
