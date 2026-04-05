import { NextResponse } from "next/server";
import { db } from "@/lib/db";
import { users, sessions, messages } from "@/lib/schema";
import { getAuthUser } from "@/lib/auth";
import { eq } from "drizzle-orm";

export async function GET() {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const userSessions = db
    .select()
    .from(sessions)
    .where(eq(sessions.userId, user.id))
    .all();

  const allMessages = [];
  for (const session of userSessions) {
    const sessionMessages = db
      .select()
      .from(messages)
      .where(eq(messages.sessionId, session.id))
      .all();
    allMessages.push({
      session,
      messages: sessionMessages,
    });
  }

  const exportData = {
    exportDate: new Date().toISOString(),
    user: {
      id: user.id,
      email: user.email,
      username: user.username,
      dateOfBirth: user.dateOfBirth,
      createdAt: user.createdAt,
    },
    sessions: allMessages,
  };

  return new NextResponse(JSON.stringify(exportData, null, 2), {
    headers: {
      "Content-Type": "application/json",
      "Content-Disposition": `attachment; filename="aura-ai-export-${user.username}-${new Date().toISOString().split("T")[0]}.json"`,
    },
  });
}
