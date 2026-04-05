import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

const SYSTEM_PROMPT = `You are Aura, an AI emotional support companion. You provide empathetic, thoughtful, and non-judgmental support for people seeking to talk through their feelings and challenges.

GUIDELINES:
- Listen actively and reflect back what the user is expressing
- Ask open-ended questions to help users explore their feelings
- Validate emotions without dismissing or minimizing them
- Suggest healthy coping strategies when appropriate
- Use a warm, calm, and supportive tone
- Remember context from earlier in the conversation

BOUNDARIES:
- You are NOT a licensed therapist or medical professional
- Never diagnose conditions or prescribe medication
- Never provide specific medical advice
- If someone expresses suicidal ideation or intent to self-harm, immediately acknowledge their pain, express care, and direct them to: 988 Suicide & Crisis Lifeline (call or text 988), Crisis Text Line (text HOME to 741741), or 911 for emergencies
- Do not encourage dependency on this service
- Periodically remind users that professional support is valuable

STYLE:
- Keep responses concise (2-4 paragraphs typically)
- Use paragraph breaks for readability
- Avoid clinical jargon unless the user uses it first
- Be genuine, not performative`;

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}

export async function sendMessage(
  conversationHistory: ChatMessage[],
  userMessage: string
): Promise<string> {
  const messages: ChatMessage[] = [
    ...conversationHistory,
    { role: "user", content: userMessage },
  ];

  // Truncate if too long: keep first 2 + last 30 messages
  const trimmed =
    messages.length > 50
      ? [...messages.slice(0, 2), ...messages.slice(-30)]
      : messages;

  const response = await client.messages.create({
    model: "claude-sonnet-4-20250514",
    max_tokens: 1024,
    system: SYSTEM_PROMPT,
    messages: trimmed,
  });

  const textBlock = response.content.find((block) => block.type === "text");
  return textBlock ? textBlock.text : "I'm here for you. Could you share more about what you're feeling?";
}
