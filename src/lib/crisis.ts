const CRISIS_KEYWORDS = [
  "kill myself",
  "want to die",
  "end my life",
  "suicide",
  "suicidal",
  "self-harm",
  "self harm",
  "hurt myself",
  "don't want to live",
  "dont want to live",
  "no reason to live",
  "better off dead",
  "wish i was dead",
  "wish i were dead",
  "ending it all",
  "take my own life",
  "not worth living",
  "can't go on",
  "cant go on",
  "overdose",
  "slit my wrists",
  "jump off",
  "hang myself",
];

export function detectCrisis(text: string): boolean {
  const lower = text.toLowerCase();
  return CRISIS_KEYWORDS.some((keyword) => lower.includes(keyword));
}

export const CRISIS_RESOURCES = [
  {
    name: "988 Suicide & Crisis Lifeline",
    contact: "Call or text 988",
    description: "Free, confidential 24/7 support",
  },
  {
    name: "Crisis Text Line",
    contact: "Text HOME to 741741",
    description: "Free crisis counseling via text",
  },
  {
    name: "Emergency Services",
    contact: "Call 911",
    description: "For immediate danger",
  },
  {
    name: "The Trevor Project",
    contact: "1-866-488-7386",
    description: "LGBTQ+ youth crisis support",
  },
  {
    name: "Veterans Crisis Line",
    contact: "988, then press 1",
    description: "Support for veterans and service members",
  },
] as const;
