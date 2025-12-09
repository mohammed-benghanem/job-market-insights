import React from "react";

export default function PredictionCard({ category }) {
  if (!category) return null;

  return (
    <div className="card">
      <h3>Catégorie prédite</h3>
      <span className="badge">{category}</span>
    </div>
  );
}
