"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { getConversations } from "@/services/api";
import { Conversation } from "@/types";

export default function ConversationsPage() {
  const [conversations, setConversations] =
    useState<Conversation[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getConversations()
      .then(setConversations)
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold">
          Conversations
        </h1>

        <p className="mt-2 text-slate-500">
          Your previous support conversations.
        </p>
      </div>

      {loading ? (
        <p>Loading...</p>
      ) : conversations.length === 0 ? (
        <div className="rounded-xl border bg-white p-8 text-center text-slate-500">
          No conversations yet.
        </div>
      ) : (
        <div className="space-y-3">
          {conversations.map((conversation) => (
            <Link
              key={conversation.id}
              href={`/chat?id=${conversation.id}`}
              className="block rounded-xl border bg-white p-5 hover:border-slate-400"
            >
              <h2 className="font-semibold">
                {conversation.title}
              </h2>

              <p className="mt-1 text-sm text-slate-500">
                {conversation.updated_at ||
                  conversation.created_at}
              </p>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}