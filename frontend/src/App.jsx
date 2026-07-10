// frontend/src/App.jsx
import { useState } from 'react';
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
        <h2 style={{ margin: "0 0 16px" }}>Low Stock Alerts</h2>
        <AlertPanel alerts={alerts} />
      </div>
    </div>
  );
}

export default App;