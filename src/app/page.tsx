import Link from "next/link";

export default function HomePage() {
  return (
    <div className="flex-1">
      {/* Hero */}
      <section className="max-w-4xl mx-auto px-4 pt-20 pb-16 text-center">
        <div className="w-16 h-16 rounded-full bg-gradient-to-br from-violet-500 to-indigo-600 mx-auto mb-6 flex items-center justify-center">
          <span className="text-white font-bold text-2xl">A</span>
        </div>
        <h1 className="text-4xl md:text-5xl font-bold text-white mb-4">
          Your Safe Space for{" "}
          <span className="bg-gradient-to-r from-violet-400 to-indigo-400 bg-clip-text text-transparent">
            Emotional Support
          </span>
        </h1>
        <p className="text-slate-400 text-lg max-w-2xl mx-auto mb-8">
          Aura AI is your compassionate companion for exploring feelings,
          processing challenges, and finding clarity. Available whenever you need
          to talk.
        </p>
        <div className="flex gap-4 justify-center">
          <Link
            href="/register"
            className="bg-violet-600 hover:bg-violet-500 text-white px-8 py-3 rounded-xl text-lg font-medium transition-colors"
          >
            Start Your Journey
          </Link>
          <Link
            href="/login"
            className="border border-slate-600 hover:border-slate-500 text-slate-300 px-8 py-3 rounded-xl text-lg transition-colors"
          >
            Sign In
          </Link>
        </div>
      </section>

      {/* Features */}
      <section className="max-w-5xl mx-auto px-4 pb-16">
        <div className="grid md:grid-cols-3 gap-6">
          <div className="bg-slate-800 rounded-xl p-6 border border-slate-700">
            <div className="w-10 h-10 bg-violet-600/20 rounded-lg flex items-center justify-center mb-4">
              <span className="text-violet-400 text-xl">24/7</span>
            </div>
            <h3 className="text-white font-semibold mb-2">Always Available</h3>
            <p className="text-slate-400 text-sm">
              Whether it&apos;s 3 AM or a busy afternoon, Aura is here to listen
              without judgment.
            </p>
          </div>

          <div className="bg-slate-800 rounded-xl p-6 border border-slate-700">
            <div className="w-10 h-10 bg-violet-600/20 rounded-lg flex items-center justify-center mb-4">
              <svg className="w-5 h-5 text-violet-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
              </svg>
            </div>
            <h3 className="text-white font-semibold mb-2">
              Private &amp; Secure
            </h3>
            <p className="text-slate-400 text-sm">
              Your conversations are encrypted and protected. Your privacy is our
              highest priority.
            </p>
          </div>

          <div className="bg-slate-800 rounded-xl p-6 border border-slate-700">
            <div className="w-10 h-10 bg-violet-600/20 rounded-lg flex items-center justify-center mb-4">
              <svg className="w-5 h-5 text-violet-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
              </svg>
            </div>
            <h3 className="text-white font-semibold mb-2">Judgment-Free</h3>
            <p className="text-slate-400 text-sm">
              Express yourself freely in a safe, supportive space designed for
              your emotional wellbeing.
            </p>
          </div>
        </div>
      </section>

      {/* Crisis Resources */}
      <section className="max-w-4xl mx-auto px-4 pb-16">
        <div className="bg-slate-800 rounded-xl p-8 border border-slate-700 text-center">
          <h2 className="text-xl font-semibold text-white mb-2">
            Crisis Resources
          </h2>
          <p className="text-slate-400 text-sm mb-6">
            If you or someone you know is in crisis, please reach out to these
            free, confidential resources.
          </p>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            <div className="rounded-lg p-4 bg-slate-700/50">
              <p className="text-violet-400 font-bold text-lg">988</p>
              <p className="text-white text-sm font-medium">
                Suicide &amp; Crisis Lifeline
              </p>
              <p className="text-slate-400 text-xs">Call or text, 24/7</p>
            </div>
            <div className="rounded-lg p-4 bg-slate-700/50">
              <p className="text-violet-400 font-bold text-lg">741741</p>
              <p className="text-white text-sm font-medium">Crisis Text Line</p>
              <p className="text-slate-400 text-xs">Text HOME to connect</p>
            </div>
            <div className="rounded-lg p-4 bg-slate-700/50">
              <p className="text-violet-400 font-bold text-lg">911</p>
              <p className="text-white text-sm font-medium">
                Emergency Services
              </p>
              <p className="text-slate-400 text-xs">For immediate danger</p>
            </div>
          </div>
        </div>
      </section>

      {/* Disclaimer */}
      <section className="max-w-4xl mx-auto px-4 pb-20">
        <div className="border border-slate-700 rounded-xl p-6">
          <h3 className="text-slate-300 font-medium text-sm mb-2">
            Important Notice
          </h3>
          <p className="text-slate-500 text-xs leading-relaxed">
            Aura AI is designed to provide emotional support and guidance but
            does not constitute professional medical or psychological treatment.
            It is not a replacement for licensed therapy. If you are experiencing
            a mental health crisis, please contact emergency services or a
            licensed mental health professional immediately. You must be 18 years
            or older to use this service.
          </p>
        </div>
      </section>
    </div>
  );
}
