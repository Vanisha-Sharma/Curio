import { useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";
import ProgressBar from "./ProgressBar";
import InputBar from "./InputBar";

export default function ChatWindow({
  messages, onAnswer, loading, started, finished,
  progress, onStart, chatInput, setChatInput, onSendChat, chatLoading
}) {
  const bottomRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  // Auto-focus chat input when assessment finishes
  useEffect(() => {
    if (finished) inputRef.current?.focus();
  }, [finished]);

  const lastMessage = messages[messages.length - 1];
  const showAnswerButtons = started && !finished && !loading && lastMessage?.sender === "question";

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      onSendChat();
    }
  };

  return (
    <main className="flex-1 flex flex-col h-full bg-gray-950 overflow-hidden">

      {/* Progress bar — only during assessment */}
      {started && !finished && (
        <ProgressBar done={progress.done} total={progress.total} percentage={progress.percentage} />
      )}

      {/* Chat mode header — shown after assessment */}
      {finished && (
        <div className="px-6 py-3 border-b border-gray-800 bg-gray-900/50 flex items-center gap-2">
          <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse" />
          <span className="text-xs text-gray-400">Assessment complete — ask Curio anything about your career</span>
        </div>
      )}

      {/* Message area */}
      <div className="flex-1 overflow-y-auto px-6 py-6 space-y-4">
        {!started && (
          <div className="flex flex-col items-center justify-center h-full gap-6 text-center">
            <div>
              <p className="text-4xl font-bold text-white mb-2 tracking-tight">Welcome to Curio 🌟</p>
              <p className="text-gray-400 text-base max-w-sm leading-relaxed">
                Discover the right stream and career path for you — in your language.
              </p>
            </div>
            <button
              onClick={onStart}
              className="bg-indigo-600 hover:bg-indigo-500 text-white px-6 py-3 rounded-xl font-medium text-sm transition-all duration-150 active:scale-95 shadow-lg shadow-indigo-900/40"
            >
              Begin Career Assessment →
            </button>
            <p className="text-xs text-gray-600">18 questions · ~5 minutes · Free</p>
          </div>
        )}

        {messages.map((msg) => (
          <MessageBubble key={msg.id} message={msg} onSendChat={onSendChat} />
        ))}

        {/* Likert scale buttons — only during assessment */}
        {showAnswerButtons && <InputBar onAnswer={onAnswer} />}

        {/* Assessment loading indicator */}
        {loading && !finished && (
          <div className="flex items-center gap-2 text-gray-500 text-sm px-2">
            <span className="flex gap-1">
              <span className="w-1.5 h-1.5 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
              <span className="w-1.5 h-1.5 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
              <span className="w-1.5 h-1.5 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
            </span>
            <span>Curio is thinking…</span>
          </div>
        )}

        {/* AI chat loading indicator */}
        {chatLoading && (
          <div className="flex items-center gap-2 text-gray-500 text-sm px-2">
            <span className="flex gap-1">
              <span className="w-1.5 h-1.5 bg-purple-500 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
              <span className="w-1.5 h-1.5 bg-purple-500 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
              <span className="w-1.5 h-1.5 bg-purple-500 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
            </span>
            <span>Curio is answering…</span>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* FREE CHAT INPUT appears after assessment is done */}
      {finished && (
        <div className="px-4 py-4 border-t border-gray-800 bg-gray-900/30">
          {/* Quick prompt suggestions */}
          <div className="flex flex-wrap gap-2 mb-3">
            {[
              "Give me a roadmap for my top career",
              "What exams do I need to prepare for?",
              "What if I want a non-traditional career?",
              "My parents want me to do engineering"
            ].map((suggestion) => (
              <button
                key={suggestion}
                onClick={() => onSendChat(suggestion)}
                disabled={chatLoading}
                className="text-xs text-indigo-300 border border-indigo-800 hover:bg-indigo-900/40 px-3 py-1.5 rounded-full transition-all duration-150 disabled:opacity-40"
              >
                {suggestion}
              </button>
            ))}
          </div>

          {/* Text input row */}
          <div className="flex gap-2 items-end">
            <textarea
              ref={inputRef}
              value={chatInput}
              onChange={(e) => setChatInput(e.target.value)}
              onKeyDown={handleKeyDown}
              disabled={chatLoading}
              placeholder="Ask about careers, roadmaps, colleges, exams…"
              rows={1}
              className="flex-1 bg-gray-800 border border-gray-700 text-white text-sm placeholder-gray-500 px-4 py-2.5 rounded-xl resize-none focus:outline-none focus:border-indigo-500 transition-colors disabled:opacity-40"
              style={{ minHeight: "42px", maxHeight: "120px" }}
              onInput={(e) => {
                e.target.style.height = "auto";
                e.target.style.height = Math.min(e.target.scrollHeight, 120) + "px";
              }}
            />
            <button
              onClick={() => onSendChat()}
              disabled={chatLoading || !chatInput.trim()}
              className="bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 disabled:cursor-not-allowed text-white px-4 py-2.5 rounded-xl text-sm font-medium transition-all duration-150 active:scale-95 shrink-0"
            >
              Send
            </button>
          </div>
          <p className="text-xs text-gray-600 mt-2 px-1">Press Enter to send · Shift+Enter for new line</p>
        </div>
      )}
    </main>
  );
}
