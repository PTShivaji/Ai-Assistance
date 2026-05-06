import { useState } from "react";
import "./App.css";

export default function App() {
  const [file, setFile] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const API_URL = "http://127.0.0.1:8000";

  const uploadFile = async () => {
    if (!file) return alert("Select a PDF");

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);

    try {
      const res = await fetch(`${API_URL}/upload`, {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      alert(data.message || data.error);
    } catch {
      alert("Upload failed");
    }

    setLoading(false);
  };

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMsg = { role: "user", content: input };
    setMessages((prev) => [...prev, userMsg]);

    setInput("");
    setLoading(true);

    try {
      const res = await fetch(
        `${API_URL}/ask?query=${encodeURIComponent(input)}`
      );
      const data = await res.json();

      const botMsg = {
        role: "assistant",
        content: data.answer || data.error || "No response",
      };

      setMessages((prev) => [...prev, botMsg]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Server error" },
      ]);
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <div className="card">
        <h1>🤖 AI Assistant</h1>

        {/* Upload */}
        <div className="upload">
          <input
            type="file"
            onChange={(e) => setFile(e.target.files[0])}
          />
          <button onClick={uploadFile}>Upload</button>
        </div>

        {/* Chat */}
        <div className="chat">
          {messages.map((msg, i) => (
            <div
              key={i}
              className={`bubble ${
                msg.role === "user" ? "user" : "bot"
              }`}
            >
              <pre>{msg.content}</pre>
            </div>
          ))}
          {loading && <div className="loader">Thinking...</div>}
        </div>

        {/* Input */}
        <div className="input">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about your resume..."
          />
          <button onClick={sendMessage}>Send</button>
        </div>
      </div>
    </div>
  );
}