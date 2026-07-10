// frontend/src/components/AlertPanel.jsx
export default function AlertPanel({ alerts }) {
  if (!alerts || alerts.length === 0) {
    return <p style={{ color: "#666" }}>No low stock items at the moment.</p>;
  }

  return (
    <div>
      {alerts.map((item, index) => (
        <div key={index} style={{
          background: "#fff3cd",
          border: "1px solid #ffeaa7",
          padding: "12px",
          marginBottom: "10px",
          borderRadius: "8px"
        }}>
          <strong>{item.name}</strong><br />
          Stock: {item.stock} | Threshold: {item.reorder_threshold}
        </div>
      ))}
    </div>
  );
}