import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { v4 as uuid } from "uuid";
import { db } from "@/lib/db";
import { users } from "@/lib/schema";
import { hashPassword, signToken, setAuthCookie } from "@/lib/auth";
import { eq, or } from "drizzle-orm";

const registerSchema = z.object({
  email: z.string().email("Invalid email address"),
  username: z
    .string()
    .min(3, "Username must be at least 3 characters")
    .max(30, "Username must be at most 30 characters")
    .regex(/^[a-zA-Z0-9_]+$/, "Username can only contain letters, numbers, and underscores"),
  password: z.string().min(8, "Password must be at least 8 characters"),
  dateOfBirth: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, "Date must be YYYY-MM-DD"),
});

function isAtLeast18(dob: string): boolean {
  const birth = new Date(dob);
  const today = new Date();
  let age = today.getFullYear() - birth.getFullYear();
  const monthDiff = today.getMonth() - birth.getMonth();
  if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birth.getDate())) {
    age--;
  }
  return age >= 18;
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const parsed = registerSchema.safeParse(body);

    if (!parsed.success) {
      return NextResponse.json(
        { error: parsed.error.issues[0].message },
        { status: 400 }
      );
    }

    const { email, username, password, dateOfBirth } = parsed.data;

    if (!isAtLeast18(dateOfBirth)) {
      return NextResponse.json(
        { error: "You must be at least 18 years old to use this service" },
        { status: 400 }
      );
    }

    // Check for existing user
    const existing = db
      .select({ id: users.id })
      .from(users)
      .where(or(eq(users.email, email), eq(users.username, username)))
      .get();

    if (existing) {
      return NextResponse.json(
        { error: "Email or username already taken" },
        { status: 409 }
      );
    }

    const id = uuid();
    const passwordHash = await hashPassword(password);
    const now = new Date().toISOString();

    db.insert(users)
      .values({
        id,
        email,
        username,
        passwordHash,
        dateOfBirth,
        createdAt: now,
      })
      .run();

    const token = await signToken(id);

    return NextResponse.json(
      { success: true, user: { id, email, username } },
      { status: 201, headers: setAuthCookie(token) }
    );
  } catch (error) {
    if (
      error instanceof Error &&
      error.message.includes("UNIQUE constraint failed")
    ) {
      return NextResponse.json(
        { error: "Email or username already taken" },
        { status: 409 }
      );
    }
    console.error("Registration error:", error);
    return NextResponse.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}
