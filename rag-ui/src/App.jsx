import { useState } from "react";
import ChatWindow from "./components/ChatWindow";
import InputBar from "./components/InputBar";
import UploadPanel from "./components/UploadPanel";
import { askQuestion } from "./api";

export default function App() {
  const [messages, setMessages] = useState([
    {
      role: "bot",
      text: "Hi! I can answer questions about your uploaded documents. Upload a file or ask a question to get started.",
      sources: [],
    },
  ]);
  const [loading, setLoading] = useState(false);

  async function handleSend(question) {
    setMessages((prev) => [...prev, { role: "user", text: question, sources: [] }]);
    setLoading(true);

    try {
      const { answer, sources } = await askQuestion(question);
      setMessages((prev) => [...prev, { role: "bot", text: answer, sources }]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "bot", text: "Something went wrong. Is the backend running?", sources: [] },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ maxWidth: 760, margin: "0 auto", padding: "24px 16px", fontFamily: "sans-serif" }}>
      <h1 style={{ fontSize: 20, fontWeight: 600, marginBottom: 4 }}>Doc Q&A</h1>
      <p style={{ fontSize: 13, color: "#666", marginBottom: 20 }}>
        Powered by Groq + Llama 3.3 · {" "}
        <a href="http://localhost:8000/docs" target="_blank" rel="noreferrer" style={{ color: "#3b82f6" }}>
          API docs
        </a>
      </p>
      <UploadPanel />
      <ChatWindow messages={messages} loading={loading} />
      <InputBar onSend={handleSend} disabled={loading} />
    </div>
  );
}
