"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

export default function Navbar() {
  const router = useRouter();
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  useEffect(() => {
    // Check auth status by attempting to fetch sessions
    fetch("/api/chat")
      .then((res) => setIsLoggedIn(res.ok))
      .catch(() => setIsLoggedIn(false));
  }, []);

  const handleLogout = async () => {
    await fetch("/api/auth/logout", { method: "POST" });
    setIsLoggedIn(false);
    router.push("/");
  };

  return (
    <nav className="bg-slate-900 border-b border-slate-700">
      <div className="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-full bg-gradient-to-br from-violet-500 to-indigo-600 flex items-center justify-center">
            <span className="text-white font-bold text-sm">A</span>
          </div>
          <span className="text-xl font-semibold text-white">Aura AI</span>
        </Link>

        <div className="flex items-center gap-6">
          <Link
            href="/privacy"
            className="text-slate-400 hover:text-white text-sm transition-colors"
          >
            Privacy
          </Link>

          {isLoggedIn ? (
            <>
              <Link
                href="/chat"
                className="text-slate-400 hover:text-white text-sm transition-colors"
              >
                Chat
              </Link>
              <Link
                href="/settings"
                className="text-slate-400 hover:text-white text-sm transition-colors"
              >
                Settings
              </Link>
              <button
                onClick={handleLogout}
                className="text-slate-400 hover:text-white text-sm transition-colors"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link
                href="/login"
                className="text-slate-400 hover:text-white text-sm transition-colors"
              >
                Login
              </Link>
              <Link
                href="/register"
                className="bg-violet-600 hover:bg-violet-500 text-white text-sm px-4 py-2 rounded-lg transition-colors"
              >
                Get Started
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}
