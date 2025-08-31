# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Responsible AI Learning Framework that combines educational Python examples with a full-stack web application (Learning Management System). The project demonstrates responsible AI practices including bias detection, fairness metrics, explainable AI, and privacy-preserving techniques.

## Architecture

### Three-Component System
1. **Python Examples** (`examples/`, `utils/`) - Educational responsible AI demonstrations
2. **Node.js/Express Backend** (`server/`) - REST API with SQLite database 
3. **React/TypeScript Frontend** (`client/`) - Learning management system interface

### Key Components
- **Bias Detection**: Synthetic hiring datasets with controllable bias (`examples/bias_detection.py`)
- **Fairness Metrics**: Comprehensive evaluation toolkit (`utils/fairness_metrics.py`)
- **Privacy Techniques**: Differential privacy, k-anonymity, federated learning (`examples/privacy_techniques.py`)
- **Explainable AI**: Feature importance and model interpretation (`examples/explainable_ai.py`)
- **Model Documentation**: Automated model cards generation (`utils/model_cards.py`)

## Development Commands

### Full-Stack Development
```bash
# Run both frontend and backend concurrently
npm run dev

# Run backend only (Express server on port 3001)
npm run server

# Run frontend only (React dev server on port 3000)
npm run client

# Build production frontend
npm run build
```

### Python Environment Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run setup script (creates directories and installs packages)
python setup.py

# Run all responsible AI examples
python run_examples.py

# Run individual examples
python examples/bias_detection.py
python examples/explainable_ai.py
python examples/privacy_techniques.py
python utils/fairness_metrics.py
python utils/model_cards.py
```

### Frontend Testing
```bash
cd client
npm test          # Run React tests
npm run build     # Production build
```

## Database Schema

SQLite database (`server/database/lms.db`) with tables:
- `users` - User authentication and profiles
- `courses` - Course metadata and structure  
- `lessons` - Individual lesson content and code templates
- `user_progress` - Learning progress tracking
- `assessments` - Quizzes and evaluations
- `user_submissions` - Code submissions and scores

## API Structure

RESTful API with routes:
- `/api/auth` - Authentication (login, register, JWT tokens)
- `/api/courses` - Course management and enrollment
- `/api/users` - User profile management
- `/api/progress` - Learning progress tracking

## Frontend Architecture

React application with:
- **Authentication**: JWT-based auth with context provider (`contexts/AuthContext.tsx`)
- **Routing**: Protected routes with role-based access
- **Components**: Reusable UI components including Monaco code editor
- **Pages**: Dashboard, courses, lessons, profile management

## Python Dependencies

Core ML/AI libraries:
- `pandas`, `numpy`, `scikit-learn` - Data processing and ML
- `matplotlib`, `seaborn`, `plotly` - Visualization
- `shap`, `lime` - Explainable AI
- `fairlearn`, `aif360` - Fairness evaluation
- `tensorflow` - Deep learning (for privacy examples)

## Key Files for Modification

- `server/app.js` - Main Express application setup
- `client/src/App.tsx` - React application entry point
- `server/database/schema.js` - Database initialization
- `examples/bias_detection.py` - Main bias detection demonstration
- `utils/fairness_metrics.py` - Fairness evaluation toolkit

## Testing Strategy

No comprehensive test suite currently implemented. When adding tests:
- Use `react-scripts test` for frontend React components
- Consider `pytest` for Python examples and utilities
- Test API endpoints with tools like Jest or Mocha

## Educational Focus

This codebase prioritizes educational clarity over production optimization. Code includes extensive comments explaining responsible AI concepts, bias sources, and mitigation strategies.