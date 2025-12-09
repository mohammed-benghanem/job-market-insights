# Job Market Insights

**Job Market Insights** est une application web permettant d'analyser le marché de l'emploi. Elle utilise des techniques de Machine Learning pour prédire la catégorie d'une offre d'emploi à partir de sa description et recommander des universités ou formations adaptées aux compétences requises.

## 🚀 Fonctionnalités

- **Prédiction de Catégorie** : Analyse le titre et la description d'une offre d'emploi pour prédire sa catégorie professionnelle.
- **Recommandation de Formations** : Suggère des universités et des formations pertinentes en fonction des exigences et des compétences demandées par l'offre.
- **Interface Intuitive** : Une interface utilisateur simple et réactive pour saisir les détails de l'offre et visualiser les résultats.

## 🛠️ Architecture Technique

Le projet est divisé en deux parties principales :

### Backend (API)
- **Langage** : Python
- **Framework** : FastAPI
- **Data Science & ML** : Pandas, NumPy, Scikit-learn, NLTK
- **Serveur** : Uvicorn

### Frontend (Interface Utilisateur)
- **Langage** : JavaScript
- **Framework** : React
- **Appels API** : Axios
- **Styles** : CSS Modules

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir installé :
- [Python 3.8+](https://www.python.org/)
- [Node.js 14+](https://nodejs.org/)
- [npm](https://www.npmjs.com/)

## 🔧 Installation et Démarrage

### 1. Backend

1.  Installez les dépendances Python (à la racine du projet) :
    ```bash
    pip install -r requirements.txt
    ```

2.  Lancez le serveur API (depuis le dossier `backend`) :
    ```bash
    cd backend
    uvicorn app.main:app --reload
    ```
    L'API sera accessible à l'adresse `http://localhost:8000`.

### 2. Frontend

1.  Accédez au dossier `frontend` :
    ```bash
    cd frontend
    ```

2.  Installez les dépendances Node.js :
    ```bash
    npm install
    ```

3.  Lancez l'application React :
    ```bash
    npm start
    ```
    L'application s'ouvrira dans votre navigateur à l'adresse `http://localhost:3000`.

## 📂 Structure du Projet

```
job-market-insights/
├── backend/            # Code source de l'API FastAPI
│   ├── app/
│   │   ├── api/        # Routes et schémas de l'API
│   │   ├── services/   # Logique métier (ML, Recommandation)
│   │   └── main.py     # Point d'entrée de l'application
├── frontend/           # Code source de l'application React
│   ├── src/
│   │   ├── components/ # Composants réutilisables
│   │   ├── pages/      # Pages de l'application
│   │   └── api/        # Configuration du client API
├── data/               # Données utilisées pour l'entraînement/analyse
├── notebooks/          # Notebooks Jupyter pour l'exploration des données
└── requirements.txt    # Dépendances Python
```
