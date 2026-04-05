# Aura AI - Therapeutic Support Service

AI-powered emotional support companion providing empathetic, non-judgmental therapeutic guidance. Built with privacy-first principles.

## Features

- **AI Therapeutic Chat** - Powered by Claude, providing warm and supportive conversations
- **Crisis Detection** - Automatic detection of crisis keywords with immediate resource display
- **Session Management** - Persistent conversation history with context awareness
- **Privacy-First** - Encrypted data, 90-day retention policy, full data export and deletion
- **Age Verification** - 18+ requirement enforced at registration
- **GDPR/CCPA Compliant** - Data export, deletion, and portability rights built in

## Tech Stack

- **Next.js 16** (App Router) - Full-stack React framework
- **TypeScript** - Type-safe codebase
- **Tailwind CSS** - Utility-first styling
- **SQLite** (better-sqlite3 + Drizzle ORM) - Zero-config database
- **Anthropic SDK** - Claude API for AI conversations
- **jose** - JWT authentication
- **bcryptjs** - Password hashing
- **zod** - Input validation

## Getting Started

1. Install dependencies:
```bash
npm install
```

2. Set up environment variables:
```bash
cp .env.local.example .env.local
# Edit .env.local with your ANTHROPIC_API_KEY
```

3. Run the development server:
```bash
npm run dev
```

4. Open http://localhost:3000

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key for Claude | Yes |
| `JWT_SECRET` | Secret key for JWT token signing (min 32 chars) | Yes |
| `DATABASE_PATH` | Path to SQLite database file (default: `aura.db`) | No |

## Project Structure

```
src/
├── app/                    # Next.js App Router pages and API routes
│   ├── api/               # REST API endpoints
│   │   ├── auth/          # Register, login, logout
│   │   ├── chat/          # Session and message management
│   │   └── account/       # Data export and deletion
│   ├── chat/              # Chat interface pages
│   ├── login/             # Login page
│   ├── register/          # Registration with age verification
│   ├── privacy/           # Privacy policy display
│   └── settings/          # Account management
├── components/            # Reusable React components
└── lib/                   # Shared utilities
    ├── ai.ts              # Claude API integration
    ├── auth.ts            # JWT authentication
    ├── crisis.ts          # Crisis keyword detection
    ├── db.ts              # Database connection
    └── schema.ts          # Drizzle ORM schema
```

## Crisis Resources

If you or someone you know is in crisis:
- **988 Suicide & Crisis Lifeline**: Call or text 988
- **Crisis Text Line**: Text HOME to 741741
- **Emergency Services**: Call 911

## Important Disclaimer

Aura AI provides emotional support and guidance but does not constitute professional medical or psychological treatment. It is not a replacement for licensed therapy.
