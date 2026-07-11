// frontend/src/components/ChatBox.jsx
import { useState, useRef, useEffect } from 'react';
import axios from 'axios';

const QUICK_PROMPTS = [
  'Low stock summary',
  'Top 5 critical items',
  'Reorder suggestions',
  'Forecast next week',
  'Sales trend analysis',
];

function formatTime(date) {
  return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
}

export default function ChatBox() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: '👋 Hello! I\'m your AI inventory analyst. I can help you with:\n\n• **Stock level analysis** and alerts\n• **Demand forecasting** and trends\n• **Reorder recommendations** based on historical data\n• **Inventory reports** and insights\n\nWhat would you like to explore?',
      time: new Date(),
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const sendMessage = async (text) => {
    const query = text || input.trim();
    if (!query) return;

    const userMessage = { role: 'user', text: query, time: new Date() };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const { data } = await axios.post('http://localhost:3000/api/chat', { query });
      setMessages(prev => [...prev, {
        role: 'assistant',
        text: data.answer,
        time: new Date(),
      }]);
    } catch (error) {
      setMessages(prev => [...prev, {
        role: 'assistant',
        text: '⚠️ Unable to reach the AI engine. Please check the backend connection and try again.',
        time: new Date(),
        isError: true,
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  // Render message text with basic markdown-like formatting
  const renderText = (text) => {
    const lines = text.split('\n');
    return lines.map((line, i) => {
      // Bold text **text**
      const parts = line.split(/\*\*(.*?)\*\*/g);
      return (
        <span key={i}>
          {parts.map((part, j) =>
            j % 2 === 1 ? <strong key={j}>{part}</strong> : part
          )}
          {i < lines.length - 1 && <br />}
        </span>
      );
    });
  };

  return (
    <>
      {/* Messages */}
      <div className="chat-messages">
        {messages.map((msg, index) => (
          <div key={index} className={`message-wrapper ${msg.role}`}>
            <div className={`message-avatar ${msg.role}`}>
              {msg.role === 'assistant' ? '🤖' : '👤'}
            </div>
            <div>
              <div className={`message-bubble ${msg.role} ${msg.isError ? 'error' : ''}`}
                style={msg.isError ? { borderColor: 'rgba(255,71,87,0.3)', background: 'rgba(255,71,87,0.05)' } : {}}>
                {renderText(msg.text)}
              </div>
              <div className="message-time">{formatTime(msg.time)}</div>
            </div>
          </div>
        ))}

        {loading && (
          <div className="message-wrapper assistant">
            <div className="message-avatar ai">🤖</div>
            <div>
              <div className="ai-thinking">
                <div className="ai-thinking-pulse" />
                <span>Analyzing inventory data...</span>
              </div>
              <div className="typing-indicator" style={{ marginTop: '6px' }}>
                <div className="typing-dot" />
                <div className="typing-dot" />
                <div className="typing-dot" />
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="chat-input-area">
        <div className="chat-input-wrapper">
          <input
            id="chat-input"
            className="chat-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask about inventory, stock levels, or forecasts..."
            disabled={loading}
            autoComplete="off"
          />
          <button
            id="send-btn"
            className="send-btn"
            onClick={() => sendMessage()}
            disabled={loading || !input.trim()}
            title="Send message"
          >
            ➤
          </button>
        </div>

        <div className="quick-prompts">
          {QUICK_PROMPTS.map((prompt, i) => (
            <button
              key={i}
              id={`quick-prompt-${i}`}
              className="quick-prompt-btn"
              onClick={() => sendMessage(prompt)}
              disabled={loading}
            >
              {prompt}
            </button>
          ))}
        </div>
      </div>
    </>
  );
}