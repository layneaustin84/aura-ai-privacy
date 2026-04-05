"use client";

const CRISIS_RESOURCES = [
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
];

export default function CrisisAlert({ onDismiss }: { onDismiss?: () => void }) {
  return (
    <div className="bg-amber-900/40 border border-amber-600 rounded-xl p-4 mx-4 mb-4">
      <div className="flex items-start justify-between mb-3">
        <h3 className="text-amber-400 font-semibold text-sm">
          We care about your safety
        </h3>
        {onDismiss && (
          <button
            onClick={onDismiss}
            className="text-amber-500 hover:text-amber-300 text-xs"
          >
            Close
          </button>
        )}
      </div>
      <p className="text-amber-200 text-xs mb-3">
        If you&apos;re in crisis or thinking about harming yourself, please reach out
        to one of these free, confidential resources:
      </p>
      <div className="grid gap-2">
        {CRISIS_RESOURCES.map((resource) => (
          <div
            key={resource.name}
            className="flex items-center justify-between bg-amber-900/30 rounded-lg px-3 py-2"
          >
            <div>
              <p className="text-amber-100 text-xs font-medium">
                {resource.name}
              </p>
              <p className="text-amber-300/70 text-xs">{resource.description}</p>
            </div>
            <span className="text-amber-400 font-semibold text-xs whitespace-nowrap ml-4">
              {resource.contact}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
