import { Message } from "@/types";

export default function MessageBubble({
  message,
}: {
  message: Message;
}) {
  const user = message.role === "user";

  return (
    <div
      className={`flex ${
        user ? "justify-end" : "justify-start"
      }`}
    >
      <div
        className={`max-w-[75%] rounded-2xl px-4 py-3 ${
          user
            ? "bg-slate-900 text-white"
            : "bg-slate-100 text-slate-900"
        }`}
      >
        {message.content}
      </div>
    </div>
  );
}