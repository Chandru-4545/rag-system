import { useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";

export default function ChatWindow({ messages, loading }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  return (
    <div
      style={{
        border: "1px solid #e5e7eb",
        borderRadius: 12,
        padding: 16,
        minHeight: 320,
        maxHeight: 480,
        overflowY: "auto",
        background: "#fafafa",
        marginBottom: 12,
        display: "flex",
        flexDirection: "column",
        gap: 12,
      }}
    >
      {messages.map((msg, i) => (
        <MessageBubble key={i} msg={msg} />
      ))}

      {loading && (
        <div style={{ display: "flex", gap: 6, alignItems: "center", paddingLeft: 4 }}>
          <span style={{ fontSize: 13, color: "#9ca3af" }}>Thinking</span>
          <span style={{ fontSize: 18, color: "#9ca3af", letterSpacing: 2 }}>···</span>
        </div>
      )}

      <div ref={bottomRef} />
    </div>
  );
}
