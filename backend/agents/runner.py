"""Agent runner for the Todo AI Chatbot."""

from typing import Dict, Any
from .chat_agent import ChatAgent


class AgentRunner:
    """Runs the AI agent and manages its execution."""

    def __init__(self):
        """Initialize the agent runner."""
        self.agent = ChatAgent()

    def run_agent(self, user_input: str, user_id: str) -> Dict[str, Any]:
        """
        Run the agent with the given input.

        Args:
            user_input: Natural language input from user
            user_id: ID of the authenticated user

        Returns:
            Dictionary containing the agent's response and any actions to take
        """
        try:
            result = self.agent.process_message(user_input, user_id)
            return result
        except Exception as e:
            # Return an error response
            return {
                "response": f"I'm sorry, I encountered an error: {str(e)}",
                "error": str(e),
                "user_id": user_id
            }

    def get_agent_history(self) -> Dict[str, Any]:
        """Get the current conversation history."""
        return {
            "history": self.agent.get_conversation_history()
        }