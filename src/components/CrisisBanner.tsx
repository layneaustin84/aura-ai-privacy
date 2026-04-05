"use client";

import { useState } from "react";

export default function CrisisBanner() {
  const [dismissed, setDismissed] = useState(false);

  if (dismissed) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 bg-slate-800 border-t border-slate-700 px-4 py-2 z-50">
      <div className="max-w-6xl mx-auto flex items-center justify-between">
        <p className="text-slate-400 text-xs">
          <span className="font-medium text-slate-300">
            In crisis?
          </span>{" "}
          Call or text{" "}
          <span className="text-violet-400 font-semibold">988</span> |
          Text HOME to{" "}
          <span className="text-violet-400 font-semibold">741741</span> |
          Emergency:{" "}
          <span className="text-violet-400 font-semibold">911</span>
        </p>
        <button
          onClick={() => setDismissed(true)}
          className="text-slate-500 hover:text-slate-300 text-xs ml-4"
        >
          Dismiss
        </button>
      </div>
    </div>
  );
}
