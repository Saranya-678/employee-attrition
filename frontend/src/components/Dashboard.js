import React, { useEffect, useState } from 'react';
import api from '../api';
import FeedbackForm from './FeedbackForm';

function Dashboard({ employeeProfile, user }) {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [stats, setStats] = useState({
    total: 0,
    high_risk: 0,
    medium_risk: 0,
    low_risk: 0
  });
  const [showFeedbackAlert, setShowFeedbackAlert] = useState(false);
  const [showFeedbackForm, setShowFeedbackForm] = useState(false);

  useEffect(() => {
    if (user && user.role === 'EMP') {
      const today = new Date();
      const isSaturday = today.getDay() === 6;
      setShowFeedbackAlert(isSaturday);
    }

    if (user && user.role === 'HR') {
      fetchEmployees();
    } else {
      setLoading(false);
    }
  }, [user]);

  const fetchEmployees = async () => {
    try {
      setLoading(true);
      const response = await api.get('/api/employees/list/');
      setEmployees(response.data);
      
      const total = response.data.length;
      const high_risk = response.data.filter(emp => emp.risk_category === 'High Risk').length;
      const medium_risk = response.data.filter(emp => emp.risk_category === 'Medium Risk').length;
      const low_risk = response.data.filter(emp => emp.risk_category === 'Strong Employee').length;
      
      setStats({ total, high_risk, medium_risk, low_risk });
    } catch (err) {
      setError('Failed to fetch employees');
    } finally {
      setLoading(false);
    }
  };

  const getRiskClass = (category) => {
    switch (category) {
      case 'High Risk': return 'high';
      case 'Medium Risk': return 'medium';
      case 'Strong Employee': return 'low';
      default: return 'low';
    }
  };

  const formatRisk = (risk) => {
    return (parseFloat(risk) * 100).toFixed(1) + '%';
  };

  const handleFeedbackSubmit = () => {
    alert('Thank you for your feedback! Your responses have been recorded.');
    setShowFeedbackAlert(false);
    setShowFeedbackForm(false);
  };

  const openFeedbackForm = () => {
    setShowFeedbackForm(true);
  };

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (user && user.role === 'EMP') {
    return (
      <div>

        {showFeedbackAlert && (
          <div className="card" style={{ 
            backgroundColor: '#fff3cd', 
            borderColor: '#ffeaa7', 
            marginBottom: '2rem',
            border: '1px solid #ffeaa7'
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <h4 style={{ margin: '0 0 0.5rem 0', color: '#856404' }}>
                  📅 Weekly Feedback & Review
                </h4>
                <p style={{ margin: '0', color: '#856404' }}>
                  It's Saturday! Time for your weekly feedback and performance review.
                </p>
              </div>
              <div>
                <button 
                  className="btn" 
                  onClick={openFeedbackForm}
                  style={{ backgroundColor: '#28a745', marginRight: '0.5rem' }}
                >
                  Complete Feedback
                </button>
                <button 
                  onClick={() => setShowFeedbackAlert(false)}
                  style={{ background: 'none', border: 'none', fontSize: '1.2rem', cursor: 'pointer' }}
                >
                  ✕
                </button>
              </div>
            </div>
          </div>
        )}

        <h2>My Profile</h2>
        
        {employeeProfile ? (
          <div className="card" style={{ maxWidth: '600px', margin: '0 auto' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '2rem' }}>
              <div>
                <h3 style={{ margin: '0 0 0.5rem 0' }}>Your Attrition Risk Assessment</h3>
                <p style={{ margin: '0', color: '#666' }}>Based on your profile information</p>
              </div>
              <span className={`risk-badge ${getRiskClass(employeeProfile.risk_category)}`}>
                {employeeProfile.risk_category}
              </span>
            </div>
            
            <div style={{ marginBottom: '2rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1rem', padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '8px' }}>
                <span style={{ fontWeight: 'bold' }}>Attrition Risk Score:</span>
                <strong style={{ fontSize: '1.2rem', color: getRiskClass(employeeProfile.risk_category) === 'high' ? '#e74c3c' : getRiskClass(employeeProfile.risk_category) === 'medium' ? '#f39c12' : '#27ae60' }}>
                  {formatRisk(employeeProfile.attrition_risk)}
                </strong>
              </div>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem' }}>
              <div>
                <h4 style={{ margin: '0 0 0.5rem 0', color: '#666' }}>Personal Info</h4>

                {/* FIXED FIELD NAMES */}
                <p><strong>Age:</strong> {employeeProfile.Age}</p>
                <p><strong>Monthly Income:</strong> ${parseInt(employeeProfile.MonthlyIncome).toLocaleString()}</p>
                <p><strong>Years at Company:</strong> {employeeProfile.YearsAtCompany}</p>

              </div>
              
              <div>
                <h4 style={{ margin: '0 0 0.5rem 0', color: '#666' }}>Satisfaction Ratings</h4>

                {/* FIXED FIELD NAMES */}
                <p><strong>Job Satisfaction:</strong> {employeeProfile.JobSatisfaction}/5</p>
                <p><strong>Work-Life Balance:</strong> {employeeProfile.WorkLifeBalance}/5</p>

              </div>
            </div>

            <div style={{ marginTop: '2rem', padding: '1rem', backgroundColor: '#e8f4fd', borderRadius: '8px', borderLeft: '4px solid #667eea' }}>
              <h4 style={{ margin: '0 0 0.5rem 0', color: '#667eea' }}>What does this mean?</h4>
              <p style={{ margin: '0', fontSize: '0.9rem', color: '#666' }}>
                {employeeProfile.risk_category === 'High Risk' && 
                  "Your profile indicates a higher likelihood of leaving the company. Consider discussing career development opportunities with your manager."}
                {employeeProfile.risk_category === 'Medium Risk' && 
                  "Your profile shows moderate risk factors. Focus on areas that could improve your job satisfaction and work-life balance."}
                {employeeProfile.risk_category === 'Strong Employee' && 
                  "Great! Your profile indicates strong job satisfaction and low likelihood of leaving. Keep up the excellent work!"}
              </p>
            </div>
          </div>
        ) : (
          <div className="card" style={{ textAlign: 'center', padding: '3rem' }}>
            <h3 style={{ color: '#666' }}>Profile Not Found</h3>
            <p style={{ color: '#999' }}>Please complete your profile to see your assessment.</p>
          </div>
        )}

        {showFeedbackForm && (
          <FeedbackForm 
            user={user}
            onClose={() => setShowFeedbackForm(false)}
            onSubmit={handleFeedbackSubmit}
          />
        )}
      </div>
    );
  }

  if (user && user.role === 'HR') {
    return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h2>HR Dashboard</h2>
        <button className="btn" onClick={fetchEmployees}>
          Refresh Data
        </button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem', marginBottom: '2rem' }}>
        <div className="card" style={{ textAlign: 'center', padding: '1.5rem' }}>
          <h3 style={{ color: '#667eea', fontSize: '2rem', margin: '0' }}>{stats.total}</h3>
          <p style={{ margin: '0.5rem 0 0 0', color: '#666' }}>Total Employees</p>
        </div>
        
        <div className="card" style={{ textAlign: 'center', padding: '1.5rem' }}>
          <h3 style={{ color: '#e74c3c', fontSize: '2rem', margin: '0' }}>{stats.high_risk}</h3>
          <p style={{ margin: '0.5rem 0 0 0', color: '#666' }}>High Risk</p>
        </div>
        
        <div className="card" style={{ textAlign: 'center', padding: '1.5rem' }}>
          <h3 style={{ color: '#f39c12', fontSize: '2rem', margin: '0' }}>{stats.medium_risk}</h3>
          <p style={{ margin: '0.5rem 0 0 0', color: '#666' }}>Medium Risk</p>
        </div>
        
        <div className="card" style={{ textAlign: 'center', padding: '1.5rem' }}>
          <h3 style={{ color: '#27ae60', fontSize: '2rem', margin: '0' }}>{stats.low_risk}</h3>
          <p style={{ margin: '0.5rem 0 0 0', color: '#666' }}>Low Risk</p>
        </div>
      </div>

      {employees.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '3rem' }}>
          <h3 style={{ color: '#666' }}>No employees found</h3>
          <p style={{ color: '#999' }}>Add some employees to see their attrition risk predictions</p>
        </div>
      ) : (
        <div className="employee-grid">
          {employees.map((employee, index) => (
            <div key={employee.id || index} className={`employee-card risk-${getRiskClass(employee.risk_category).toLowerCase()}`}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '1rem' }}>
                <div>
                  <h4 style={{ margin: '0 0 0.5rem 0' }}>Employee #{employee.id || index + 1}</h4>
                  <p style={{ margin: '0', color: '#666', fontSize: '0.9rem' }}>
                    {employee.user || 'Unknown User'}
                  </p>
                </div>
                <span className={`risk-badge ${getRiskClass(employee.risk_category)}`}>
                  {employee.risk_category}
                </span>
              </div>
              
              <div style={{ marginBottom: '1rem' }}>

                {employee.Age && (
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                    <span style={{ color: '#666' }}>Age:</span>
                    <span>{employee.Age}</span>
                  </div>
                )}

                {employee.MonthlyIncome && (
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                    <span style={{ color: '#666' }}>Monthly Income:</span>
                    <span>${parseInt(employee.MonthlyIncome).toLocaleString()}</span>
                  </div>
                )}

                {employee.YearsAtCompany && (
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                    <span style={{ color: '#666' }}>Years at Company:</span>
                    <span>{employee.YearsAtCompany}</span>
                  </div>
                )}

              </div>

              <div style={{ fontSize: '0.875rem', color: '#666' }}>
                Added: {employee.created_at ? new Date(employee.created_at).toLocaleDateString() : 'Recently'}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
  }

  return (
    <div className="card" style={{ textAlign: 'center', padding: '3rem' }}>
      <h3 style={{ color: '#e74c3c' }}>Access Denied</h3>
      <p style={{ color: '#999' }}>You don't have permission to view this page.</p>
    </div>
  );
}

export default Dashboard;