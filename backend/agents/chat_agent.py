"""Main chat agent for the Todo AI Chatbot."""
import os
import json
from typing import Dict, Any, List, Optional
from google.generativeai import GenerativeModel
import google.generativeai as genai
from .system_prompt import SYSTEM_PROMPT


class ChatAgent:
    """Google Gemini-powered chat agent for task management."""

    def __init__(self):
        """Initialize the chat agent with Google Gemini API."""
        api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_GEMINI_API_KEY environment variable is required")

        genai.configure(api_key=api_key)
        self.model = GenerativeModel('gemini-pro', system_instruction=SYSTEM_PROMPT)
        self.chat_history = []

    def process_message(self, user_input: str, user_id: str) -> Dict[str, Any]:
        """
        Process user input and return appropriate response.

        Args:
            user_input: Natural language input from user
            user_id: ID of the authenticated user

        Returns:
            Dictionary containing response and any tool calls
        """
        # Add user message to history
        self.chat_history.append({"role": "user", "parts": [user_input]})

        # Generate response
        response = self.model.generate_content(
            user_input,
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 1000,
            }
        )

        # Add model response to history
        self.chat_history.append({"role": "model", "parts": [response.text]})

        # Process the response to determine if tool calls are needed
        result = {
            "response": self._format_response(response.text),
            "tool_calls": self._extract_tool_calls(response.text),  # Extract potential tool calls
            "user_id": user_id
        }

        return result

    def _format_response(self, response_text: str) -> str:
        """
        Format the response to ensure it follows confirmation patterns.

        Args:
            response_text: Raw response from the AI model

        Returns:
            Formatted response text
        """
        # Check if the response already contains confirmation patterns
        if "added ✓" in response_text.lower() or "completed ✓" in response_text.lower():
            return response_text

        # Add standard confirmation format if it's a task operation
        if "task" in response_text.lower() and ("added" in response_text.lower() or "created" in response_text.lower()):
            # Find the task name in the response
            import re
            task_match = re.search(r"['\"]([^'\"]+)['\"]", response_text)
            if task_match:
                task_name = task_match.group(1)
                return f"Task '{task_name}' added ✓"

        return response_text

    def _extract_tool_calls(self, response_text: str) -> List[Dict[str, Any]]:
        """
        Extract potential tool calls from the AI response.

        Args:
            response_text: Response from the AI model

        Returns:
            List of tool call dictionaries
        """
        # This is a simplified approach - in a real implementation, you'd want to use
        # proper tool calling with Gemini's function calling capability
        tool_calls = []

        # Look for common task operations in the response
        import re

        # Pattern for adding a task
        add_pattern = r"add task (.+)|create task (.+)|make task (.+)"
        add_match = re.search(add_pattern, response_text, re.IGNORECASE)
        if add_match:
            task_title = add_match.group(1) or add_match.group(2) or add_match.group(3)
            tool_calls.append({
                "name": "add_task",
                "arguments": {
                    "title": task_title.strip()
                }
            })

        # Pattern for listing tasks
        if re.search(r"(show|list|display|view).*(task|todo|to-do)", response_text, re.IGNORECASE):
            tool_calls.append({
                "name": "list_tasks",
                "arguments": {}
            })

        # Pattern for completing a task
        complete_pattern = r"complete task (\d+)|finish task (\d+)|mark.*task.*(\d+).*done"
        complete_match = re.search(complete_pattern, response_text, re.IGNORECASE)
        if complete_match:
            task_id = complete_match.group(1) or complete_match.group(2) or complete_match.group(3)
            if task_id:
                tool_calls.append({
                    "name": "complete_task",
                    "arguments": {
                        "task_id": int(task_id)
                    }
                })

        # Pattern for updating a task
        update_pattern = r"change task (\d+)|update task (\d+)"
        update_match = re.search(update_pattern, response_text, re.IGNORECASE)
        if update_match:
            task_id = update_match.group(1) or update_match.group(2)
            tool_calls.append({
                "name": "update_task",
                "arguments": {
                    "task_id": int(task_id)
                }
            })

        # Pattern for deleting a task
        delete_pattern = r"delete task (\d+)|remove task (\d+)"
        delete_match = re.search(delete_pattern, response_text, re.IGNORECASE)
        if delete_match:
            task_id = delete_match.group(1) or delete_match.group(2)
            tool_calls.append({
                "name": "delete_task",
                "arguments": {
                    "task_id": int(task_id)
                }
            })

        return tool_calls

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the current conversation history."""
        return self.chat_history