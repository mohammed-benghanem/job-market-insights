import React, { useState } from "react";

export default function JobForm({ onSubmit, loading }) {
  const [form, setForm] = useState({
    title: "",
    description: "",
    requirements: "",
    skills: "",
    top_n: 10,
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleClick = () => {
    onSubmit(form);
  };

  return (
    <div className="card">
      <h2>Nouvelle Offre</h2>

      <label>Titre</label>
      <input
        name="title"
        placeholder="ex: Développeur Full Stack"
        value={form.title}
        onChange={handleChange}
      />

      <label>Description</label>
      <textarea
        name="description"
        placeholder="Décris le poste..."
        value={form.description}
        onChange={handleChange}
        rows={5}
      />

      <label>Exigences</label>
      <textarea
        name="requirements"
        placeholder="ex: 3 ans d'expérience, Bac+5..."
        value={form.requirements}
        onChange={handleChange}
        rows={3}
      />

      <label>Compétences</label>
      <input
        name="skills"
        placeholder="ex: Python, Django, React, SQL"
        value={form.skills}
        onChange={handleChange}
      />

      <label>Top N recommandations</label>
      <input
        type="number"
        min="1"
        max="20"
        name="top_n"
        value={form.top_n}
        onChange={handleChange}
      />

      <button onClick={handleClick} disabled={loading}>
        {loading ? "Analyse en cours..." : "Prédire & Recommander"}
      </button>
    </div>
  );
}
