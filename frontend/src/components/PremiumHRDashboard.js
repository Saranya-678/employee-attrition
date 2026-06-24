import React, { useEffect, useState } from 'react';
import api from '../api';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Pie, Line, Scatter, Bar } from 'react-chartjs-2';
import EmployeeDetail from './EmployeeDetail';
import './PremiumHRDashboard.css';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  BarElement,
  Title,
  Tooltip,
  Legend
);

function PremiumHRDashboard({ onLogout }) {
  const [dashboard, setDashboard] = useState({});
  const [riskDistribution, setRiskDistribution] = useState([]);
  const [trend, setTrend] = useState([]);
  const [scatter, setScatter] = useState([]);
  const [employees, setEmployees] = useState([]);
  const [selectedEmployee, setSelectedEmployee] = useState(null);
  const [loading, setLoading] = useState(true);
  const [hrEmail, setHrEmail] = useState('approtechcse@gmail.com');
  const [emailSending, setEmailSending] = useState(false);
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    try {
      const [dashboardRes, riskRes, trendRes, scatterRes, employeesRes] = await Promise.all([
        api.get('/api/employees/hr-dashboard/'),
        api.get('/api/employees/risk-distribution/'),
        api.get('/api/employees/attrition-trend/'),
        api.get('/api/employees/satisfaction-risk/'),
        api.get('/api/employees/list/')
      ]);

      setDashboard(dashboardRes.data);
      setRiskDistribution(riskRes.data);
      setTrend(trendRes.data);
      setScatter(scatterRes.data);
      setEmployees(employeesRes.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching data:', error);
      setLoading(false);
    }
  };

  const sendEmailAlert = async () => {
    setEmailSending(true);
    try {
      await api.post('/api/employees/send-risk-alert/', {
        hr_email: hrEmail
      });
      alert('✅ Email alert sent successfully!');
    } catch (error) {
      console.error('Error sending email:', error);
      alert('❌ Failed to send email. Please check configuration.');
    }
    setEmailSending(false);
  };

  const pieData = {
    labels: ['High Risk', 'Medium Risk', 'Low Risk'],
    datasets: [{
      data: [
        dashboard.high_risk || 0,
        dashboard.medium_risk || 0,
        dashboard.low_risk || 0
      ],
      backgroundColor: ['#c0392b', '#e67e22', '#16a085'],
      borderColor: ['#922b21', '#ba4a00', '#117a65'],
      borderWidth: 3
    }]
  };

  const lineData = {
    labels: trend.map(t => new Date(t.month).toLocaleDateString('en-US', { month: 'short', year: 'numeric' })),
    datasets: [{
      label: 'High Risk Employees',
      data: trend.map(t => t.count),
      borderColor: '#8e44ad',
      backgroundColor: 'rgba(142, 68, 173, 0.1)',
      tension: 0.4,
      fill: true,
      borderWidth: 3
    }]
  };

  const scatterData = {
    datasets: [{
      label: 'Employees',
      data: scatter.map(s => ({ x: s.satisfaction, y: s.risk * 100 })),
      backgroundColor: scatter.map(s => {
        if (s.risk >= 0.7) return 'rgba(192, 57, 43, 0.7)';
        if (s.risk >= 0.3) return 'rgba(230, 126, 34, 0.7)';
        return 'rgba(22, 160, 133, 0.7)';
      }),
      borderColor: scatter.map(s => {
        if (s.risk >= 0.7) return '#c0392b';
        if (s.risk >= 0.3) return '#e67e22';
        return '#16a085';
      }),
      borderWidth: 2,
      pointRadius: 8,
      pointHoverRadius: 10
    }]
  };

  const getRiskColor = (risk) => {
    if (risk === 'High') return '#c0392b';
    if (risk === 'Medium') return '#e67e22';
    return '#16a085';
  };

  if (loading) {
    return (
      <div className="premium-loading">
        <div className="premium-spinner"></div>
        <p>Loading HR Analytics Dashboard...</p>
      </div>
    );
  }

  return (
    <div className="premium-dashboard">
      {/* Sidebar */}
      <div className="premium-sidebar">
        <div className="sidebar-header">
          <div className="logo">
            <span className="logo-icon">🏢</span>
            <span className="logo-text">HR Analytics</span>
          </div>
        </div>
        
        <nav className="sidebar-nav">
          <button 
            className={`nav-item ${activeTab === 'overview' ? 'active' : ''}`}
            onClick={() => setActiveTab('overview')}
          >
            <span className="nav-icon">📊</span>
            <span className="nav-text">Overview</span>
          </button>
          <button 
            className={`nav-item ${activeTab === 'analytics' ? 'active' : ''}`}
            onClick={() => setActiveTab('analytics')}
          >
            <span className="nav-icon">📈</span>
            <span className="nav-text">Analytics</span>
          </button>
          <button 
            className={`nav-item ${activeTab === 'employees' ? 'active' : ''}`}
            onClick={() => setActiveTab('employees')}
          >
            <span className="nav-icon">👥</span>
            <span className="nav-text">Employees</span>
          </button>
          <button 
            className={`nav-item ${activeTab === 'alerts' ? 'active' : ''}`}
            onClick={() => setActiveTab('alerts')}
          >
            <span className="nav-icon">🔔</span>
            <span className="nav-text">Alerts</span>
          </button>
        </nav>

        <div className="sidebar-footer">
          <div className="user-info">
            <div className="user-avatar">HR</div>
            <div className="user-details">
              <div className="user-name">HR Manager</div>
              <div className="user-role">Administrator</div>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="premium-main">
        {/* Header */}
        <div className="premium-header">
          <div className="header-left">
            <h1 className="page-title">Employee Attrition Dashboard</h1>
            <p className="page-subtitle">Real-time workforce analytics and risk management</p>
          </div>
          <div className="header-right">
            <button className="header-btn">
              <span>📅</span> Today
            </button>
            <button className="header-btn primary">
              <span>📥</span> Export Report
            </button>
          </div>
        </div>

        {/* Content Area */}
        <div className="premium-content">
          {activeTab === 'overview' && (
            <>
              {/* Metrics Grid */}
              <div className="metrics-grid">
                <div className="metric-card card-navy">
                  <div className="metric-header">
                    <span className="metric-icon">👥</span>
                    <span className="metric-trend up">↑ 5%</span>
                  </div>
                  <div className="metric-value">{dashboard.total_employees || 0}</div>
                  <div className="metric-label">Total Employees</div>
                  <div className="metric-footer">Active workforce</div>
                </div>

                <div className="metric-card card-danger">
                  <div className="metric-header">
                    <span className="metric-icon">⚠️</span>
                    <span className="metric-trend down">↓ 2%</span>
                  </div>
                  <div className="metric-value">{dashboard.high_risk || 0}</div>
                  <div className="metric-label">High Risk</div>
                  <div className="metric-footer">Immediate attention</div>
                </div>

                <div className="metric-card card-warning">
                  <div className="metric-header">
                    <span className="metric-icon">⚡</span>
                    <span className="metric-trend">→ 0%</span>
                  </div>
                  <div className="metric-value">{dashboard.medium_risk || 0}</div>
                  <div className="metric-label">Medium Risk</div>
                  <div className="metric-footer">Monitor closely</div>
                </div>

                <div className="metric-card card-success">
                  <div className="metric-header">
                    <span className="metric-icon">✓</span>
                    <span className="metric-trend up">↑ 8%</span>
                  </div>
                  <div className="metric-value">{dashboard.low_risk || 0}</div>
                  <div className="metric-label">Low Risk</div>
                  <div className="metric-footer">Stable employees</div>
                </div>

                <div className="metric-card card-purple">
                  <div className="metric-header">
                    <span className="metric-icon">📊</span>
                    <span className="metric-trend down">↓ 3%</span>
                  </div>
                  <div className="metric-value">{dashboard.attrition_rate || 0}%</div>
                  <div className="metric-label">Attrition Rate</div>
                  <div className="metric-footer">Company average</div>
                </div>

                <div className="metric-card card-teal">
                  <div className="metric-header">
                    <span className="metric-icon">😊</span>
                    <span className="metric-trend up">↑ 0.5</span>
                  </div>
                  <div className="metric-value">{dashboard.avg_satisfaction || 0}/4</div>
                  <div className="metric-label">Satisfaction</div>
                  <div className="metric-footer">Employee happiness</div>
                </div>
              </div>

              {/* Charts Row */}
              <div className="charts-row">
                <div className="chart-card">
                  <div className="chart-header">
                    <h3 className="chart-title">Risk Distribution</h3>
                    <button className="chart-action">⋯</button>
                  </div>
                  <div className="chart-body">
                    <Pie data={pieData} options={{ maintainAspectRatio: true }} />
                  </div>
                </div>

                <div className="chart-card">
                  <div className="chart-header">
                    <h3 className="chart-title">Attrition Trend</h3>
                    <button className="chart-action">⋯</button>
                  </div>
                  <div className="chart-body">
                    {trend.length > 0 ? (
                      <Line data={lineData} options={{ maintainAspectRatio: true }} />
                    ) : (
                      <p className="no-data">No trend data available</p>
                    )}
                  </div>
                </div>
              </div>

              {/* Scatter Chart */}
              <div className="chart-card-full">
                <div className="chart-header">
                  <h3 className="chart-title">Satisfaction vs Attrition Risk Analysis</h3>
                  <button className="chart-action">⋯</button>
                </div>
                <div className="chart-body-large">
                  <Scatter 
                    data={scatterData} 
                    options={{
                      scales: {
                        x: {
                          title: { display: true, text: 'Job Satisfaction (1-4)', font: { size: 14, weight: 'bold' } },
                          min: 0,
                          max: 5
                        },
                        y: {
                          title: { display: true, text: 'Attrition Risk (%)', font: { size: 14, weight: 'bold' } },
                          min: 0,
                          max: 100
                        }
                      },
                      plugins: {
                        legend: { display: false }
                      }
                    }} 
                  />
                </div>
              </div>
            </>
          )}

          {activeTab === 'employees' && (
            <div className="table-card">
              <div className="table-header">
                <h3 className="table-title">Employee Risk Overview</h3>
                <div className="table-actions">
                  <input type="search" placeholder="Search employees..." className="search-input" />
                  <button className="btn-filter">🔍 Filter</button>
                </div>
              </div>
              <div className="table-container">
                <table className="premium-table">
                  <thead>
                    <tr>
                      <th>Employee</th>
                      <th>Department</th>
                      <th>Monthly Income</th>
                      <th>Satisfaction</th>
                      <th>Risk Level</th>
                      <th>Actions</th>
                    </tr>
                  </thead>
                  <tbody>
                    {employees.map((emp) => (
                      <tr key={emp.id}>
                        <td>
                          <div className="employee-cell">
                            <div className="employee-avatar">{(emp.full_name || emp.name || 'U').charAt(0)}</div>
                            <span className="employee-name">{emp.full_name || emp.name}</span>
                          </div>
                        </td>
                        <td>{emp.Department || emp.department}</td>
                        <td className="amount">${(emp.MonthlyIncome || emp.income || 0).toLocaleString()}</td>
                        <td>
                          <div className="satisfaction-bar">
                            <div 
                              className="satisfaction-fill" 
                              style={{ width: `${((emp.JobSatisfaction || emp.satisfaction) / 4) * 100}%` }}
                            ></div>
                            <span className="satisfaction-text">{emp.JobSatisfaction || emp.satisfaction}/4</span>
                          </div>
                        </td>
                        <td>
                          <span 
                            className="risk-badge" 
                            style={{ backgroundColor: getRiskColor(emp.risk_category || emp.risk) }}
                          >
                            {emp.risk_category || emp.risk}
                          </span>
                        </td>
                        <td>
                          <button
                            onClick={() => setSelectedEmployee(emp.id)}
                            className="btn-view"
                          >
                            View Details
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {activeTab === 'alerts' && (
            <div className="alerts-section">
              <div className="alert-card">
                <div className="alert-header">
                  <h3 className="alert-title">📧 Email Alert System</h3>
                  <span className="alert-status">Active</span>
                </div>
                <div className="alert-body">
                  <p className="alert-description">
                    Send automated risk alerts to HR management team with detailed employee analysis and recommendations.
                  </p>
                  <div className="email-form">
                    <label className="form-label">Recipient Email Address</label>
                    <input
                      type="email"
                      value={hrEmail}
                      onChange={(e) => setHrEmail(e.target.value)}
                      placeholder="hr@company.com"
                      className="email-input-field"
                    />
                    <button
                      onClick={sendEmailAlert}
                      disabled={emailSending}
                      className="btn-send-email"
                    >
                      {emailSending ? '⏳ Sending...' : '📧 Send Risk Alert'}
                    </button>
                  </div>
                </div>
              </div>

              <div className="alert-info">
                <h4>Alert includes:</h4>
                <ul>
                  <li>✓ High-risk employee list with details</li>
                  <li>✓ Medium-risk employee summary</li>
                  <li>✓ Risk scores and categories</li>
                  <li>✓ Recommended retention actions</li>
                  <li>✓ Department-wise breakdown</li>
                </ul>
              </div>
            </div>
          )}
        </div>
      </div>

      {selectedEmployee && (
        <EmployeeDetail
          id={selectedEmployee}
          onClose={() => setSelectedEmployee(null)}
        />
      )}
    </div>
  );
}

export default PremiumHRDashboard;
