import React, { useState } from 'react';
import api from '../api';

function Login({ onLogin }) {
  const [formData, setFormData] = useState({ username: '', email: '', password: '' });
  const [isLogin, setIsLogin] = useState(true);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      if (isLogin) {
        const response = await api.post('/api/users/login/', {
          username: formData.username,
          password: formData.password,
        });
        // Store JWT tokens
        localStorage.setItem('access_token', response.data.access);
        localStorage.setItem('refresh_token', response.data.refresh);

        // Decode role from token payload
        const payload = JSON.parse(atob(response.data.access.split('.')[1]));
        onLogin({ id: payload.user_id, username: formData.username, role: payload.role || 'EMP' });
      } else {
        await api.post('/api/users/register/', {
          username: formData.username,
          email: formData.email,
          password: formData.password,
          role: 'EMP',
        });
        // Auto-login after registration
        const loginRes = await api.post('/api/users/login/', {
          username: formData.username,
          password: formData.password,
        });
        localStorage.setItem('access_token', loginRes.data.access);
        localStorage.setItem('refresh_token', loginRes.data.refresh);
        const payload = JSON.parse(atob(loginRes.data.access.split('.')[1]));
        onLogin({ id: payload.user_id, username: formData.username, role: payload.role || 'EMP' });
      }
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.response?.data?.error ||
        'Authentication failed. Please check your credentials.'
      );
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  return (
    <div className="card" style={{ maxWidth: '400px', margin: '2rem auto' }}>
      <h2 style={{ textAlign: 'center', marginBottom: '2rem' }}>
        {isLogin ? 'Login' : 'Register'}
      </h2>

      {error && <div className="error" role="alert">{error}</div>}

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="username">Username</label>
          <input id="username" type="text" name="username"
            value={formData.username} onChange={handleChange} required autoComplete="username" />
        </div>

        {!isLogin && (
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input id="email" type="email" name="email"
              value={formData.email} onChange={handleChange} required autoComplete="email" />
          </div>
        )}

        <div className="form-group">
          <label htmlFor="password">Password</label>
          <input id="password" type="password" name="password"
            value={formData.password} onChange={handleChange} required autoComplete="current-password" />
        </div>

        <button type="submit" className="btn" disabled={loading} style={{ width: '100%' }}>
          {loading ? 'Processing…' : isLogin ? 'Login' : 'Register'}
        </button>
      </form>

      <div style={{ textAlign: 'center', marginTop: '1rem' }}>
        <button type="button"
          onClick={() => { setIsLogin(!isLogin); setError(''); }}
          style={{ background: 'none', border: 'none', color: '#667eea', cursor: 'pointer' }}>
          {isLogin ? 'Need an account? Register' : 'Already have an account? Login'}
        </button>
      </div>

      <div style={{ textAlign: 'center', marginTop: '2rem', padding: '1rem',
        backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
        <h4 style={{ margin: '0 0 0.5rem 0', color: '#495057' }}>HR Access</h4>
        <p style={{ margin: '0 0 0.5rem 0', fontSize: '0.9rem', color: '#6c757d' }}>
          HR accounts are created by the administrator. Use your HR credentials above.
        </p>
      </div>
    </div>
  );
}

export default Login;
