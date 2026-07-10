// frontend/src/App.jsx
import { useState, useEffect } from 'react';
import ChatBox from './components/ChatBox';
import AlertPanel from './components/AlertPanel';

function App() {
  const [alerts, setAlerts] = useState([]);

  const fetchAlerts = async () => {
    try {
      const res = await fetch("http://localhost:3000/api/inventory/low-stock");
      const data = await res.json();
      setAlerts(data.products || []);
    } catch (error) {
      console.error("Failed to fetch alerts");
    }
  };

  useEffect(() => {
    fetchAlerts(); // Load initially

    // Auto-refresh every 30 seconds
    const interval = setInterval(fetchAlerts, 30000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", height: "100vh" }}>
      {/* Left Side - Chat */}
      <div style={{ borderRight: "1px solid #eee", display: "flex", flexDirection: "column" }}>
        <h2 style={{ margin: 0, padding: "16px 20px", borderBottom: "1px solid #eee" }}>
          StockSense AI
        </h2>
        <ChatBox />
      </div>

      {/* Right Side - Dashboard */}
      <div style={{ padding: "20px", overflowY: "auto" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" }}>
          <h2 style={{ margin: 0 }}>Low Stock Alerts</h2>
          <button 
            onClick={fetchAlerts}
            style={{ 
              padding: "6px 14px", 
              background: "#2563eb", 
              color: "white", 
              border: "none", 
              borderRadius: "6px",
              cursor: "pointer"
            }}
          >
            Refresh
          </button>
        </div>
        
        <p style={{ color: "#666", fontSize: "13px", marginBottom: "16px" }}>
          Auto-refreshes every 30 seconds
        </p>

        <AlertPanel alerts={alerts} />
      </div>
    </div>
  );
}

export default App;