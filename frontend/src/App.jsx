import React, { useState } from 'react';
import ResultForm from './components/ResultForm';
import './hacker.css';

const API_BASE = (import.meta.env.VITE_API_BASE || 'http://localhost:8000/check').replace(/\/+$/, '');

export default function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const runCheck = async (type, value) => {
    if (!value.trim()) return;
    setLoading(true);
    setResults(null);
    try {
      const url = `${API_BASE}/${type}`;
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ value: value.trim() }),
      });
      const data = await res.json();
      setResults({ type, data });
    } catch (e) {
      setResults({ type, data: { error: String(e) } });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h2 className="kali-heading">Breach Checker</h2>

      {/* Horizontal bar with four inputs */}
      <div className="input-row">
        <IdentifierBox label="Email" type="email" runCheck={runCheck} />
        <IdentifierBox label="Password" type="password" runCheck={runCheck} />
        <IdentifierBox label="Mobile" type="mobile" runCheck={runCheck} />
        <IdentifierBox label="Username" type="username" runCheck={runCheck} />
      </div>

      {loading && <p className="loading-text">Running check...</p>}

      <ResultForm results={results} />
    </div>
  );
}

function IdentifierBox({ label, type, runCheck }) {
  const [value, setValue] = useState('');
  return (
    <div className="identifier-box">
      <label className="input-label">{label}</label>
      <input
        type={type === 'password' ? 'password' : 'text'}
        autoComplete="off"
        value={value}
        onChange={(e) => setValue(e.target.value)}
        placeholder={`Enter ${label.toLowerCase()}`}
        className="input-field"
      />
      <button onClick={() => runCheck(type, value)} className="check-button">
        Check
      </button>
    </div>
  );
}