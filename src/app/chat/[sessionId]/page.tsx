"use client";

import { useEffect, useState, useRef, use } from "react";
import { useRouter } from "next/navigation";
import ChatMessage from "@/components/ChatMessage";
import ChatInput from "@/components/ChatInput";
import CrisisAlert from "@/components/CrisisAlert";

interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  crisisDetected?: boolean;
  createdAt: string;
}

export default function ChatSessionPage({
  params,
}: {
  params: Promise<{ sessionId: string }>;
}) {
  const { sessionId } = use(params);
  const router = useRouter();
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(false);
  const [showCrisis, setShowCrisis] = useState(false);
  const [sessionTitle, setSessionTitle] = useState("New Session");
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    fetch(`/api/chat/${sessionId}`)
      .then((res) => {
        if (!res.ok) throw new Error("Not found");
        return res.json();
      })
      .then((data) => {
        setMessages(data.messages || []);
        setSessionTitle(data.session?.title || "New Session");
        // Check if any past messages had crisis detection
        if (data.messages?.some((m: Message) => m.crisisDetected)) {
          setShowCrisis(true);
        }
      })
      .catch(() => router.push("/chat"))
      .finally(() => setLoading(false));
  }, [sessionId, router]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async (content: string) => {
    setSending(true);

    // Optimistically add user message
    const tempUserMsg: Message = {
      id: "temp-user",
      role: "user",
      content,
      createdAt: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, tempUserMsg]);

    try {
      const res = await fetch(`/api/chat/${sessionId}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: content }),
      });

      const data = await res.json();

      if (!res.ok) {
        // Remove optimistic message on error
        setMessages((prev) => prev.filter((m) => m.id !== "temp-user"));
        return;
      }

      // Replace optimistic message and add assistant response
      setMessages((prev) => [
        ...prev.filter((m) => m.id !== "temp-user"),
        data.userMessage,
        data.assistantMessage,
      ]);

      if (data.crisisDetected) {
        setShowCrisis(true);
      }

      // Update title if changed
      if (sessionTitle === "New Session" && data.userMessage?.content) {
        const newTitle =
          data.userMessage.content.length > 50
            ? data.userMessage.content.substring(0, 50) + "..."
            : data.userMessage.content;
        setSessionTitle(newTitle);
      }
    } catch (error) {
      console.error("Send error:", error);
      setMessages((prev) => prev.filter((m) => m.id !== "temp-user"));
    } finally {
      setSending(false);
    }
  };

  if (loading) {
    return (
      <div className="flex-1 flex items-center justify-center">
        <p className="text-slate-400">Loading conversation...</p>
      </div>
    );
  }

  return (
    <div className="flex-1 flex flex-col h-[calc(100vh-4rem)]">
      {/* Session header */}
      <div className="border-b border-slate-700 px-4 py-3 flex items-center gap-3">
        <button
          onClick={() => router.push("/chat")}
          className="text-slate-400 hover:text-white transition-colors"
        >
          <svg
            className="w-5 h-5"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M15 19l-7-7 7-7"
            />
          </svg>
        </button>
        <h1 className="text-white font-medium text-sm truncate">
          {sessionTitle}
        </h1>
      </div>

      {/* Crisis alert */}
      {showCrisis && <CrisisAlert onDismiss={() => setShowCrisis(false)} />}

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-6">
        <div className="max-w-3xl mx-auto">
          {messages.length === 0 && (
            <div className="text-center py-12">
              <div className="w-12 h-12 rounded-full bg-gradient-to-br from-violet-500 to-indigo-600 mx-auto mb-4 flex items-center justify-center">
                <span className="text-white font-bold">A</span>
              </div>
              <h2 className="text-white font-medium mb-2">
                Welcome to your session
              </h2>
              <p className="text-slate-400 text-sm max-w-md mx-auto">
                This is a safe space. Share whatever is on your mind, and
                I&apos;ll be here to listen and support you.
              </p>
            </div>
          )}

          {messages.map((msg) => (
            <ChatMessage
              key={msg.id}
              role={msg.role}
              content={msg.content}
              crisisDetected={msg.crisisDetected}
            />
          ))}

          {sending && (
            <div className="flex justify-start mb-4">
              <div className="bg-slate-700 rounded-2xl rounded-bl-sm px-4 py-3">
                <p className="text-xs text-violet-400 font-medium mb-1">Aura</p>
                <div className="flex gap-1">
                  <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
                  <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
                  <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input */}
      <ChatInput onSend={handleSend} disabled={sending} />
    </div>
  );
}
