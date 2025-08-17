import { useState, useCallback, useEffect } from "react";
import { APIService, ChatMessage, LLMResponse } from "../services/api";

export function useLLMChat() {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "assistant",
      content:
        "Hello! I'm your GeoSpatial AI assistant. I can help you analyze spatial data, create visualizations, and answer questions about geographic patterns. How can I assist you today?",
      timestamp: new Date().toISOString(),
    },
  ]);

  const [isLoading, setIsLoading] = useState(false);
  const [isConnected, setIsConnected] = useState<boolean | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Check backend connection on mount
  useEffect(() => {
    const checkConnection = async () => {
      const connected = await APIService.checkHealth();
      setIsConnected(connected);
    };
    checkConnection();
  }, []);

  const sendMessage = useCallback(
    async (content: string) => {
      if (!content.trim() || isLoading) return;

      const userMessage: ChatMessage = {
        role: "user",
        content: content.trim(),
        timestamp: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, userMessage]);
      setIsLoading(true);
      setError(null);

      try {
        const response: LLMResponse = await APIService.sendChatMessage(content);

        const assistantMessage: ChatMessage = {
          role: "assistant",
          content: response.response,
          timestamp: new Date().toISOString(),
        };

        setMessages((prev) => [...prev, assistantMessage]);
        return response;
      } catch (err) {
        const errorMessage =
          err instanceof Error ? err.message : "Unknown error occurred";
        setError(errorMessage);

        const errorResponse: ChatMessage = {
          role: "assistant",
          content:
            "❌ Sorry, I encountered an error processing your request. Please check if the backend is running and try again.",
          timestamp: new Date().toISOString(),
        };

        setMessages((prev) => [...prev, errorResponse]);
      } finally {
        setIsLoading(false);
      }
    },
    [isLoading]
  );

  const clearChat = useCallback(() => {
    setMessages([
      {
        role: "assistant",
        content: "Chat cleared. How can I help you with geospatial analysis?",
        timestamp: new Date().toISOString(),
      },
    ]);
    setError(null);
  }, []);

  const retryConnection = useCallback(async () => {
    const connected = await APIService.checkHealth();
    setIsConnected(connected);
    return connected;
  }, []);

  return {
    messages,
    isLoading,
    isConnected,
    error,
    sendMessage,
    clearChat,
    retryConnection,
  };
}
