// frontend/src/components/AlertPanel.jsx
export default function AlertPanel({ alerts }) {
  if (!alerts || alerts.length === 0) {
    return (
      <div style={{ 
        padding: "20px", 
        background: "#d4edda", 
        color: "#155724", 
        borderRadius: "8px",
        textAlign: "center"
      }}>
        ✅ No low stock items at the moment.
      </div>
    );
  }

  return (
    <div>
      {alerts.map((item, index) => {
        const isCritical = item.stock < (item.reorder_threshold * 0.5);
        
        return (
          <div 
            key={index} 
            style={{
              background: isCritical ? "#f8d7da" : "#fff3cd",
              border: isCritical ? "1px solid #f5c6cb" : "1px solid #ffeaa7",
              padding: "14px",
              marginBottom: "12px",
              borderRadius: "8px"
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <strong>{item.name}</strong>
              <span style={{ 
                background: isCritical ? "#dc3545" : "#ffc107", 
                color: "white", 
                padding: "2px 8px", 
                borderRadius: "4px",
                fontSize: "12px"
              }}>
                {isCritical ? "Critical" : "Warning"}
              </span>
            </div>
            
            <div style={{ marginTop: "8px", fontSize: "14px" }}>
              <strong>Stock:</strong> {item.stock} units &nbsp;&nbsp;
              <strong>Threshold:</strong> {item.reorder_threshold}
            </div>
          </div>
        );
      })}
    </div>
  );
}