import { readFileSync } from "fs";
import path from "path";

export default function PrivacyPage() {
  // Read the privacy policy markdown
  let content = "";
  try {
    content = readFileSync(
      path.join(/*turbopackIgnore: true*/ process.cwd(), "PRIVACY_POLICY.md"),
      "utf-8"
    );
  } catch {
    content = "Privacy policy not found.";
  }

  // Simple markdown-to-HTML conversion for the privacy policy
  const lines = content.split("\n");
  const htmlLines = lines.map((line, i) => {
    // Skip the first meta-line
    if (i === 0 && line.startsWith("Of course")) return null;

    // Horizontal rules
    if (line.trim() === "***" || line.trim() === "---")
      return <hr key={i} className="border-slate-700 my-6" />;

    // H2
    if (line.startsWith("## "))
      return (
        <h2
          key={i}
          className="text-xl font-bold text-white mt-8 mb-4"
        >
          {line.replace("## ", "")}
        </h2>
      );

    // H3
    if (line.startsWith("### "))
      return (
        <h3
          key={i}
          className="text-lg font-semibold text-white mt-6 mb-3"
        >
          {line.replace("### ", "")}
        </h3>
      );

    // Bold text lines
    if (line.startsWith("**") && line.endsWith("**"))
      return (
        <p key={i} className="text-slate-200 font-medium my-2">
          {line.replace(/\*\*/g, "")}
        </p>
      );

    // List items
    if (line.startsWith("* "))
      return (
        <li key={i} className="text-slate-400 text-sm ml-4 my-1 list-disc">
          <span
            dangerouslySetInnerHTML={{
              __html: line
                .replace("* ", "")
                .replace(/\*\*(.*?)\*\*/g, '<span class="text-slate-200 font-medium">$1</span>'),
            }}
          />
        </li>
      );

    // Empty lines
    if (line.trim() === "") return <div key={i} className="h-2" />;

    // Regular text
    return (
      <p key={i} className="text-slate-400 text-sm my-1">
        <span
          dangerouslySetInnerHTML={{
            __html: line.replace(
              /\*\*(.*?)\*\*/g,
              '<span class="text-slate-200 font-medium">$1</span>'
            ),
          }}
        />
      </p>
    );
  });

  return (
    <div className="max-w-3xl mx-auto px-4 py-12 pb-20">
      <div className="bg-slate-800 border border-slate-700 rounded-xl p-8">
        {htmlLines}
      </div>
    </div>
  );
}
