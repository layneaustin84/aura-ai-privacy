interface ChatMessageProps {
  role: "user" | "assistant";
  content: string;
  crisisDetected?: boolean;
}

export default function ChatMessage({
  role,
  content,
  crisisDetected,
}: ChatMessageProps) {
  const isUser = role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"} mb-4`}>
      <div
        className={`max-w-[75%] rounded-2xl px-4 py-3 ${
          isUser
            ? "bg-violet-600 text-white rounded-br-sm"
            : "bg-slate-700 text-slate-100 rounded-bl-sm"
        } ${crisisDetected ? "ring-2 ring-amber-500" : ""}`}
      >
        {!isUser && (
          <p className="text-xs text-violet-400 font-medium mb-1">Aura</p>
        )}
        <div className="text-sm leading-relaxed whitespace-pre-wrap">
          {content}
        </div>
      </div>
    </div>
  );
}
