"use client";

import React, { useState, useEffect, useRef, useCallback } from "react";
import { APIService, type LLMResponse } from "@/services/api";
import GeospatialDataDisplay from "@/components/geospatial/GeospatialDataDisplay";

type Message = {
  role: "user" | "assistant";
  content: string;
  geospatialData?: LLMResponse["geospatial_data"];
  analysisType?: string;
};

export default function ChatInterface() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState<
    "checking" | "connected" | "disconnected"
  >("checking");
  const endRef = useRef<HTMLDivElement | null>(null);
  const inputRef = useRef<HTMLInputElement | null>(null);

  const check = useCallback(async () => {
    setStatus("checking");
    try {
      const ok = await APIService.checkHealth();
      setStatus(ok ? "connected" : "disconnected");
    } catch {
      setStatus("disconnected");
    }
  }, []);

  useEffect(() => {
    check();
  }, [check]);

  useEffect(() => {
    // autofocus input for better UX
    inputRef.current?.focus();
  }, []);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const send = async () => {
    if (!input.trim() || loading) return;
    const text = input.trim();
    setMessages((m) => [...m, { role: "user", content: text }]);
    setInput("");
    setLoading(true);

    try {
      const history = messages.map((m) => ({
        role: m.role,
        content: m.content,
      }));
      const data = await APIService.sendChatMessage(text, history);
      const raw =
        typeof data.response === "string"
          ? data.response
          : JSON.stringify(data);

      // Sanitize assistant response: remove UI text and handle simple echo responses
      const sanitizeResponse = (text: string) => {
        if (!text) return text;
        // Remove common UI fragments that sometimes get included
        const uiFragments = [
          "Type your question and press Enter",
          "Type your question (offline — message will attempt to send)",
          "Send",
        ];
        let out = text;
        uiFragments.forEach((f) => {
          out = out.split(f).join("");
        });

        // Collapse repeated whitespace and trim
        out = out.replace(/\s+/g, " ").trim();

        // If the assistant only echoed the user's input like "I understand you said: '...'. I'm here to help...",
        // replace with a clarifying prompt instead of raw echo.
        const echoMatch = out.match(
          /I understand you said:?\s*['"“](.+?)['"”]\.?.*/i
        );
        if (echoMatch) {
          const echoed = echoMatch[1];
          // If echoed text matches the user's last message, ask a clarifying question
          return `I heard: "${echoed}" — can you confirm what kind of analysis you want (e.g. landcover classification, crop mask, or satellite change detection)?`;
        }

        return out;
      };

      const reply = sanitizeResponse(raw);
      const assistantMessage: Message = {
        role: "assistant",
        content: reply,
        geospatialData: data.geospatial_data,
        analysisType:
          data.analysis?.tool_executed || data.analysis?.river_identified
            ? "geospatial"
            : undefined,
      };
      setMessages((m) => [...m, assistantMessage]);
      setStatus("connected");
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Unknown error";
      // If backend is disconnected, show an inline error but keep user message
      setMessages((m) => [
        ...m,
        { role: "assistant", content: `Error: ${msg}` },
      ]);
      setStatus("disconnected");
      console.error("Chat send error:", err);
    } finally {
      setLoading(false);
    }
  };

  const onKey = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send();
    }
  };

  return (
    <div className="border rounded p-4 shadow-sm">
      <div className="flex items-center justify-between mb-3">
        <div className="font-semibold">🤖 GeoSpatial LLM Chat</div>
        <button
          type="button"
          onClick={() => check()}
          aria-live="polite"
          className={`text-sm px-2 py-1 rounded focus:outline-none focus:ring-2 focus:ring-offset-1 ${
            status === "connected"
              ? "bg-green-100 text-green-800"
              : status === "disconnected"
              ? "bg-red-100 text-red-800"
              : "bg-yellow-100 text-yellow-800"
          }`}
          title="Click to retry connection"
        >
          {status === "connected"
            ? "🟢 Connected"
            : status === "disconnected"
            ? "🔴 Disconnected (retry)"
            : "🟡 Checking..."}
        </button>
      </div>

      <div className="h-64 overflow-y-auto bg-gray-50 p-3 rounded mb-3">
        {messages.length === 0 && (
          <div className="text-gray-500 text-center">
            Ask a question about geospatial data...
          </div>
        )}
        {messages.map((m, i) => (
          <div
            key={i}
            className={`mb-2 flex ${
              m.role === "user" ? "justify-end" : "justify-start"
            }`}
          >
            <div
              className={`${
                m.role === "user"
                  ? "bg-blue-600 text-white"
                  : "bg-white text-gray-900 border"
              } px-3 py-2 rounded-lg max-w-[80%]`}
            >
              <div className="whitespace-pre-wrap text-sm">{m.content}</div>
              {m.role === "assistant" && m.geospatialData && (
                <GeospatialDataDisplay
                  data={m.geospatialData}
                  analysisType={m.analysisType}
                />
              )}
            </div>
          </div>
        ))}
        <div ref={endRef} />
      </div>

      <div className="flex gap-2">
        <input
          ref={inputRef}
          aria-label="Chat input"
          className="flex-1 border border-neutral-200 dark:border-neutral-700 rounded px-3 py-2 bg-white dark:bg-neutral-800 text-neutral-900 dark:text-white placeholder:text-neutral-400 focus:ring-2 focus:ring-blue-300"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onKey}
          placeholder={
            status === "connected"
              ? "Type your question and press Enter"
              : "Type your question (offline — message will attempt to send)"
          }
          disabled={loading}
        />
        <button
          className="px-4 py-2 bg-blue-600 text-white rounded disabled:opacity-50"
          onClick={send}
          disabled={loading}
        >
          {loading ? "Sending..." : "Send"}
        </button>
      </div>
    </div>
  );
}
