import axios from 'axios';
import React, { useState } from 'react';
import api from '../api';

function EmployeeProfile({ user, onProfileComplete }) {
  const [formData, setFormData] = useState({
    // User credentials
    username: '',
    email: '',
    password: '',
    
    // Personal details
    full_name: '',
    Age: '',
    address: '',
    contact_number: '',
    Gender: 'Male',
    MaritalStatus: 'Single',
    DistanceFromHome: '',
    TotalWorkingYears: '',
    Education: '3',
    EducationField: '',
    
    // Company details
    Department: '',
    JobRole: '',
    JobLevel: '1',
    MonthlyIncome: '',
    hours_per_day: '8',
    DailyRate: '',
    HourlyRate: '',
    MonthlyRate: '',
    PercentSalaryHike: '3',
    StockOptionLevel: '0',
    pf_contribution: true,
    other_expenses: '0',
    cab_providing: false,
    YearsAtCompany: '',
    YearsInCurrentRole: '',
    YearsSinceLastPromotion: '',
    YearsWithCurrManager: '',
    NumCompaniesWorked: '1',
    BusinessTravel: 'Travel_Rarely',
    OverTime: 'No',
    
    // Performance & Satisfaction
    PerformanceRating: '3',
    JobSatisfaction: '3',
    EnvironmentSatisfaction: '3',
    JobInvolvement: '3',
    RelationshipSatisfaction: '3',
    WorkLifeBalance: '3',
    TrainingTimesLastYear: '2'
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [currentStep, setCurrentStep] = useState(1);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // Remove hours_per_day from submission (it's only for calculation)
      const { hours_per_day, ...dataToSubmit } = formData;
      
      const submitData = {
        ...dataToSubmit,
        // Convert string values to appropriate types
        Age: parseInt(formData.Age),
        JobLevel: parseInt(formData.JobLevel),
        MonthlyIncome: parseFloat(formData.MonthlyIncome),
        DailyRate: parseInt(formData.DailyRate),
        HourlyRate: parseInt(formData.HourlyRate),
        MonthlyRate: parseInt(formData.MonthlyRate),
        PercentSalaryHike: parseInt(formData.PercentSalaryHike),
        StockOptionLevel: parseInt(formData.StockOptionLevel),
        YearsAtCompany: parseInt(formData.YearsAtCompany),
        YearsInCurrentRole: parseInt(formData.YearsInCurrentRole),
        YearsSinceLastPromotion: parseInt(formData.YearsSinceLastPromotion),
        YearsWithCurrManager: parseInt(formData.YearsWithCurrManager),
        TotalWorkingYears: parseInt(formData.TotalWorkingYears),
        NumCompaniesWorked: parseInt(formData.NumCompaniesWorked),
        Education: parseInt(formData.Education),
        JobSatisfaction: parseInt(formData.JobSatisfaction),
        EnvironmentSatisfaction: parseInt(formData.EnvironmentSatisfaction),
        RelationshipSatisfaction: parseInt(formData.RelationshipSatisfaction),
        WorkLifeBalance: parseInt(formData.WorkLifeBalance),
        JobInvolvement: parseInt(formData.JobInvolvement),
        PerformanceRating: parseInt(formData.PerformanceRating),
        DistanceFromHome: parseInt(formData.DistanceFromHome),
        TrainingTimesLastYear: parseInt(formData.TrainingTimesLastYear),
        other_expenses: parseFloat(formData.other_expenses)
      };

      console.log('Submitting data:', submitData);
      
      // Get token from localStorage
      const token = localStorage.getItem('token');
      console.log('Token from localStorage:', token);
      
      const response = await axios.post(
        'http://127.0.0.1:8000/api/employees/add/', 
        submitData,
        {
          headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
          }
        }
      );
      console.log('Employee profile created:', response.data);
      onProfileComplete(response.data);
    } catch (err) {
      console.error('Profile creation error:', err);
      console.error('Error response:', err.response?.data);
      console.error('Error status:', err.response?.status);
      
      if (err.response?.data?.details) {
        const errorMessages = Object.entries(err.response.data.details)
          .map(([field, messages]) => `${field}: ${Array.isArray(messages) ? messages.join(', ') : messages}`)
          .join('. ');
        setError(`Validation errors: ${errorMessages}`);
      } else if (err.response?.data?.error) {
        setError(err.response.data.error);
      } else if (err.message) {
        setError(`Error: ${err.message}`);
      } else {
        setError('Failed to create profile. Please check all fields and try again.');
      }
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

  const nextStep = () => setCurrentStep(currentStep + 1);
  const prevStep = () => setCurrentStep(currentStep - 1);

  const renderStep1 = () => (
    <div>
      <h3>Basic Information</h3>
      <div className="form-row">
        <div className="form-group">
          <label>Username <span style={{ color: 'red' }}>*</span></label>
          <input
            type="text"
            name="username"
            value={formData.username}
            onChange={handleChange}
            placeholder="e.g., john.doe"
            required
          />
        </div>

        <div className="form-group">
          <label>Email <span style={{ color: 'red' }}>*</span></label>
          <input
            type="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            placeholder="e.g., john.doe@company.com"
            required
          />
        </div>

        <div className="form-group">
          <label>Password <span style={{ color: 'red' }}>*</span></label>
          <input
            type="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            placeholder="Enter secure password"
            required
          />
        </div>

        <div className="form-group">
          <label>Full Name <span style={{ color: 'red' }}>*</span></label>
          <input
            type="text"
            name="full_name"
            value={formData.full_name}
            onChange={handleChange}
            placeholder="e.g., John Doe"
            required
          />
        </div>

        <div className="form-group">
          <label>Age <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="Age"
            value={formData.Age}
            onChange={handleChange}
            min="18"
            max="70"
            placeholder="e.g., 30"
            required
          />
        </div>

        <div className="form-group">
          <label>Gender <span style={{ color: 'red' }}>*</span></label>
          <select name="Gender" value={formData.Gender} onChange={handleChange} required>
            <option value="Male">Male</option>
            <option value="Female">Female</option>
          </select>
        </div>

        <div className="form-group">
          <label>Marital Status <span style={{ color: 'red' }}>*</span></label>
          <select name="MaritalStatus" value={formData.MaritalStatus} onChange={handleChange} required>
            <option value="Single">Single</option>
            <option value="Married">Married</option>
            <option value="Divorced">Divorced</option>
          </select>
        </div>

        <div className="form-group">
          <label>Address <span style={{ color: 'red' }}>*</span></label>
          <input
            type="text"
            name="address"
            value={formData.address}
            onChange={handleChange}
            placeholder="e.g., 123 Main Street, City, State"
            required
          />
        </div>

        <div className="form-group">
          <label>Contact Number <span style={{ color: 'red' }}>*</span></label>
          <input
            type="text"
            name="contact_number"
            value={formData.contact_number}
            onChange={handleChange}
            placeholder="e.g., +1-555-123-4567"
            required
          />
        </div>

        <div className="form-group">
          <label>Distance from Home (km) <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="DistanceFromHome"
            value={formData.DistanceFromHome}
            onChange={handleChange}
            min="1"
            placeholder="e.g., 15"
            required
          />
        </div>
      </div>
    </div>
  );

  const renderStep2 = () => (
    <div>
      <h3>Work Information</h3>
      <div className="form-row">
        <div className="form-group">
          <label>Department <span style={{ color: 'red' }}>*</span></label>
          <select name="Department" value={formData.Department} onChange={handleChange} required>
            <option value="">Select Department</option>
            <option value="Sales">Sales</option>
            <option value="Research & Development">Research & Development</option>
            <option value="Human Resources">Human Resources</option>
          </select>
        </div>

        <div className="form-group">
          <label>Job Role <span style={{ color: 'red' }}>*</span></label>
          <input
            type="text"
            name="JobRole"
            value={formData.JobRole}
            onChange={handleChange}
            placeholder="e.g., Sales Executive, Research Scientist"
            required
          />
        </div>

        <div className="form-group">
          <label>Job Level <span style={{ color: 'red' }}>*</span></label>
          <select name="JobLevel" value={formData.JobLevel} onChange={handleChange} required>
            <option value="1">1 - Entry Level</option>
            <option value="2">2 - Junior</option>
            <option value="3">3 - Mid Level</option>
            <option value="4">4 - Senior</option>
            <option value="5">5 - Executive</option>
          </select>
        </div>

        <div className="form-group">
          <label>Business Travel <span style={{ color: 'red' }}>*</span></label>
          <select name="BusinessTravel" value={formData.BusinessTravel} onChange={handleChange} required>
            <option value="Non-Travel">Non-Travel</option>
            <option value="Travel_Rarely">Travel Rarely</option>
            <option value="Travel_Frequently">Travel Frequently</option>
          </select>
        </div>

        <div className="form-group">
          <label>Overtime <span style={{ color: 'red' }}>*</span></label>
          <select name="OverTime" value={formData.OverTime} onChange={handleChange} required>
            <option value="No">No</option>
            <option value="Yes">Yes</option>
          </select>
        </div>
      </div>
    </div>
  );

  const calculateFinancials = (monthlyIncome, hoursPerDay) => {
    // Calculate based on standard work assumptions
    const workingDaysPerMonth = 22;
    const dailyRate = Math.round(monthlyIncome / workingDaysPerMonth);
    const hourlyRate = Math.round(dailyRate / hoursPerDay);
    const monthlyRate = monthlyIncome;
    
    return { dailyRate, hourlyRate, monthlyRate };
  };

  const handleFinancialChange = (e) => {
    const { name, value } = e.target;
    
    setFormData(prev => {
      const updated = { ...prev, [name]: value };
      
      // Auto-calculate other financial fields when MonthlyIncome or hours_per_day changes
      if ((name === 'MonthlyIncome' || name === 'hours_per_day') && updated.MonthlyIncome && updated.hours_per_day) {
        const { dailyRate, hourlyRate, monthlyRate } = calculateFinancials(
          parseFloat(updated.MonthlyIncome),
          parseFloat(updated.hours_per_day)
        );
        updated.DailyRate = dailyRate;
        updated.HourlyRate = hourlyRate;
        updated.MonthlyRate = monthlyRate;
      }
      
      return updated;
    });
  };

  const renderStep3 = () => (
    <div>
      <h3>Financial Information</h3>
      <div className="form-row">
        <div className="form-group">
          <label>Monthly Income ($) <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="MonthlyIncome"
            value={formData.MonthlyIncome}
            onChange={handleFinancialChange}
            min="1000"
            step="100"
            placeholder="e.g., 5000"
            required
          />
          <small style={{ color: '#666', fontSize: '12px' }}>Enter your monthly salary</small>
        </div>

        <div className="form-group">
          <label>Hours Per Day <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="hours_per_day"
            value={formData.hours_per_day}
            onChange={handleFinancialChange}
            min="1"
            max="24"
            step="0.5"
            placeholder="e.g., 8"
            required
          />
          <small style={{ color: '#666', fontSize: '12px' }}>Average working hours per day</small>
        </div>

        <div className="form-group">
          <label>Percent Salary Hike (%) <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="PercentSalaryHike"
            value={formData.PercentSalaryHike}
            onChange={handleChange}
            min="0"
            max="25"
            placeholder="e.g., 10"
            required
          />
          <small style={{ color: '#666', fontSize: '12px' }}>Last salary increment percentage</small>
        </div>

        <div className="form-group">
          <label>Stock Option Level <span style={{ color: 'red' }}>*</span></label>
          <select name="StockOptionLevel" value={formData.StockOptionLevel} onChange={handleChange} required>
            <option value="0">0 - None</option>
            <option value="1">1 - Low</option>
            <option value="2">2 - Medium</option>
            <option value="3">3 - High</option>
          </select>
        </div>
      </div>

      {/* Show calculated values */}
      {formData.DailyRate && formData.HourlyRate && (
        <div style={{ 
          marginTop: '1rem', 
          padding: '1rem', 
          backgroundColor: '#f0f7ff', 
          borderRadius: '5px',
          border: '1px solid #d0e7ff'
        }}>
          <p style={{ margin: '0 0 0.5rem 0', fontWeight: 'bold', color: '#333' }}>
            Auto-calculated rates:
          </p>
          <p style={{ margin: '0.25rem 0', color: '#666' }}>
            Daily Rate: ${formData.DailyRate}
          </p>
          <p style={{ margin: '0.25rem 0', color: '#666' }}>
            Hourly Rate: ${formData.HourlyRate}
          </p>
          <p style={{ margin: '0.25rem 0', color: '#666' }}>
            Monthly Rate: ${formData.MonthlyRate}
          </p>
        </div>
      )}
    </div>
  );

  const renderStep4 = () => (
    <div>
      <h3>Experience & Education</h3>
      <div className="form-row">
        <div className="form-group">
          <label>Years at Company <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="YearsAtCompany"
            value={formData.YearsAtCompany}
            onChange={handleChange}
            min="0"
            max="50"
            placeholder="e.g., 5"
            required
          />
        </div>

        <div className="form-group">
          <label>Years in Current Role <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="YearsInCurrentRole"
            value={formData.YearsInCurrentRole}
            onChange={handleChange}
            min="0"
            placeholder="e.g., 2"
            required
          />
        </div>

        <div className="form-group">
          <label>Years Since Last Promotion <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="YearsSinceLastPromotion"
            value={formData.YearsSinceLastPromotion}
            onChange={handleChange}
            min="0"
            placeholder="e.g., 1"
            required
          />
        </div>

        <div className="form-group">
          <label>Years with Current Manager <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="YearsWithCurrManager"
            value={formData.YearsWithCurrManager}
            onChange={handleChange}
            min="0"
            placeholder="e.g., 3"
            required
          />
        </div>

        <div className="form-group">
          <label>Total Working Years <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="TotalWorkingYears"
            value={formData.TotalWorkingYears}
            onChange={handleChange}
            min="0"
            placeholder="e.g., 10"
            required
          />
        </div>

        <div className="form-group">
          <label>Number of Companies Worked <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="NumCompaniesWorked"
            value={formData.NumCompaniesWorked}
            onChange={handleChange}
            min="1"
            placeholder="e.g., 3"
            required
          />
        </div>

        <div className="form-group">
          <label>Education Level <span style={{ color: 'red' }}>*</span></label>
          <select name="Education" value={formData.Education} onChange={handleChange} required>
            <option value="1">1 - Below College</option>
            <option value="2">2 - College</option>
            <option value="3">3 - Bachelor</option>
            <option value="4">4 - Master</option>
            <option value="5">5 - Doctor</option>
          </select>
        </div>

        <div className="form-group">
          <label>Education Field <span style={{ color: 'red' }}>*</span></label>
          <select name="EducationField" value={formData.EducationField} onChange={handleChange} required>
            <option value="">Select Field</option>
            <option value="Life Sciences">Life Sciences</option>
            <option value="Medical">Medical</option>
            <option value="Marketing">Marketing</option>
            <option value="Technical Degree">Technical Degree</option>
            <option value="Human Resources">Human Resources</option>
            <option value="Other">Other</option>
          </select>
        </div>

        <div className="form-group">
          <label>Training Times Last Year <span style={{ color: 'red' }}>*</span></label>
          <input
            type="number"
            name="TrainingTimesLastYear"
            value={formData.TrainingTimesLastYear}
            onChange={handleChange}
            min="0"
            max="10"
            placeholder="e.g., 2"
            required
          />
        </div>
      </div>
    </div>
  );

  const renderStep5 = () => (
    <div>
      <h3>Satisfaction & Performance</h3>
      <div className="form-row">
        <div className="form-group">
          <label>Job Satisfaction <span style={{ color: 'red' }}>*</span></label>
          <select name="JobSatisfaction" value={formData.JobSatisfaction} onChange={handleChange} required>
            <option value="1">1 - Low</option>
            <option value="2">2 - Medium</option>
            <option value="3">3 - High</option>
            <option value="4">4 - Very High</option>
          </select>
        </div>

        <div className="form-group">
          <label>Environment Satisfaction <span style={{ color: 'red' }}>*</span></label>
          <select name="EnvironmentSatisfaction" value={formData.EnvironmentSatisfaction} onChange={handleChange} required>
            <option value="1">1 - Low</option>
            <option value="2">2 - Medium</option>
            <option value="3">3 - High</option>
            <option value="4">4 - Very High</option>
          </select>
        </div>

        <div className="form-group">
          <label>Relationship Satisfaction <span style={{ color: 'red' }}>*</span></label>
          <select name="RelationshipSatisfaction" value={formData.RelationshipSatisfaction} onChange={handleChange} required>
            <option value="1">1 - Low</option>
            <option value="2">2 - Medium</option>
            <option value="3">3 - High</option>
            <option value="4">4 - Very High</option>
          </select>
        </div>

        <div className="form-group">
          <label>Work-Life Balance <span style={{ color: 'red' }}>*</span></label>
          <select name="WorkLifeBalance" value={formData.WorkLifeBalance} onChange={handleChange} required>
            <option value="1">1 - Bad</option>
            <option value="2">2 - Good</option>
            <option value="3">3 - Better</option>
            <option value="4">4 - Best</option>
          </select>
        </div>

        <div className="form-group">
          <label>Job Involvement <span style={{ color: 'red' }}>*</span></label>
          <select name="JobInvolvement" value={formData.JobInvolvement} onChange={handleChange} required>
            <option value="1">1 - Low</option>
            <option value="2">2 - Medium</option>
            <option value="3">3 - High</option>
            <option value="4">4 - Very High</option>
          </select>
        </div>

        <div className="form-group">
          <label>Performance Rating <span style={{ color: 'red' }}>*</span></label>
          <select name="PerformanceRating" value={formData.PerformanceRating} onChange={handleChange} required>
            <option value="3">3 - Excellent</option>
            <option value="4">4 - Outstanding</option>
          </select>
        </div>
      </div>
    </div>
  );

  return (
    <div className="card" style={{ maxWidth: '800px', margin: '2rem auto' }}>
      <h2 style={{ textAlign: 'center', marginBottom: '2rem' }}>
        Complete Your Employee Profile
      </h2>
      
      <p style={{ textAlign: 'center', color: '#666', marginBottom: '2rem' }}>
        Welcome {user.username}! Please provide your details to access the system.
      </p>

      {/* Progress Indicator */}
      <div style={{ display: 'flex', justifyContent: 'center', marginBottom: '2rem' }}>
        {[1, 2, 3, 4, 5].map(step => (
          <div
            key={step}
            style={{
              width: '30px',
              height: '30px',
              borderRadius: '50%',
              backgroundColor: step <= currentStep ? '#667eea' : '#e1e5e9',
              color: step <= currentStep ? 'white' : '#666',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              margin: '0 5px',
              fontSize: '14px',
              fontWeight: 'bold'
            }}
          >
            {step}
          </div>
        ))}
      </div>

      {error && (
        <div className="error" style={{ 
          whiteSpace: 'pre-wrap', 
          backgroundColor: '#fee', 
          padding: '1rem', 
          borderRadius: '5px',
          border: '1px solid #fcc',
          marginBottom: '1rem'
        }}>
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        {currentStep === 1 && renderStep1()}
        {currentStep === 2 && renderStep2()}
        {currentStep === 3 && renderStep3()}
        {currentStep === 4 && renderStep4()}
        {currentStep === 5 && renderStep5()}

        <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '2rem' }}>
          {currentStep > 1 && (
            <button type="button" onClick={prevStep} className="btn" style={{ backgroundColor: '#6c757d' }}>
              Previous
            </button>
          )}
          
          {currentStep < 5 ? (
            <button type="button" onClick={nextStep} className="btn" style={{ marginLeft: 'auto' }}>
              Next
            </button>
          ) : (
            <button type="submit" className="btn" disabled={loading} style={{ marginLeft: 'auto' }}>
              {loading ? 'Creating Profile...' : 'Complete Profile'}
            </button>
          )}
        </div>
      </form>
    </div>
  );
}

export default EmployeeProfile;
