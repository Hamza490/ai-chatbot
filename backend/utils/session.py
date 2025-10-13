session_state = {"phase": "rapport_and_context", "history": []}

def get_session():
    return session_state

def update_session(new_state):
    global session_state
    session_state = new_state
