import { useState } from "react";

export default function InputBar({ onSend, disabled }) {
  const [value, setValue] = useState("");

  function handleSend() {
    const q = value.trim();
    if (!q || disabled) return;
    onSend(q);
    setValue("");
  }

  function handleKeyDown(e) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  }

  return (
    <div style={{ display: "flex", gap: 8 }}>
      <textarea
        value={value}
        onChange={(e) => setValue(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Ask a question about your documents... (Enter to send)"
        disabled={disabled}
        rows={2}
        style={{
          flex: 1,
          padding: "10px 14px",
          fontSize: 14,
          borderRadius: 10,
          border: "1px solid #d1d5db",
          outline: "none",
          resize: "none",
          fontFamily: "inherit",
          background: disabled ? "#f9fafb" : "#fff",
          color: "#111827",
        }}
      />
      <button
        onClick={handleSend}
        disabled={disabled || !value.trim()}
        style={{
          padding: "0 20px",
          borderRadius: 10,
          border: "none",
          background: disabled || !value.trim() ? "#d1d5db" : "#2563eb",
          color: "#fff",
          fontSize: 14,
          fontWeight: 500,
          cursor: disabled || !value.trim() ? "not-allowed" : "pointer",
          transition: "background 0.15s",
        }}
      >
        Send
      </button>
    </div>
  );
}
