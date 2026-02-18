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

      const chartType = chartConfig.type.toLowerCase();

      // For pie chart with single column (just categories), count occurrences
      if (chartType === 'pie' && xKey === yKey) {
        // Count frequency of each category
        const counts = {};
        data.forEach(row => {
          const val = row[xKey];
          counts[val] = (counts[val] || 0) + 1;
        });

        const labels = Object.keys(counts);
        const values = Object.values(counts);

        console.log('Pie chart labels:', labels);
        console.log('Pie chart values:', values);

        const chartData = {
          labels: labels,
          datasets: [{
            label: xKey,
            data: values,
            backgroundColor: [
              'rgba(75, 192, 192, 0.6)',
              'rgba(54, 162, 235, 0.6)',
              'rgba(255, 206, 86, 0.6)',
              'rgba(255, 99, 132, 0.6)',
              'rgba(153, 102, 255, 0.6)',
              'rgba(255, 159, 64, 0.6)',
              'rgba(201, 203, 207, 0.6)',
              'rgba(255, 99, 71, 0.6)',
            ],
            borderColor: 'white',
            borderWidth: 2,
          }]
        };

        const options = {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: true, position: 'right' },
            title: { display: true, text: `Distribution of ${xKey}` }
          }
        };

        return <Pie data={chartData} options={options} />;
      }

      // For bar/line charts
      const labels = data.map(row => String(row[xKey]));
      const values = data.map(row => {
        const val = row[yKey];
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

      console.log('Rendering chart type:', chartType);

      if (chartType === 'table' || chartType === 'none') {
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
          return <Bar data={chartData} options={options} />;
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
