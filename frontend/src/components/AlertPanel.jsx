// frontend/src/components/AlertPanel.jsx
export default function AlertPanel({ alerts, isRefreshing }) {
  // Loading shimmer state
  if (isRefreshing && alerts.length === 0) {
    return (
      <div className="alerts-list">
        {[1, 2, 3].map(i => (
          <div key={i} className="shimmer-card">
            <div className="shimmer-line medium" />
            <div className="shimmer-line short" style={{ marginTop: '10px' }} />
            <div className="shimmer-line full" style={{ marginTop: '12px' }} />
          </div>
        ))}
      </div>
    );
  }

  // Empty / all-clear state
  if (!alerts || alerts.length === 0) {
    return (
      <div className="alerts-list">
        <div className="empty-state">
          <div className="empty-state-icon">✅</div>
          <div className="empty-state-title">All Systems Nominal</div>
          <div className="empty-state-subtitle">
            No low-stock alerts at this time.<br />
            AI monitoring is active and watching your inventory.
          </div>
          <div style={{
            marginTop: '16px',
            padding: '8px 16px',
            background: 'rgba(6,255,165,0.08)',
            border: '1px solid rgba(6,255,165,0.2)',
            borderRadius: '20px',
            fontSize: '11px',
            color: 'var(--accent-success)',
            fontFamily: 'var(--font-mono)',
          }}>
            ● MONITORING ACTIVE
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="alerts-list">
      {alerts.map((item, index) => {
        const isCritical = item.stock < item.reorder_threshold * 0.5;
        const severity = isCritical ? 'critical' : 'warning';
        const stockPercent = Math.min(100, Math.round((item.stock / item.reorder_threshold) * 100));

        return (
          <div
            key={index}
            id={`alert-card-${index}`}
            className={`alert-card ${severity}`}
          >
            {/* Top row */}
            <div className="alert-top-row">
              <div>
                <div className="alert-product-name">{item.name}</div>
                <div className="alert-sku">SKU #{String(item.id || index + 1).padStart(4, '0')}</div>
              </div>
              <div className={`alert-badge ${severity}`}>
                {isCritical ? '🔴 Critical' : '🟡 Warning'}
              </div>
            </div>

            {/* Stock progress */}
            <div className="alert-stock-info">
              <span>Stock: <strong style={{ color: isCritical ? 'var(--accent-danger)' : 'var(--accent-warning)' }}>
                {item.stock} units
              </strong></span>
              <span>Threshold: {item.reorder_threshold}</span>
            </div>

            <div className="stock-progress-bar">
              <div
                className={`stock-progress-fill ${severity}`}
                style={{ width: `${stockPercent}%` }}
              />
            </div>

            {/* Footer */}
            <div style={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              marginTop: '10px',
            }}>
              <span style={{
                fontSize: '10px',
                color: 'var(--text-muted)',
                fontFamily: 'var(--font-mono)',
              }}>
                {stockPercent}% of reorder level
              </span>
              <span style={{
                fontSize: '10px',
                padding: '2px 8px',
                borderRadius: '20px',
                background: isCritical
                  ? 'rgba(255,71,87,0.08)'
                  : 'rgba(255,165,2,0.08)',
                color: isCritical ? 'var(--accent-danger)' : 'var(--accent-warning)',
                fontFamily: 'var(--font-mono)',
                border: isCritical
                  ? '1px solid rgba(255,71,87,0.2)'
                  : '1px solid rgba(255,165,2,0.2)',
              }}>
                {isCritical ? 'Order immediately' : 'Schedule reorder'}
              </span>
            </div>
          </div>
        );
      })}
    </div>
  );
}