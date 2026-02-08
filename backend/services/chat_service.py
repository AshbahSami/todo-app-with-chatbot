"""Service layer for handling chat operations and tool integration."""
from typing import Dict, Any, List
from sqlmodel import Session
from mcp.tools import (
    add_task, list_tasks, complete_task, update_task, delete_task,
    handle_ambiguous_task_reference, validate_message_payload
)
from agents.runner import AgentRunner


class ChatService:
    """Service to coordinate between the AI agent and MCP tools."""

    def __init__(self):
        """Initialize the chat service."""
        self.agent_runner = AgentRunner()

    def process_user_message(self, session: Session, user_id: str, message: str) -> Dict[str, Any]:
        """
        Process a user message through the AI agent and execute any required tools.

        Args:
            session: Database session
            user_id: ID of the authenticated user
            message: User's message

        Returns:
            Dictionary containing the response and any actions taken
        """
        # Validate message payload
        validate_message_payload(message)

        # Run the message through the AI agent
        agent_result = self.agent_runner.run_agent(message, user_id)

        # Check if the agent identified any tool calls
        tool_calls = agent_result.get("tool_calls", [])
        if tool_calls:
            # Execute the identified tool calls
            for tool_call in tool_calls:
                result = self._execute_tool_call(session, user_id, tool_call)
                # Optionally, update the agent result with tool execution results
                if "tool_results" not in agent_result:
                    agent_result["tool_results"] = []
                agent_result["tool_results"].append(result)

        return agent_result

    def _execute_tool_call(self, session: Session, user_id: str, tool_call: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a specific tool call.

        Args:
            session: Database session
            user_id: ID of the authenticated user
            tool_call: Dictionary containing tool name and arguments

        Returns:
            Result of the tool execution
        """
        tool_name = tool_call.get("name")
        arguments = tool_call.get("arguments", {})

        try:
            if tool_name == "add_task":
                title = arguments.get("title")
                description = arguments.get("description")
                task = add_task(session, user_id, title, description)
                return {
                    "success": True,
                    "result": f"Task '{task.title}' added ✓",
                    "task_id": task.id
                }
            elif tool_name == "list_tasks":
                completed_filter = arguments.get("completed")
                tasks = list_tasks(session, user_id, completed_filter)
                task_list = [f"{task.id}. {task.title}" + (" (completed)" if task.completed else "") for task in tasks]
                return {
                    "success": True,
                    "result": f"You have {len(tasks)} tasks:\n" + "\n".join(task_list) if task_list else "You have no tasks."
                }
            elif tool_name == "complete_task":
                task_id = arguments.get("task_id")
                task = complete_task(session, user_id, task_id)
                return {
                    "success": True,
                    "result": f"Task '{task.title}' marked complete ✓"
                }
            elif tool_name == "update_task":
                task_id = arguments.get("task_id")
                title = arguments.get("title")
                description = arguments.get("description")
                completed = arguments.get("completed")
                task = update_task(session, user_id, task_id, title, description, completed)
                return {
                    "success": True,
                    "result": f"Task '{task.title}' updated ✓"
                }
            elif tool_name == "delete_task":
                task_id = arguments.get("task_id")
                success = delete_task(session, user_id, task_id)
                if success:
                    return {
                        "success": True,
                        "result": "Task deleted ✓"
                    }
                else:
                    return {
                        "success": False,
                        "result": "Failed to delete task"
                    }
            else:
                return {
                    "success": False,
                    "result": f"Unknown tool: {tool_name}"
                }
        except Exception as e:
            return {
                "success": False,
                "result": f"Error executing {tool_name}: {str(e)}"
            }