import React, { useState } from 'react';
import api from '../api';

function FeedbackForm({ user, onClose, onSubmit }) {
  const [feedback, setFeedback] = useState({
    job_satisfaction: '3',
    work_life_balance: '3',
    workload: '3',
    management_support: '3',
    career_development: '3',
    comments: ''
  });
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await api.post('/api/feedback/submit/', {
        user: user.id,
        job_satisfaction: parseInt(feedback.job_satisfaction),
        work_life_balance: parseInt(feedback.work_life_balance),
        workload: parseInt(feedback.workload),
        management_support: parseInt(feedback.management_support),
        career_development: parseInt(feedback.career_development),
        comments: feedback.comments
      });
      
      console.log('Feedback submitted successfully:', response.data);
      onSubmit();
    } catch (error) {
      console.error('Error submitting feedback:', error);
      if (error.response?.data?.error === "Feedback already submitted for this week") {
        alert('You have already submitted feedback for this week.');
        onClose();
      } else {
        alert('Error submitting feedback. Please try again.');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFeedback({
      ...feedback,
      [e.target.name]: e.target.value
    });
  };

  return (
    <div style={{ 
      position: 'fixed', 
      top: 0, 
      left: 0, 
      right: 0, 
      bottom: 0, 
      backgroundColor: 'rgba(0,0,0,0.5)', 
      display: 'flex', 
      alignItems: 'center', 
      justifyContent: 'center',
      zIndex: 1000
    }}>
      <div className="card" style={{ 
        maxWidth: '500px', 
        width: '90%', 
        maxHeight: '90vh', 
        overflowY: 'auto',
        margin: 0
      }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
          <h3 style={{ margin: 0 }}>Weekly Feedback</h3>
          <button 
            onClick={onClose}
            style={{ background: 'none', border: 'none', fontSize: '1.5rem', cursor: 'pointer' }}
          >
            ✕
          </button>
        </div>

        <p style={{ color: '#666', marginBottom: '2rem' }}>
          Please rate your experience this week (1 = Poor, 5 = Excellent)
        </p>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Job Satisfaction</label>
            <select
              name="job_satisfaction"
              value={feedback.job_satisfaction}
              onChange={handleChange}
              required
            >
              <option value="1">1 - Very Dissatisfied</option>
              <option value="2">2 - Dissatisfied</option>
              <option value="3">3 - Neutral</option>
              <option value="4">4 - Satisfied</option>
              <option value="5">5 - Very Satisfied</option>
            </select>
          </div>

          <div className="form-group">
            <label>Work-Life Balance</label>
            <select
              name="work_life_balance"
              value={feedback.work_life_balance}
              onChange={handleChange}
              required
            >
              <option value="1">1 - Very Poor</option>
              <option value="2">2 - Poor</option>
              <option value="3">3 - Average</option>
              <option value="4">4 - Good</option>
              <option value="5">5 - Excellent</option>
            </select>
          </div>

          <div className="form-group">
            <label>Workload Management</label>
            <select
              name="workload"
              value={feedback.workload}
              onChange={handleChange}
              required
            >
              <option value="1">1 - Overwhelming</option>
              <option value="2">2 - Too Much</option>
              <option value="3">3 - Just Right</option>
              <option value="4">4 - Manageable</option>
              <option value="5">5 - Very Manageable</option>
            </select>
          </div>

          <div className="form-group">
            <label>Management Support</label>
            <select
              name="management_support"
              value={feedback.management_support}
              onChange={handleChange}
              required
            >
              <option value="1">1 - No Support</option>
              <option value="2">2 - Little Support</option>
              <option value="3">3 - Some Support</option>
              <option value="4">4 - Good Support</option>
              <option value="5">5 - Excellent Support</option>
            </select>
          </div>

          <div className="form-group">
            <label>Career Development Opportunities</label>
            <select
              name="career_development"
              value={feedback.career_development}
              onChange={handleChange}
              required
            >
              <option value="1">1 - No Opportunities</option>
              <option value="2">2 - Few Opportunities</option>
              <option value="3">3 - Some Opportunities</option>
              <option value="4">4 - Good Opportunities</option>
              <option value="5">5 - Excellent Opportunities</option>
            </select>
          </div>

          <div className="form-group">
            <label>Additional Comments (Optional)</label>
            <textarea
              name="comments"
              value={feedback.comments}
              onChange={handleChange}
              rows="3"
              placeholder="Any additional feedback or suggestions..."
            />
          </div>

          <div style={{ display: 'flex', gap: '1rem', justifyContent: 'flex-end' }}>
            <button 
              type="button" 
              onClick={onClose}
              style={{ background: '#6c757d' }}
              className="btn"
            >
              Skip This Week
            </button>
            <button 
              type="submit" 
              className="btn" 
              disabled={loading}
              style={{ backgroundColor: '#28a745' }}
            >
              {loading ? 'Submitting...' : 'Submit Feedback'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default FeedbackForm;