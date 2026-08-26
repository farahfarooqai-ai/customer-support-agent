import ChatBox from "@/components/ChatBox";

export default function ChatPage() {
  return (
    <div className="p-8">
      <h1 className="mb-6 text-3xl font-bold">
        Support Chat
      </h1>

      <ChatBox conversationId="new" />
    </div>
  );
}