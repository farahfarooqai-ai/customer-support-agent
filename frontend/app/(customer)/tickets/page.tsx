"use client";

import { FormEvent, useEffect, useState } from "react";
import {
  createTicket,
  getTickets,
} from "@/services/api";
import { Ticket } from "@/types";
import TicketCard from "@/components/TicketCard";

export default function TicketsPage() {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [subject, setSubject] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(true);
  const [creating, setCreating] = useState(false);

  async function loadTickets() {
    const data = await getTickets();
    setTickets(data);
  }

  useEffect(() => {
    loadTickets().finally(() => setLoading(false));
  }, []);

  async function handleSubmit(
    event: FormEvent<HTMLFormElement>
  ) {
    event.preventDefault();

    if (!subject.trim() || !message.trim()) {
      return;
    }

    setCreating(true);

    try {
      await createTicket(
        subject.trim(),
        message.trim()
      );

      setSubject("");
      setMessage("");

      await loadTickets();
    } finally {
      setCreating(false);
    }
  }

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold">
          Support Tickets
        </h1>

        <p className="mt-2 text-slate-500">
          Create and manage your support requests.
        </p>
      </div>

      <div className="mb-8 rounded-xl border bg-white p-6">
        <h2 className="mb-5 text-lg font-semibold">
          Create ticket
        </h2>

        <form
          onSubmit={handleSubmit}
          className="space-y-4"
        >
          <input
            value={subject}
            onChange={(e) =>
              setSubject(e.target.value)
            }
            placeholder="Subject"
            className="w-full rounded-lg border px-4 py-3"
          />

          <textarea
            value={message}
            onChange={(e) =>
              setMessage(e.target.value)
            }
            placeholder="Describe your issue..."
            rows={5}
            className="w-full rounded-lg border px-4 py-3"
          />

          <button
            disabled={creating}
            className="rounded-lg bg-slate-900 px-5 py-3 text-white disabled:opacity-50"
          >
            {creating
              ? "Creating..."
              : "Create ticket"}
          </button>
        </form>
      </div>

      <div className="space-y-4">
        {loading ? (
          <p>Loading...</p>
        ) : tickets.length === 0 ? (
          <div className="rounded-xl border bg-white p-8 text-center text-slate-500">
            No tickets found.
          </div>
        ) : (
          tickets.map((ticket) => (
            <TicketCard
              key={ticket.id}
              ticket={ticket}
            />
          ))
        )}
      </div>
    </div>
  );
}