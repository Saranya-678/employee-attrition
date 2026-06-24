import React, { useEffect, useState } from 'react';
import api from '../api';

function EmployeeTable() {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedEmployee, setSelectedEmployee] = useState(null);

  useEffect(() => {
    fetchEmployees();
  }, []);

  const fetchEmployees = async () => {
    try {
      const response = await api.get('/api/employees/list/');
      setEmployees(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching employees:', error);
      setLoading(false);
    }
  };

  const getRiskColor = (risk) => {
    if (risk === 'High') return '#ff4444';
    if (risk === 'Medium') return '#ffaa00';
    return '#00cc66';
  };

  if (loading) {
    return <div>Loading employees...</div>;
  }

  return (
    <div style={{ padding: '20px' }}>
      <h2>Employee List</h2>
      <table style={{ 
        width: '100%', 
        borderCollapse: 'collapse',
        boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
      }}>
        <thead>
          <tr style={{ backgroundColor: '#667eea', color: 'white' }}>
            <th style={{ padding: '12px', textAlign: 'left' }}>Name</th>
            <th style={{ padding: '12px', textAlign: 'left' }}>Department</th>
            <th style={{ padding: '12px', textAlign: 'right' }}>Income</th>
            <th style={{ padding: '12px', textAlign: 'center' }}>Satisfaction</th>
            <th style={{ padding: '12px', textAlign: 'center' }}>Risk</th>
            <th style={{ padding: '12px', textAlign: 'center' }}>Actions</th>
          </tr>
        </thead>
        <tbody>
          {employees.map((emp, index) => (
            <tr 
              key={emp.id}
              style={{ 
                backgroundColor: index % 2 === 0 ? '#f9f9f9' : 'white',
                borderBottom: '1px solid #ddd'
              }}
            >
              <td style={{ padding: '12px' }}>{emp.full_name || emp.name}</td>
              <td style={{ padding: '12px' }}>{emp.department || emp.Department}</td>
              <td style={{ padding: '12px', textAlign: 'right' }}>
                ${(emp.income || emp.MonthlyIncome || 0).toLocaleString()}
              </td>
              <td style={{ padding: '12px', textAlign: 'center' }}>
                {emp.satisfaction || emp.JobSatisfaction}/4
              </td>
              <td style={{ padding: '12px', textAlign: 'center' }}>
                <span style={{
                  padding: '4px 12px',
                  borderRadius: '12px',
                  backgroundColor: getRiskColor(emp.risk || emp.risk_category),
                  color: 'white',
                  fontWeight: 'bold',
                  fontSize: '12px'
                }}>
                  {emp.risk || emp.risk_category}
                </span>
              </td>
              <td style={{ padding: '12px', textAlign: 'center' }}>
                <button
                  onClick={() => setSelectedEmployee(emp.id)}
                  style={{
                    padding: '6px 12px',
                    backgroundColor: '#667eea',
                    color: 'white',
                    border: 'none',
                    borderRadius: '4px',
                    cursor: 'pointer'
                  }}
                >
                  View Details
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {employees.length === 0 && (
        <div style={{ textAlign: 'center', padding: '40px', color: '#666' }}>
          No employees found
        </div>
      )}
    </div>
  );
}

export default EmployeeTable;
