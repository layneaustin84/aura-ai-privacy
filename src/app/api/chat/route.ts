import { NextRequest, NextResponse } from "next/server";
import { v4 as uuid } from "uuid";
import { db } from "@/lib/db";
import { sessions } from "@/lib/schema";
import { getAuthUser } from "@/lib/auth";
import { eq } from "drizzle-orm";
import { desc } from "drizzle-orm";

export async function GET() {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const userSessions = db
    .select()
    .from(sessions)
    .where(eq(sessions.userId, user.id))
    .orderBy(desc(sessions.updatedAt))
    .all();

  return NextResponse.json({ sessions: userSessions });
}

export async function POST(request: NextRequest) {
  const user = await getAuthUser();
  if (!user) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  const body = await request.json().catch(() => ({}));
  const id = uuid();
  const now = new Date().toISOString();

  db.insert(sessions)
    .values({
      id,
      userId: user.id,
      title: body.title || "New Session",
      createdAt: now,
      updatedAt: now,
    })
    .run();

  return NextResponse.json(
    { session: { id, title: body.title || "New Session", createdAt: now, updatedAt: now } },
    { status: 201 }
  );
}
