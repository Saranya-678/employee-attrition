import React, { useState, useCallback } from 'react';
import Dashboard from './components/Dashboard';
import Login from './components/Login';
import EmployeeProfile from './components/EmployeeProfile';
import EmployeeSatisfactionSurvey from './components/EmployeeSatisfactionSurvey';
import PremiumHRDashboard from './components/PremiumHRDashboard';
import api from './api';

function App() {
  const [user, setUser] = useState(null);
  const [employeeProfile, setEmployeeProfile] = useState(null);
  const [checkingProfile, setCheckingProfile] = useState(false);
  const [showSatisfactionSurvey, setShowSatisfactionSurvey] = useState(false);
  const [currentView, setCurrentView] = useState('dashboard');

  const handleLogin = useCallback(async (userData) => {
    setUser(userData);
    if (userData.role === 'HR') return;

    setCheckingProfile(true);
    try {
      const response = await api.get(`/api/employees/check/${userData.id}/`);
      setEmployeeProfile(response.data.exists ? response.data.employee : null);
    } catch {
      setEmployeeProfile(null);
    } finally {
      setCheckingProfile(false);
    }
  }, []);

  const handleLogout = useCallback(() => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    setUser(null);
    setEmployeeProfile(null);  // Clear stale profile data
    setShowSatisfactionSurvey(false);
    setCurrentView('dashboard');
  }, []);

  const handleProfileComplete = useCallback((profileData) => {
    setEmployeeProfile(profileData.employee);
    setCurrentView('dashboard');
  }, []);

  const handleSurveyComplete = useCallback((updatedProfile) => {
    setEmployeeProfile(updatedProfile.employee);
    setShowSatisfactionSurvey(false);
    setCurrentView('dashboard');
  }, []);

  const renderView = () => {
    if (!user) return <Login onLogin={handleLogin} />;
    if (user.role === 'HR') return <PremiumHRDashboard onLogout={handleLogout} />;

    if (checkingProfile) {
      return <div style={{ textAlign: 'center', padding: '2rem' }}><p>Loading your profile…</p></div>;
    }

    if (!employeeProfile) {
      return <EmployeeProfile user={user} onProfileComplete={handleProfileComplete} />;
    }

    if (showSatisfactionSurvey) {
      return (
        <EmployeeSatisfactionSurvey
          user={user}
          employeeProfile={employeeProfile}
          onSurveyComplete={handleSurveyComplete}
        />
      );
    }

    return <Dashboard employeeProfile={employeeProfile} user={user} />;
  };

  return (
    <div className="app">
      {user?.role !== 'HR' && (
        <header className="header">
          <div className="container">
            <h1>Employee Attrition Prediction System</h1>
            <p>AI-powered HR analytics for better workforce management</p>
          </div>
        </header>
      )}

      {user && user.role !== 'HR' && (
        <nav className="container" style={{ marginBottom: '2rem' }}>
          <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
            <button
              className={`btn ${currentView === 'dashboard' ? 'active' : ''}`}
              onClick={() => { setCurrentView('dashboard'); setShowSatisfactionSurvey(false); }}
            >
              Dashboard
            </button>

            {user.role === 'EMP' && employeeProfile && (
              <button
                className={`btn ${showSatisfactionSurvey ? 'active' : ''}`}
                onClick={() => setShowSatisfactionSurvey(true)}
                style={{ background: '#28a745' }}
              >
                📋 Update Survey
              </button>
            )}

            <div style={{ marginLeft: 'auto', color: '#666' }}>
              Welcome, {user.username}
            </div>

            <button className="btn" onClick={handleLogout} style={{ background: '#e74c3c' }}
              aria-label="Logout">
              Logout
            </button>
          </div>
        </nav>
      )}

      <div className={user?.role === 'HR' ? '' : 'container'}>
        {renderView()}
      </div>
    </div>
  );
}

export default App;
