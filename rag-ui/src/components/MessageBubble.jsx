export default function MessageBubble({ msg }) {
  const isUser = msg.role === "user";

  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: isUser ? "flex-end" : "flex-start" }}>
      <div
        style={{
          maxWidth: "80%",
          padding: "10px 14px",
          borderRadius: isUser ? "16px 16px 4px 16px" : "16px 16px 16px 4px",
          background: isUser ? "#2563eb" : "#ffffff",
          color: isUser ? "#ffffff" : "#111827",
          fontSize: 14,
          lineHeight: 1.6,
          border: isUser ? "none" : "1px solid #e5e7eb",
          whiteSpace: "pre-wrap",
        }}
      >
        {msg.text}
      </div>

      {msg.sources && msg.sources.length > 0 && (
        <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginTop: 6 }}>
          {msg.sources.map((s, i) => (
            <span
              key={i}
              title={s.url || s.source}
              style={{
                fontSize: 11,
                padding: "2px 8px",
                borderRadius: 10,
                background: "#f3f4f6",
                color: "#6b7280",
                fontFamily: "monospace",
                border: "1px solid #e5e7eb",
                cursor: s.url ? "pointer" : "default",
              }}
              onClick={() => s.url && window.open(s.url, "_blank")}
            >
              {s.source}
            </span>
          ))}
        </div>
      )}
    </div>
  );
}
