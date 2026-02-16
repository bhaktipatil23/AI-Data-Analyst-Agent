import React from 'react';

export default function InsightCard({ insight }) {
  if (!insight) return null;

  return (
    <div className="insight-card">
      <h3>AI Insights</h3>
      <p>{insight}</p>
    </div>
  );
}
