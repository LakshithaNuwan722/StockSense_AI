// frontend/src/components/ChatBox.jsx
import { useState } from 'react';
import axios from 'axios';

export default function ChatBox() {
  const [messages, setMessages] = useState([
    { role: "assistant", text: "Hi! Ask me about your inventory — stock levels, forecasts, or reports." }
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage = { role: "user", text: input };
    setMessages(prev => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const { data } = await axios.post("http://localhost:3000/api/chat", {
        query: input
      });

      setMessages(prev => [...prev, { role: "assistant", text: data.answer }]);
    } catch (error) {
      setMessages(prev => [...prev, { 
        role: "assistant", 
        text: "Sorry, I couldn't reach the server. Please try again." 
      }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", height: "100%" }}>
      <div style={{ flex: 1, overflowY: "auto", padding: "12px" }}>
        {messages.map((msg, index) => (
          <div key={index} style={{ 
            display: "flex", 
            justifyContent: msg.role === "user" ? "flex-end" : "flex-start",
            marginBottom: "8px" 
          }}>
            <span style={{
              background: msg.role === "user" ? "#2563eb" : "#f0f0f0",
              color: msg.role === "user" ? "white" : "#1a1a1a",
              padding: "8px 14px",
              borderRadius: "16px",
              maxWidth: "75%",
              fontSize: "14px",
              lineHeight: "1.6"
            }}>
              {msg.text}
            </span>
          </div>
        ))}
        {loading && <div style={{ color: "#888", fontSize: "13px" }}>Thinking...</div>}
      </div>

      <div style={{ display: "flex", gap: "8px", padding: "12px", borderTop: "1px solid #eee" }}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          placeholder="Ask about your inventory..."
          style={{ flex: 1, padding: "10px 14px", borderRadius: "8px", border: "1px solid #ccc" }}
        />
        <button 
          onClick={sendMessage}
          style={{ padding: "10px 20px", background: "#2563eb", color: "white", border: "none", borderRadius: "8px", cursor: "pointer" }}
        >
          Send
        </button>
      </div>
    </div>
  );
}