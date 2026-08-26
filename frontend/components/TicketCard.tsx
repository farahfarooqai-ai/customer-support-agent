import { Ticket } from "@/types";

export default function TicketCard({
  ticket,
}: {
  ticket: Ticket;
}) {
  return (
    <div className="rounded-xl border bg-white p-5">
      <div className="flex items-center justify-between">
        <h2 className="font-semibold">
          {ticket.subject}
        </h2>

        <span className="rounded-full bg-slate-100 px-3 py-1 text-sm">
          {ticket.status}
        </span>
      </div>

      <p className="mt-3 text-sm text-slate-500">
        Created: {ticket.created_at}
      </p>
    </div>
  );
}