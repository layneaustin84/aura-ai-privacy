import { NextResponse } from "next/server";
import { db } from "@/lib/db";
import { users, sessions, messages } from "@/lib/schema";
import { getAuthUser, clearAuthCookie } from "@/lib/auth";
import { eq } from "drizzle-orm";

export async function DELETE() {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  // Delete all messages for user's sessions
  const userSessions = db
    .select({ id: sessions.id })
    .from(sessions)
    .where(eq(sessions.userId, user.id))
    .all();

  for (const session of userSessions) {
    db.delete(messages).where(eq(messages.sessionId, session.id)).run();
  }

  // Delete all sessions
  db.delete(sessions).where(eq(sessions.userId, user.id)).run();

  // Delete user
  db.delete(users).where(eq(users.id, user.id)).run();

  return NextResponse.json(
    { success: true, message: "Account and all data permanently deleted" },
    { headers: clearAuthCookie() }
  );
}
