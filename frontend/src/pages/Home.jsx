import React, { useState } from "react";
import api from "../api/client";
import JobForm from "../components/JobForm";
import PredictionCard from "../components/PredictionCard";
import RecommendationsTable from "../components/RecommendationsTable";

export default function Home() {
  const [loading, setLoading] = useState(false);
  const [category, setCategory] = useState("");
  const [recos, setRecos] = useState([]);

  const handleSubmit = async (form) => {
    setLoading(true);
    setCategory("");
    setRecos([]);

    try {
      const res = await api.post("/recommend", form);
      setCategory(res.data.predicted_category);
      setRecos(res.data.recommendations);
    } catch (err) {
      alert("Erreur API: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1 className="title">Job Market Insights</h1>
      <p className="subtitle">
        Prédire une catégorie métier et recommander des formations adaptées.
      </p>

      <JobForm onSubmit={handleSubmit} loading={loading} />

      <PredictionCard category={category} />

      <RecommendationsTable recos={recos} />
    </div>
  );
}
