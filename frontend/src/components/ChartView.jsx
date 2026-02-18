import React from 'react';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, LineElement, PointElement, ArcElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar, Line, Pie } from 'react-chartjs-2';
import './ChartView.css';

ChartJS.register(CategoryScale, LinearScale, BarElement, LineElement, PointElement, ArcElement, Title, Tooltip, Legend);

export default function ChartView({ chartConfig, data }) {
  console.log('ChartView - chartConfig:', chartConfig);
  console.log('ChartView - data:', data);

  if (!chartConfig || !chartConfig.type) {
    console.log('No chart config');
    return null;
  }

  if (!data || data.length === 0) {
    console.log('No data for chart');
    return null;
  }

  const renderChart = () => {
    try {
      const xKey = chartConfig.x || Object.keys(data[0])[0];
      const yKey = chartConfig.y || Object.keys(data[0])[1];

      console.log('Chart keys - x:', xKey, 'y:', yKey);
      console.log('Sample data:', data[0]);

      // Extract and convert data to numbers
      const labels = data.map(row => String(row[xKey]));
      const values = data.map(row => {
        const val = row[yKey];
        // Convert to number if it's a string
        return typeof val === 'string' ? parseFloat(val) || 0 : Number(val) || 0;
      });

      console.log('Chart labels:', labels);
      console.log('Chart values:', values);

      const chartData = {
        labels: labels,
        datasets: [{
          label: yKey,
          data: values,
          backgroundColor: [
            'rgba(75, 192, 192, 0.6)',
            'rgba(54, 162, 235, 0.6)',
            'rgba(255, 206, 86, 0.6)',
            'rgba(255, 99, 132, 0.6)',
            'rgba(153, 102, 255, 0.6)',
            'rgba(255, 159, 64, 0.6)',
          ],
          borderColor: [
            'rgba(75, 192, 192, 1)',
            'rgba(54, 162, 235, 1)',
            'rgba(255, 206, 86, 1)',
            'rgba(255, 99, 132, 1)',
            'rgba(153, 102, 255, 1)',
            'rgba(255, 159, 64, 1)',
          ],
          borderWidth: 2,
        }]
      };

      const options = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: true, position: 'top' },
          title: { display: true, text: `${yKey} by ${xKey}` }
        },
        scales: {
          y: {
            beginAtZero: true
          }
        }
      };

      console.log('Rendering chart type:', chartConfig.type);

      // Force bar chart for now to test
      const chartType = chartConfig.type.toLowerCase();
      
      if (chartType === 'table' || chartType === 'none') {
        // If backend says table, still try to render a bar chart
        return <Bar data={chartData} options={options} />;
      }

      switch(chartType) {
        case 'bar':
          return <Bar data={chartData} options={options} />;
        case 'line':
          return <Line data={chartData} options={options} />;
        case 'pie':
          return <Pie data={chartData} options={options} />;
        default:
          return <Bar data={chartData} options={options} />;  // Default to bar chart
      }
    } catch (error) {
      console.error('Chart rendering error:', error);
      return <p className="chart-error">Error rendering chart: {error.message}</p>;
    }
  };

  return (
    <div className="chart-view">
      <h3>📊 Visualization</h3>
      <div className="chart-container">
        {renderChart()}
      </div>
    </div>
  );
}
