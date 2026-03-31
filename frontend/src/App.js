import { useState, useCallback } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";

const API = "http://localhost:5000/api";

export default function App() {
  const [language, setLanguage] = useState("English");
  const [messages, setMessages] = useState([]);
  const [progress, setProgress] = useState({ done: 0, total: 18, percentage: 0 });
  const [started, setStarted] = useState(false);
  const [finished, setFinished] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  // NEW STATES
  const [chatHistory, setChatHistory] = useState([]);
  const [chatInput, setChatInput] = useState("");
  const [chatLoading, setChatLoading] = useState(false);

  const addMessage = useCallback((text, sender) => {
    setMessages(prev => [...prev, { text, sender, id: Date.now() + Math.random() }]);
  }, []);

  const startSession = useCallback(async (lang) => {
    setLoading(true);
    setMessages([]);
    setFinished(false);
    setResult(null);
    setProgress({ done: 0, total: 18, percentage: 0 });

    try {
      const res = await fetch(`${API}/start`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ language: lang }),
      });
      const data = await res.json();
      addMessage(data.message, "bot");

      const qRes = await fetch(`${API}/question`);
      const qData = await qRes.json();
      if (!qData.done) {
        addMessage(qData.question.text, "question");
        setProgress(qData.progress);
      }

      setStarted(true);
    } catch {
      addMessage("⚠️ Could not connect to backend. Make sure Flask is running on port 5000.", "bot");
    }
    setLoading(false);
  }, [addMessage]);

  const submitAnswer = useCallback(async (score) => {
    addMessage(
      ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"][score - 1],
      "user"
    );
    setLoading(true);

    try {
      const res = await fetch(`${API}/answer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ answer: score }),
      });
      const data = await res.json();
      setProgress(data.progress);

      if (data.done) {
        setResult(data.result);
        setFinished(true);

        const r = data.result;
        const summaryMsg =
          `✅ Assessment complete!\n\n` +
          `🎯 Your top interests: ${r.riasec_full[r.top_type_1]} & ${r.riasec_full[r.top_type_2]}\n\n` +
          `📚 Recommended Stream: ${r.recommended_stream}\n\n` +
          `${r.stream_description}\n\n` +
          `💼 Top Career Options:\n${r.careers.slice(0, 5).map(c => `• ${c}`).join("\n")}`;

        addMessage(summaryMsg, "result");
      } else {
        addMessage(data.next_question.text, "question");
      }
    } catch {
      addMessage("⚠️ Error submitting answer. Please try again.", "bot");
    }
    setLoading(false);
  }, [addMessage]);

  // NEW CHAT FUNCTION
  const sendChatMessage = useCallback(async (text) => {
    const message = text || chatInput;
    if (!message.trim()) return;

    addMessage(message, "user");
    setChatInput("");
    setChatLoading(true);

    const historyForAPI = chatHistory.map(m => ({
      role: m.sender === "user" ? "user" : "assistant",
      content: m.text
    }));

    try {
      const res = await fetch(`${API}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message,
          history: historyForAPI,
          result,
          language  // NEW: Send current language for chat translation
        }),
      });

      const data = await res.json();

      if (data.error) {
        addMessage("⚠️ " + data.error, "bot");
      } else {
        addMessage(data.reply, "ai");

        setChatHistory(prev => [
          ...prev,
          { sender: "user", text: message },
          { sender: "ai", text: data.reply }
        ]);
      }
    } catch {
      addMessage("⚠️ Could not reach the AI. Check that Flask is running.", "bot");
    }

    setChatLoading(false);
  }, [chatInput, chatHistory, result, addMessage]);

  const handleReset = useCallback(async () => {
    await fetch(`${API}/reset`, { method: "POST" });
    setStarted(false);
    setFinished(false);
    setMessages([]);
    setResult(null);
    setProgress({ done: 0, total: 18, percentage: 0 });

    // RESET CHAT TOO
    setChatHistory([]);
    setChatInput("");
  }, []);

  return (
    <div className="flex h-screen bg-gray-950 text-white font-sans overflow-hidden">
      <Sidebar
        language={language}
        setLanguage={setLanguage}
        onStart={() => startSession(language)}
        onReset={handleReset}
        started={started}
        finished={finished}
        result={result}
      />
      <ChatWindow
        messages={messages}
        onAnswer={submitAnswer}
        loading={loading}
        started={started}
        finished={finished}
        progress={progress}
        onStart={() => startSession(language)}

        // NEW PROPS
        chatInput={chatInput}
        setChatInput={setChatInput}
        onSendChat={sendChatMessage}
        chatLoading={chatLoading}
      />
    </div>
  );
}