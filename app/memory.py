 
class ConversationMemory:
    """
    Stores multi-turn conversation history for each conversation_id
    """

    def __init__(self):
         
        self.store = {}

    def add_message(self, conversation_id: str, role: str, content: str):
        if conversation_id not in self.store:
            self.store[conversation_id] = []

        self.store[conversation_id].append({
            "role": role,
            "content": content
        })

    def get_history(self, conversation_id: str):
        return self.store.get(conversation_id, [])

    def clear_conversation(self, conversation_id: str):
        if conversation_id in self.store:
            del self.store[conversation_id]
