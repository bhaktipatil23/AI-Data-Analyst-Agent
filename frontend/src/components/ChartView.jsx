import React from 'react';

export default function ChartView({ chartConfig }) {
  if (!chartConfig || !chartConfig.type) return null;

  return (
    <div className="chart-view">
      <h3>Visualization</h3>
      <p>Chart Type: {chartConfig.type}</p>
      <pre>{JSON.stringify(chartConfig, null, 2)}</pre>
    </div>
  );
}
