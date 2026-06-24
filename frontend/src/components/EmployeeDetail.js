import axios from 'axios';
import React, { useEffect, useState } from 'react';
import api from '../api';

function EmployeeDetail({ id, onClose }) {
  const [data, setData] = useState({});
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (id) {
      fetchRecommendations();
    }
  }, [id]);

  const fetchRecommendations = async () => {
    try {
      const response = await axios.get(`http://127.0.0.1:8000/api/employees/${id}/recommendation/`);
      setData(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching recommendations:', error);
      setLoading(false);
    }
  };

  if (!id) return null;

  if (loading) {
    return (
      <div style={overlayStyle}>
        <div style={modalStyle}>
          <p>Loading...</p>
        </div>
      </div>
    );
  }

  const getRiskColor = (category) => {
    if (category === 'High') return '#ff4444';
    if (category === 'Medium') return '#ffaa00';
    return '#00cc66';
  };

  return (
    <div style={overlayStyle} onClick={onClose}>
      <div style={modalStyle} onClick={(e) => e.stopPropagation()}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
          <h2 style={{ margin: 0 }}>Employee Risk Analysis</h2>
          <button onClick={onClose} style={closeButtonStyle}>×</button>
        </div>

        <div style={{ marginBottom: '20px' }}>
          <h3>{data.employee_name}</h3>
          <div style={{ display: 'flex', gap: '20px', marginTop: '10px' }}>
            <div>
              <strong>Risk Score:</strong> {(data.risk_score * 100).toFixed(1)}%
            </div>
            <div>
              <strong>Category:</strong>{' '}
              <span style={{
                padding: '4px 12px',
                borderRadius: '12px',
                backgroundColor: getRiskColor(data.risk_category),
                color: 'white',
                fontWeight: 'bold'
              }}>
                {data.risk_category}
              </span>
            </div>
            <div>
              <strong>Priority:</strong>{' '}
              <span style={{ color: data.priority === 'High' ? '#ff4444' : '#666' }}>
                {data.priority}
              </span>
            </div>
          </div>
        </div>

        <div style={{ marginBottom: '20px' }}>
          <h3 style={{ color: '#ff4444' }}>⚠️ Risk Factors</h3>
          {data.reasons && data.reasons.length > 0 ? (
            <ul style={{ lineHeight: '1.8' }}>
              {data.reasons.map((reason, index) => (
                <li key={index} style={{ marginBottom: '8px' }}>{reason}</li>
              ))}
            </ul>
          ) : (
            <p style={{ color: '#666' }}>No specific risk factors identified</p>
          )}
        </div>

        <div>
          <h3 style={{ color: '#667eea' }}>💡 Recommended Actions</h3>
          {data.recommendations && data.recommendations.length > 0 ? (
            <ul style={{ lineHeight: '1.8' }}>
              {data.recommendations.map((rec, index) => (
                <li key={index} style={{ marginBottom: '8px' }}>{rec}</li>
              ))}
            </ul>
          ) : (
            <p style={{ color: '#666' }}>No specific recommendations at this time</p>
          )}
        </div>

        <div style={{ marginTop: '30px', textAlign: 'right' }}>
          <button onClick={onClose} style={actionButtonStyle}>
            Close
          </button>
        </div>
      </div>
    </div>
  );
}

const overlayStyle = {
  position: 'fixed',
  top: 0,
  left: 0,
  right: 0,
  bottom: 0,
  backgroundColor: 'rgba(0, 0, 0, 0.5)',
  display: 'flex',
  justifyContent: 'center',
  alignItems: 'center',
  zIndex: 1000
};

const modalStyle = {
  backgroundColor: 'white',
  padding: '30px',
  borderRadius: '8px',
  maxWidth: '600px',
  maxHeight: '80vh',
  overflow: 'auto',
  boxShadow: '0 4px 6px rgba(0, 0, 0, 0.1)'
};

const closeButtonStyle = {
  background: 'none',
  border: 'none',
  fontSize: '32px',
  cursor: 'pointer',
  color: '#666',
  padding: '0',
  width: '32px',
  height: '32px',
  lineHeight: '32px'
};

const actionButtonStyle = {
  padding: '10px 24px',
  backgroundColor: '#667eea',
  color: 'white',
  border: 'none',
  borderRadius: '4px',
  cursor: 'pointer',
  fontSize: '14px'
};

export default EmployeeDetail;

