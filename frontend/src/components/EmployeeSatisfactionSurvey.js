import axios from 'axios';
import React, { useState, useEffect } from 'react';
import api from '../api';

function EmployeeSatisfactionSurvey({ user, employeeProfile, onSurveyComplete }) {
  const [formData, setFormData] = useState({
    job_satisfaction: employeeProfile?.JobSatisfaction || '3',
    work_life_balance: employeeProfile?.WorkLifeBalance || '3',
    environment_satisfaction: employeeProfile?.EnvironmentSatisfaction || '3',
    job_involvement: employeeProfile?.JobInvolvement || '3',
    relationship_satisfaction: employeeProfile?.RelationshipSatisfaction || '3'
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    try {
      // Update employee satisfaction data
      const updateData = {
        JobSatisfaction: parseInt(formData.job_satisfaction),
        WorkLifeBalance: parseInt(formData.work_life_balance),
        EnvironmentSatisfaction: parseInt(formData.environment_satisfaction),
        JobInvolvement: parseInt(formData.job_involvement),
        RelationshipSatisfaction: parseInt(formData.relationship_satisfaction)
      };

      const response = await axios.patch(
        `http://127.0.0.1:8000/api/employees/update/${employeeProfile.id}/`, 
        updateData
      );
      
      setSuccess('Your satisfaction survey has been updated successfully! Your attrition risk assessment has been recalculated.');
      
      if (onSurveyComplete) {
        setTimeout(() => onSurveyComplete(response.data), 2000);
      }
    } catch (err) {
      console.error('Survey update error:', err);
      setError(err.response?.data?.error || 'Failed to update satisfaction survey');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  return (
    <div className="card" style={{ maxWidth: '600px', margin: '2rem auto' }}>
      <h2 style={{ textAlign: 'center', marginBottom: '1rem', color: '#667eea' }}>
        📋 Employee Satisfaction Survey
      </h2>
      
      <p style={{ textAlign: 'center', color: '#666', marginBottom: '2rem' }}>
        Help us understand your work experience better. Your responses are confidential and help improve our workplace.
      </p>

      {error && <div className="error">{error}</div>}
      {success && <div className="success">{success}</div>}

      <form onSubmit={handleSubmit}>
        <div style={{ background: '#f8f9fa', padding: '1rem', borderRadius: '5px', marginBottom: '2rem' }}>
          <h4 style={{ color: '#495057', marginBottom: '0.5rem' }}>👤 Employee Information</h4>
          <p style={{ margin: '0', color: '#6c757d', fontSize: '0.9rem' }}>
            <strong>Name:</strong> {user.username} | 
            <strong> Department:</strong> {employeeProfile?.Department || 'N/A'} | 
            <strong> Role:</strong> {employeeProfile?.JobRole || 'N/A'}
          </p>
        </div>

        <h3 style={{ color: '#495057', marginBottom: '1.5rem' }}>Rate Your Experience (1-4 Scale)</h3>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
            <span style={{ marginRight: '0.5rem' }}>😊</span>
            <strong>Job Satisfaction</strong>
          </label>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '0.5rem' }}>
            How satisfied are you with your current job overall?
          </p>
          <select 
            name="job_satisfaction" 
            value={formData.job_satisfaction} 
            onChange={handleChange} 
            required
            style={{ width: '100%' }}
          >
            <option value="1">1 - Very Dissatisfied</option>
            <option value="2">2 - Dissatisfied</option>
            <option value="3">3 - Satisfied</option>
            <option value="4">4 - Very Satisfied</option>
          </select>
        </div>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
            <span style={{ marginRight: '0.5rem' }}>⚖️</span>
            <strong>Work-Life Balance</strong>
          </label>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '0.5rem' }}>
            How well do you balance your work and personal life?
          </p>
          <select 
            name="work_life_balance" 
            value={formData.work_life_balance} 
            onChange={handleChange} 
            required
            style={{ width: '100%' }}
          >
            <option value="1">1 - Very Poor</option>
            <option value="2">2 - Poor</option>
            <option value="3">3 - Good</option>
            <option value="4">4 - Excellent</option>
          </select>
        </div>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
            <span style={{ marginRight: '0.5rem' }}>🏢</span>
            <strong>Work Environment Satisfaction</strong>
          </label>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '0.5rem' }}>
            How satisfied are you with your physical work environment and company culture?
          </p>
          <select 
            name="environment_satisfaction" 
            value={formData.environment_satisfaction} 
            onChange={handleChange} 
            required
            style={{ width: '100%' }}
          >
            <option value="1">1 - Very Unsatisfied</option>
            <option value="2">2 - Unsatisfied</option>
            <option value="3">3 - Satisfied</option>
            <option value="4">4 - Very Satisfied</option>
          </select>
        </div>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
            <span style={{ marginRight: '0.5rem' }}>🎯</span>
            <strong>Job Involvement</strong>
          </label>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '0.5rem' }}>
            How engaged and involved do you feel in your work tasks and responsibilities?
          </p>
          <select 
            name="job_involvement" 
            value={formData.job_involvement} 
            onChange={handleChange} 
            required
            style={{ width: '100%' }}
          >
            <option value="1">1 - Not Involved</option>
            <option value="2">2 - Somewhat Involved</option>
            <option value="3">3 - Involved</option>
            <option value="4">4 - Highly Involved</option>
          </select>
        </div>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
            <span style={{ marginRight: '0.5rem' }}>🤝</span>
            <strong>Relationship Satisfaction</strong>
          </label>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '0.5rem' }}>
            How satisfied are you with your relationships with colleagues and management?
          </p>
          <select 
            name="relationship_satisfaction" 
            value={formData.relationship_satisfaction} 
            onChange={handleChange} 
            required
            style={{ width: '100%' }}
          >
            <option value="1">1 - Very Poor</option>
            <option value="2">2 - Poor</option>
            <option value="3">3 - Good</option>
            <option value="4">4 - Excellent</option>
          </select>
        </div>

        <div style={{ background: '#e3f2fd', padding: '1rem', borderRadius: '5px', marginTop: '2rem' }}>
          <h4 style={{ color: '#1976d2', marginBottom: '0.5rem' }}>🔒 Privacy Notice</h4>
          <p style={{ margin: '0', color: '#1565c0', fontSize: '0.9rem' }}>
            Your responses are confidential and used only for improving workplace satisfaction and predicting retention patterns. 
            Individual responses are not shared with management.
          </p>
        </div>

        <button 
          type="submit" 
          className="btn" 
          disabled={loading} 
          style={{ 
            marginTop: '2rem', 
            width: '100%', 
            padding: '1rem',
            fontSize: '1.1rem',
            fontWeight: 'bold'
          }}
        >
          {loading ? '📊 Updating Survey...' : '✅ Submit Satisfaction Survey'}
        </button>
      </form>

      <div style={{ textAlign: 'center', marginTop: '1rem', fontSize: '0.9rem', color: '#666' }}>
        This survey helps our AI model provide better workplace insights and retention predictions.
      </div>
    </div>
  );
}

export default EmployeeSatisfactionSurvey;
