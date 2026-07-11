// frontend/src/App.jsx
import { useState, useEffect } from 'react';
import ChatBox from './components/ChatBox';
import AlertPanel from './components/AlertPanel';
import './App.css';

function App() {
  const [alerts, setAlerts] = useState([]);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(new Date());
  const [activeNav, setActiveNav] = useState('dashboard');
  const [activeSidebar, setActiveSidebar] = useState('alerts');

  const fetchAlerts = async () => {
    setIsRefreshing(true);
    try {
      const res = await fetch("http://localhost:3000/api/inventory/low-stock");
      const data = await res.json();
      setAlerts(data.products || []);
      setLastUpdated(new Date());
    } catch (error) {
      console.error("Failed to fetch alerts");
    } finally {
      setIsRefreshing(false);
    }
  };

  useEffect(() => {
    fetchAlerts();
    const interval = setInterval(fetchAlerts, 30000);
    return () => clearInterval(interval);
  }, []);

  const formatTime = (date) =>
    date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', second: '2-digit' });

  const criticalCount = alerts.filter(a => a.stock < a.reorder_threshold * 0.5).length;
  const warningCount = alerts.length - criticalCount;

  return (
    <div className="app-container">
      {/* ── Top Navbar ── */}
      <nav className="navbar">
        <div className="navbar-brand">
          <div className="brand-logo">
            <span>📈</span>
          </div>
          <div>
            <div className="brand-name">StockSense AI</div>
            <div className="brand-tagline">Intelligent Inventory Intelligence</div>
          </div>
        </div>

        <div className="navbar-center">
          {['Dashboard', 'Analytics', 'Forecast', 'Reports'].map(tab => (
            <button
              key={tab}
              id={`nav-tab-${tab.toLowerCase()}`}
              className={`nav-tab ${activeNav === tab.toLowerCase() ? 'active' : ''}`}
              onClick={() => setActiveNav(tab.toLowerCase())}
            >
              {tab}
            </button>
          ))}
        </div>

        <div className="navbar-right">
          <div className="status-indicator">
            <div className="status-dot" />
            <span>System Online</span>
          </div>
          <button
            id="refresh-btn"
            className="refresh-btn"
            onClick={fetchAlerts}
            disabled={isRefreshing}
          >
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"
              style={{ animation: isRefreshing ? 'spin 1s linear infinite' : 'none' }}>
              <path d="M21 2v6h-6" /><path d="M3 12a9 9 0 0 1 15-6.7L21 8" />
              <path d="M3 22v-6h6" /><path d="M21 12a9 9 0 0 1-15 6.7L3 16" />
            </svg>
            {isRefreshing ? 'Syncing...' : 'Refresh'}
          </button>
        </div>
      </nav>

      {/* ── Sidebar ── */}
      <aside className="sidebar">
        <div className="sidebar-section-label">Navigation</div>

        {[
          { id: 'alerts', icon: '🚨', label: 'Stock Alerts', badge: alerts.length || null },
          { id: 'inventory', icon: '📦', label: 'Inventory' },
          { id: 'forecast', icon: '📊', label: 'AI Forecast' },
          { id: 'trends', icon: '📈', label: 'Trends' },
        ].map(item => (
          <div
            key={item.id}
            id={`sidebar-${item.id}`}
            className={`sidebar-item ${activeSidebar === item.id ? 'active' : ''}`}
            onClick={() => setActiveSidebar(item.id)}
          >
            <span className="item-icon">{item.icon}</span>
            {item.label}
            {item.badge != null && (
              <span className="item-badge">{item.badge}</span>
            )}
          </div>
        ))}

        <div className="sidebar-section-label" style={{ marginTop: '8px' }}>AI Tools</div>

        {[
          { id: 'agent', icon: '🤖', label: 'AI Agent' },
          { id: 'insights', icon: '💡', label: 'Insights' },
          { id: 'reports', icon: '📋', label: 'Reports' },
          { id: 'settings', icon: '⚙️', label: 'Settings' },
        ].map(item => (
          <div
            key={item.id}
            id={`sidebar-${item.id}`}
            className={`sidebar-item ${activeSidebar === item.id ? 'active' : ''}`}
            onClick={() => setActiveSidebar(item.id)}
          >
            <span className="item-icon">{item.icon}</span>
            {item.label}
          </div>
        ))}

        {/* Footer info */}
        <div style={{ marginTop: 'auto', padding: '12px', borderTop: '1px solid var(--border-subtle)' }}>
          <div style={{ fontSize: '10px', color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
            Last sync
          </div>
          <div style={{ fontSize: '11px', color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)', marginTop: '2px' }}>
            {formatTime(lastUpdated)}
          </div>
        </div>
      </aside>

      {/* ── Main Content ── */}
      <div className="main-content">
        {/* AI Chat Panel */}
        <div className="chat-panel">
          <div className="chat-header">
            <div className="chat-header-icon">🤖</div>
            <div>
              <div className="chat-header-title">AI Inventory Assistant</div>
              <div className="chat-header-subtitle">Powered by LangChain · RAG Enabled</div>
            </div>
          </div>
          <ChatBox />
        </div>

        {/* Alerts / Dashboard Panel */}
        <div className="alerts-panel">
          <div className="alerts-header">
            <div className="alerts-title-row">
              <div className="alerts-title">
                <span>⚡</span>
                <span>Live Alerts</span>
                {alerts.length > 0 && (
                  <span className="alert-count-badge">{alerts.length}</span>
                )}
              </div>
            </div>
            <div className="alerts-meta">
              Auto-sync every 30s · {formatTime(lastUpdated)}
            </div>
          </div>

          {/* Quick Stats */}
          <div className="stats-row">
            <div className="stat-card">
              <div className="stat-label">Critical</div>
              <div className="stat-value danger">{criticalCount}</div>
              <div className="stat-trend">Items below 50% threshold</div>
            </div>
            <div className="stat-card">
              <div className="stat-label">Warning</div>
              <div className="stat-value warning">{warningCount}</div>
              <div className="stat-trend">Items need reorder</div>
            </div>
            <div className="stat-card">
              <div className="stat-label">Total SKUs</div>
              <div className="stat-value primary">{alerts.length}</div>
              <div className="stat-trend">Flagged for action</div>
            </div>
            <div className="stat-card">
              <div className="stat-label">AI Score</div>
              <div className="stat-value success">98%</div>
              <div className="stat-trend">Prediction accuracy</div>
            </div>
          </div>

          <AlertPanel alerts={alerts} isRefreshing={isRefreshing} />
        </div>
      </div>

      <style>{`
        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
      `}</style>
    </div>
  );
}

export default App;