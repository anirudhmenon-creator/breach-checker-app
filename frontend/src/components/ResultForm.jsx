import React from 'react';

function ResultForm({ results }) {
  if (!results) return null;
  const { type, data } = results;

  return (
    <div
      style={{
        marginTop: '2rem',
        padding: '1rem',
        background: '#1e1e1e',
        borderRadius: '8px',
        color: 'white',
      }}
    >
      {type === 'email' && (
        <>
          <h3>📧 Email Breaches</h3>
          {data.breaches && data.breaches.length > 0 ? (
            <ul>
              {data.breaches.map((b, i) => (
                <li key={i}>
                  {b.email} → {b.password || b.source || 'breached'}
                </li>
              ))}
            </ul>
          ) : data.unavailable ? (
            <p style={{ color: 'orange' }}>ℹ️ {data.unavailable}</p>
          ) : data.error ? (
            <p style={{ color: 'red' }}>❌ Error: {data.error}</p>
          ) : (
            <p style={{ color: 'lightgreen' }}>✅ No breaches found.</p>
          )}
        </>
      )}

      {type === 'password' && (
        <>
          <h3>🔑 Password Check</h3>
          {data.leaked ? (
            <p style={{ color: 'red' }}>⚠️ Leaked {data.times_seen} times</p>
          ) : data.error ? (
            <p style={{ color: 'red' }}>❌ Error: {data.error}</p>
          ) : (
            <p style={{ color: 'lightgreen' }}>✅ Not found in HIBP database</p>
          )}
        </>
      )}

      {type === 'mobile' && (
        <>
          <h3>📱 Mobile Breaches</h3>
          {data.breaches && data.breaches.length > 0 ? (
            <ul>
              {data.breaches.map((b, i) => (
                <li key={i}>
                  {b.mobile} → {b.leaked_info || 'breached'}
                </li>
              ))}
            </ul>
          ) : data.unavailable ? (
            <p style={{ color: 'orange' }}>ℹ️ {data.unavailable}</p>
          ) : data.error ? (
            <p style={{ color: 'red' }}>❌ Error: {data.error}</p>
          ) : (
            <p style={{ color: 'lightgreen' }}>✅ No breaches found.</p>
          )}

          <h3>📍 Mobile Location</h3>
          {data.location ? (
            data.location.error ? (
              <p style={{ color: 'red' }}>❌ Error: {data.location.error}</p>
            ) : (
              <p>
                Country: {data.location.country} <br />
                Carrier: {data.location.carrier}
              </p>
            )
          ) : (
            <p style={{ color: 'orange' }}>⚠️ No location info</p>
          )}

          <h3>🗺️ Mobile Circle</h3>
          {data.circle ? (
            data.circle.unavailable ? (
              <p style={{ color: 'orange' }}>ℹ️ {data.circle.unavailable}</p>
            ) : data.circle.error ? (
              <p style={{ color: 'red' }}>❌ Error: {data.circle.error}</p>
            ) : (
              <p>
                Operator: {data.circle.operator} <br />
                Circle: {data.circle.circle} <br />
                Series: {data.circle.series}
              </p>
            )
          ) : (
            <p style={{ color: 'orange' }}>⚠️ No circle info</p>
          )}
        </>
      )}

      {type === 'username' && (
        <>
          <h3>🕵️ Username OSINT</h3>
          {data.results ? (
            <ul>
              {Object.entries(data.results).map(([site, info], i) => (
                <li key={i}>
                  {site}: {info.status}
                  {info.profile && (
                    <a
                      href={info.profile}
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{ marginLeft: '8px', color: '#3b82f6' }}
                    >
                      → View Profile
                    </a>
                  )}
                </li>
              ))}
            </ul>
          ) : data.error ? (
            <p style={{ color: 'red' }}>❌ Error: {data.error}</p>
          ) : (
            <p style={{ color: 'orange' }}>⚠️ No results returned</p>
          )}
        </>
      )}
    </div>
  );
}

export default ResultForm;