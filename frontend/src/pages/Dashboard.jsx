import React, { useState } from "react";
import apiClient from "../api/apiClient";
import QueryInput from "../components/QueryInput";
import ChartView from "../components/ChartView";
import DataTable from "../components/DataTable";
import InsightCard from "../components/InsightCard";
import "./Dashboard.css";

export default function Dashboard() {
  const [data, setData] = useState([]);
  const [chartConfig, setChartConfig] = useState({});
  const [insight, setInsight] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleQuery = async (query) => {
    setLoading(true);
    setError(null);
    try {
      const res = await apiClient.post("/query", { user_input: query });
      setData(res.data.data_table || []);
      setChartConfig(res.data.chart_config || {});
      setInsight(res.data.insight || "");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard">
      <h1>AI Data Analyst Agent</h1>
      <QueryInput onSubmit={handleQuery} />
      {loading && <p>Loading...</p>}
      {error && <p style={{ color: "red" }}>Error: {error}</p>}
      {!insight && (!data || data.length === 0) && (
        <div className="dashboard-empty">
          <div className="dashboard-empty-icon">⬡</div>
          <p>
            <strong>All charts and insights will be shown here.</strong>
            <br />
            Ask a question above to get started.
          </p>
        </div>
      )}
      <InsightCard insight={insight} />
      <ChartView chartConfig={chartConfig} data={data} />
      <DataTable data={data} />
    </div>
  );
}
