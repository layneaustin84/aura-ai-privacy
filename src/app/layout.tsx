import type { Metadata } from "next";
import "./globals.css";
import Navbar from "@/components/Navbar";
import CrisisBanner from "@/components/CrisisBanner";

export const metadata: Metadata = {
  title: "Aura AI - Your Safe Space for Emotional Support",
  description:
    "AI-powered emotional support companion providing empathetic, non-judgmental therapeutic guidance. Available 24/7.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className="h-full antialiased"
    >
      <body className="min-h-full flex flex-col bg-slate-900 text-slate-100">
        <Navbar />
        <main className="flex-1 flex flex-col">{children}</main>
        <CrisisBanner />
      </body>
    </html>
  );
}
