import { useState, useRef } from "react";
import { ingestFile } from "../api";

export default function UploadPanel() {
  const [status, setStatus] = useState(null); // null | "uploading" | "success" | "error"
  const [message, setMessage] = useState("");
  const [dragging, setDragging] = useState(false);
  const inputRef = useRef(null);

  async function handleFile(file) {
    if (!file) return;
    setStatus("uploading");
    setMessage(`Uploading ${file.name}...`);
    try {
      const result = await ingestFile(file);
      setStatus("success");
      setMessage(`✓ ${result.filename} indexed — ${result.chunks_indexed} chunks stored`);
    } catch (err) {
      setStatus("error");
      setMessage(`✗ Upload failed: ${err.response?.data?.detail || err.message}`);
    }
    setTimeout(() => setStatus(null), 5000);
  }

  function onDrop(e) {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
  }

  const bgColor = dragging ? "#eff6ff" : "#f9fafb";
  const borderColor = dragging ? "#3b82f6" : "#d1d5db";

  return (
    <div style={{ marginBottom: 16 }}>
      <div
        onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
        onDragLeave={() => setDragging(false)}
        onDrop={onDrop}
        onClick={() => inputRef.current?.click()}
        style={{
          border: `2px dashed ${borderColor}`,
          borderRadius: 10,
          padding: "16px 20px",
          background: bgColor,
          cursor: "pointer",
          textAlign: "center",
          transition: "all 0.15s",
        }}
      >
        <p style={{ margin: 0, fontSize: 13, color: "#6b7280" }}>
          {status === "uploading"
            ? "Uploading..."
            : "Drop a PDF, DOCX, or HTML file here, or click to browse"}
        </p>
        <p style={{ margin: "4px 0 0", fontSize: 11, color: "#9ca3af" }}>
          Supported: .pdf · .docx · .html
        </p>
        <input
          ref={inputRef}
          type="file"
          accept=".pdf,.docx,.html,.htm"
          style={{ display: "none" }}
          onChange={(e) => handleFile(e.target.files[0])}
        />
      </div>

      {status && (
        <p
          style={{
            margin: "8px 0 0",
            fontSize: 13,
            color: status === "success" ? "#16a34a" : status === "error" ? "#dc2626" : "#6b7280",
          }}
        >
          {message}
        </p>
      )}
    </div>
  );
}
