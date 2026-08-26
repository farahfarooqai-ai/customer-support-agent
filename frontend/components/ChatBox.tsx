"use client";

import { FormEvent, useState } from "react";
import { sendMessage } from "@/services/api";
import MessageBubble from "./MessageBubble";
import { Message } from "@/types";

export default function ChatBox({
  conversationId,
}: {
  conversationId: string;
}) {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(
    event: FormEvent<HTMLFormElement>
  ) {
    event.preventDefault();

    if (!message.trim() || loading) {
      return;
    }

    const text = message.trim();

    setMessage("");
    setError("");

    const userMessage: Message = {
      id: crypto.randomUUID(),
      conversation_id: conversationId,
      role: "user",
      content: text,
      created_at: new Date().toISOString(),
    };

    setMessages((current) => [
      ...current,
      userMessage,
    ]);

    setLoading(true);

    try {
      const response = await sendMessage(
        conversationId,
        text
      );

      const assistantMessage: Message = {
        id: crypto.randomUUID(),
        conversation_id: conversationId,
        role: "assistant",
        content:
          response.response ||
          response.message ||
          "",
        created_at: new Date().toISOString(),
      };

      setMessages((current) => [
        ...current,
        assistantMessage,
      ]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Message failed"
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex h-[calc(100vh-4rem)] flex-col rounded-xl border bg-white">
      <div className="border-b p-5">
        <h2 className="font-semibold">
          AI Support
        </h2>

        <p className="text-sm text-slate-500">
          Ask us anything about your order or account.
        </p>
      </div>

      <div className="flex-1 space-y-4 overflow-y-auto p-5">
        {messages.length === 0 && (
          <div className="flex h-full items-center justify-center text-sm text-slate-400">
            Start a conversation with support.
          </div>
        )}

        {messages.map((item) => (
          <MessageBubble
            key={item.id}
            message={item}
          />
        ))}

        {loading && (
          <div className="text-sm text-slate-400">
            AI is typing...
          </div>
        )}
      </div>

      {error && (
        <div className="border-t bg-red-50 px-5 py-3 text-sm text-red-600">
          {error}
        </div>
      )}

      <form
        onSubmit={handleSubmit}
        className="flex gap-3 border-t p-4"
      >
        <input
          value={message}
          onChange={(e) =>
            setMessage(e.target.value)
          }
          placeholder="Type your message..."
          className="flex-1 rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-slate-900"
        />

        <button
          type="submit"
          disabled={loading}
          className="rounded-lg bg-slate-900 px-5 py-3 text-white disabled:opacity-50"
        >
          Send
        </button>
      </form>
    </div>
  );
}