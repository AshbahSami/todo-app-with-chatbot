"use client";

import { useState, useRef, useEffect } from "react";
import { MessageBubble } from "./MessageBubble";
import { MessageInput } from "./MessageInput";
import { useToast } from "@/hooks/use-toast";
import { useAuth } from "@/context/AuthContext";
import { apiClient } from "@/lib/api";

interface Message {
  id: string;
  content: string;
  role: "user" | "assistant";
  timestamp: Date;
}

export const ChatInterface = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const { toast } = useToast();
  const { user } = useAuth(); // Get user from auth context
  const messagesEndRef = useRef<null | HTMLDivElement>(null);

  // Sample initial messages
  useEffect(() => {
    setMessages([
      {
        id: "1",
        content: "Hello! I'm your AI assistant. How can I help you manage your tasks today?",
        role: "assistant",
        timestamp: new Date(),
      },
    ]);
  }, []);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  const handleSendMessage = async (message: string) => {
    if (!message.trim() || isLoading) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      content: message,
      role: "user",
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Check if user is authenticated using the auth context
      if (!user || !user.id) {
        throw new Error("User not authenticated");
      }

      // Get conversation ID from local storage if it exists
      const storedConversationId = localStorage.getItem("currentConversationId");

      // Call the chat API with conversation ID if available
      const queryParams = storedConversationId ? `?conversation_id=${storedConversationId}` : '';
      const response = await fetch(`/api/${user.id}/chat${queryParams}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Bearer ${apiClient.getToken()}`, // Using token from API client
        },
        body: JSON.stringify({ message }),
      });

      if (!response.ok) {
        // Check if response is JSON before parsing
        const contentType = response.headers.get('content-type');
        if (contentType && contentType.includes('application/json')) {
          const errorData = await response.json();
          throw new Error(errorData.detail || "Failed to send message");
        } else {
          // If not JSON, get the text content
          const errorText = await response.text();
          throw new Error(`Failed to send message: ${response.status} ${response.statusText} - ${errorText.substring(0, 100)}`);
        }
      }

      // Check if response is JSON before parsing
      const contentType = response.headers.get('content-type');
      let data;
      if (contentType && contentType.includes('application/json')) {
        data = await response.json();
      } else {
        // If not JSON, try to parse as text
        const text = await response.text();
        try {
          data = JSON.parse(text);
        } catch {
          throw new Error(`Response was not JSON: ${text.substring(0, 100)}`);
        }
      }

      // Store the conversation ID for future messages
      if (data.conversation_id) {
        localStorage.setItem("currentConversationId", data.conversation_id);
      }

      // Add assistant response
      const assistantMessage: Message = {
        id: Date.now().toString(),
        content: data.response,
        role: "assistant",
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error("Error sending message:", error);
      toast({
        title: "Error",
        description: error instanceof Error ? error.message : "Failed to send message",
        variant: "destructive",
      });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full bg-white rounded-lg border border-gray-200 shadow-sm">
      {/* Chat Header */}
      <div className="border-b p-4">
        <h2 className="text-xl font-semibold">AI Task Assistant</h2>
        <p className="text-sm text-gray-500">Manage your tasks with natural language</p>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 max-h-[50vh]">
        {messages.map((msg) => (
          <MessageBubble
            key={msg.id}
            content={msg.content}
            role={msg.role}
            timestamp={msg.timestamp}
          />
        ))}
        {isLoading && (
          <MessageBubble
            content="Thinking..."
            role="assistant"
            timestamp={new Date()}
            isLoading={true}
          />
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="border-t p-4">
        <MessageInput onSend={handleSendMessage} disabled={isLoading} />
      </div>
    </div>
  );
};