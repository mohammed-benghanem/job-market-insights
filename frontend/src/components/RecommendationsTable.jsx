import React from "react";

export default function RecommendationsTable({ recos }) {
  if (!recos || recos.length === 0) return null;

  return (
    <div className="card">
      <h3>Top Formations Recommandées</h3>

      <table>
        <thead>
          <tr>
            <th>Université</th>
            <th>Programme</th>
            <th>Domaine</th>
            <th>Score</th>
            <th>Compétences manquantes</th>
          </tr>
        </thead>

        <tbody>
          {recos.map((r, i) => (
            <tr key={i}>
              <td>{r["Nom de l'Université/École"]}</td>
              <td>{r["Nom du Programme/Diplôme"]}</td>
              <td>{r["Domaine(s) IT Couvert(s)"]}</td>
              <td>{Number(r.final_score).toFixed(3)}</td>
              <td>{r.missing_skills}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
