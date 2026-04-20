export default function MessageBubble({ message }) {
  const { text, sender } = message;

  if (sender === "user") {
    return (
      <div className="flex justify-end">
        <div className="bg-indigo-600 text-white text-sm px-4 py-2.5 rounded-2xl rounded-br-sm max-w-xs leading-relaxed shadow">
          {text}
        </div>
      </div>
    );
  }

  if (sender === "question") {
    return (
      <div className="flex items-start gap-3">
        <div className="w-7 h-7 rounded-full bg-indigo-900 flex items-center justify-center text-xs font-bold text-indigo-300 shrink-0 mt-0.5">
          C
        </div>
        <div className="bg-gray-800 border border-gray-700 text-white text-sm px-4 py-3 rounded-2xl rounded-tl-sm max-w-md leading-relaxed shadow">
          {text}
        </div>
      </div>
    );
  }

  if (sender === "result") {
    return (
      <div className="flex items-start gap-3">
        <div className="w-7 h-7 rounded-full bg-green-900 flex items-center justify-center text-xs shrink-0 mt-0.5">
          ✅
        </div>
        <div className="bg-gray-900 border border-green-700/40 text-white text-sm px-4 py-3 rounded-2xl rounded-tl-sm max-w-lg leading-relaxed shadow whitespace-pre-line">
          {text}
        </div>
      </div>
    );
  }

  // AI chat reply purple accent, supports line breaks and bullet points
  if (sender === "ai") {
    return (
      <div className="flex items-start gap-3">
        <div className="w-7 h-7 rounded-full bg-purple-900 flex items-center justify-center text-xs font-bold text-purple-300 shrink-0 mt-0.5">
          C
        </div>
        <div className="bg-gray-900 border border-purple-800/40 text-gray-100 text-sm px-4 py-3 rounded-2xl rounded-tl-sm max-w-2xl leading-relaxed shadow">
          {/* Render line breaks and preserve spacing from Claude's response */}
          {text.split("\n").map((line, i) => (
            <span key={i}>
              {line}
              {i < text.split("\n").length - 1 && <br />}
            </span>
          ))}
        </div>
      </div>
    );
  }

  // Default: generic bot message
  return (
    <div className="flex items-start gap-3">
      <div className="w-7 h-7 rounded-full bg-indigo-900 flex items-center justify-center text-xs font-bold text-indigo-300 shrink-0 mt-0.5">
        C
      </div>
      <div className="bg-gray-800 text-gray-200 text-sm px-4 py-2.5 rounded-2xl rounded-tl-sm max-w-md leading-relaxed shadow">
        {text}
      </div>
    </div>
  );
}
