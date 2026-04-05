import { NextRequest, NextResponse } from "next/server";
import { v4 as uuid } from "uuid";
import { db } from "@/lib/db";
import { sessions, messages } from "@/lib/schema";
import { getAuthUser } from "@/lib/auth";
import { sendMessage, ChatMessage } from "@/lib/ai";
import { detectCrisis, CRISIS_RESOURCES } from "@/lib/crisis";
import { eq, and, asc } from "drizzle-orm";

export async function GET(
  request: NextRequest,
  { params }: { params: Promise<{ sessionId: string }> }
) {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const { sessionId } = await params;

  // Verify session ownership
  const session = db
    .select()
    .from(sessions)
    .where(and(eq(sessions.id, sessionId), eq(sessions.userId, user.id)))
    .get();

  if (!session) {
    return NextResponse.json({ error: "Session not found" }, { status: 404 });
  }

  const sessionMessages = db
    .select()
    .from(messages)
    .where(eq(messages.sessionId, sessionId))
    .orderBy(asc(messages.createdAt))
    .all();

  return NextResponse.json({ session, messages: sessionMessages });
}

export async function POST(
  request: NextRequest,
  { params }: { params: Promise<{ sessionId: string }> }
) {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const { sessionId } = await params;

  // Verify session ownership
  const session = db
    .select()
    .from(sessions)
    .where(and(eq(sessions.id, sessionId), eq(sessions.userId, user.id)))
    .get();

  if (!session) {
    return NextResponse.json({ error: "Session not found" }, { status: 404 });
  }

  const body = await request.json();
  const userMessage = body.message?.trim();

  if (!userMessage) {
    return NextResponse.json(
      { error: "Message is required" },
      { status: 400 }
    );
  }

  // Crisis detection on user message
  const userCrisis = detectCrisis(userMessage);

  // Load conversation history
  const history = db
    .select({ role: messages.role, content: messages.content })
    .from(messages)
    .where(eq(messages.sessionId, sessionId))
    .orderBy(asc(messages.createdAt))
    .all() as ChatMessage[];

  // Save user message
  const now = new Date().toISOString();
  const userMsgId = uuid();
  db.insert(messages)
    .values({
      id: userMsgId,
      sessionId,
      role: "user",
      content: userMessage,
      crisisDetected: userCrisis,
      createdAt: now,
    })
    .run();

  // Get AI response
  let aiResponse: string;
  try {
    aiResponse = await sendMessage(history, userMessage);
  } catch (error) {
    console.error("AI error:", error);
    aiResponse =
      "I'm here for you, and I want to give you my full attention. I'm experiencing a brief technical issue right now. Could you try sharing that again in a moment?";
  }

  // Crisis detection on AI response
  const aiCrisis = detectCrisis(aiResponse);
  const crisisDetected = userCrisis || aiCrisis;

  // Save AI message
  const aiMsgId = uuid();
  const aiNow = new Date().toISOString();
  db.insert(messages)
    .values({
      id: aiMsgId,
      sessionId,
      role: "assistant",
      content: aiResponse,
      crisisDetected: aiCrisis,
      createdAt: aiNow,
    })
    .run();

  // Update session title from first message if still default
  if (session.title === "New Session") {
    const title =
      userMessage.length > 50
        ? userMessage.substring(0, 50) + "..."
        : userMessage;
    db.update(sessions)
      .set({ title, updatedAt: aiNow })
      .where(eq(sessions.id, sessionId))
      .run();
  } else {
    db.update(sessions)
      .set({ updatedAt: aiNow })
      .where(eq(sessions.id, sessionId))
      .run();
  }

  return NextResponse.json({
    userMessage: {
      id: userMsgId,
      role: "user",
      content: userMessage,
      crisisDetected: userCrisis,
      createdAt: now,
    },
    assistantMessage: {
      id: aiMsgId,
      role: "assistant",
      content: aiResponse,
      crisisDetected: aiCrisis,
      createdAt: aiNow,
    },
    crisisDetected,
    crisisResources: crisisDetected ? CRISIS_RESOURCES : undefined,
  });
}
