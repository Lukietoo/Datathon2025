# Slide 12: Architecture & ML Pipeline

## Content

### Header
**TECHNICAL ARCHITECTURE**
End-to-End ML Pipeline

### Architecture Flow Diagram

#### Data Layer
```
Raw Patient Data (EHR/CSV)
    ↓
Data Preprocessing
• Missing value imputation
• Outlier detection
• Data normalization
• Timestamp alignment
```

#### Feature Engineering Layer
```
Feature Engineering
• MEWS (Modified Early Warning Score)
• Shock Index (HR/SBP)
• Pulse Pressure
• Respiratory distress indicators
• Temporal features
• Comorbidity encoding
    ↓
Feature Matrix (1000 patients × 15 features)
```

#### Model Training Layer
```
Model Training & Selection
┌──────────────┬──────────────┬──────────────┐
│ Logistic    │ Random       │ XGBoost      │
│ Regression  │ Forest       │ (Selected)   │
│             │              │              │
│ Acc: 87%    │ Acc: 90%     │ Acc: 92% ⭐  │
└──────────────┴──────────────┴──────────────┘
    ↓
Cross-Validation (5-fold)
    ↓
Hyperparameter Tuning (GridSearchCV)
    ↓
Model Registry
```

#### Inference & Explainability Layer
```
Model Inference
    ↓
Risk Prediction + SHAP Explanation
    ↓
Intervention Optimization (Inverse ML)
    ↓
Dashboard Integration
```

#### Application Layer
```
Streamlit Dashboard
• Real-time predictions
• Interactive visualizations
• 3D ward simulation (Three.js)
• Report generation
```

### Tech Stack Logos/Icons

**Machine Learning**:
- scikit-learn (preprocessing, Logistic Regression, Random Forest)
- XGBoost (primary model)
- SHAP (explainability)
- NumPy, Pandas (data manipulation)

**Visualization & Dashboard**:
- Streamlit (web app framework)
- Plotly (interactive charts)
- Three.js (3D ward visualization)
- Matplotlib/Seaborn (static plots)

**Infrastructure**:
- Python 3.9+
- Git (version control)
- Docker (optional: containerization)

### Key Technical Decisions

**Why XGBoost?**
- Best performance on imbalanced data
- Native support for missing values
- Feature importance built-in
- Fast inference (<10ms per prediction)

**Why SHAP?**
- Model-agnostic explanations
- Clinical interpretability
- Feature contribution visualization
- Trusted in healthcare AI

## Visual Design

### Layout
```
┌──────────────────────────────────────────────────────────┐
│  TECHNICAL ARCHITECTURE                                  │
│  End-to-End ML Pipeline                                  │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  [RAW DATA] → [PREPROCESSING] → [FEATURE ENG]           │
│                                                          │
│  ┌────────┐      ┌────────┐      ┌──────────┐          │
│  │  CSV   │  →   │ Clean  │  →   │  MEWS    │          │
│  │  EHR   │      │ Impute │      │  Shock   │          │
│  │ Vitals │      │  Norm  │      │  Pulse   │          │
│  └────────┘      └────────┘      └──────────┘          │
│                                       ↓                  │
│              [MODEL TRAINING]                            │
│  ┌─────────────────────────────────────────┐            │
│  │  Logistic  │  Random Forest  │ XGBoost  │            │
│  │   87%      │      90%        │   92% ⭐ │            │
│  └─────────────────────────────────────────┘            │
│                       ↓                                  │
│              [MODEL REGISTRY]                            │
│                       ↓                                  │
│  [INFERENCE + SHAP] → [DASHBOARD] → [6 MODULES]        │
│                                                          │
│  ─────────────────────────────────────────────          │
│  TECH STACK:                                             │
│  [sklearn] [XGBoost] [SHAP] [Streamlit] [Plotly]       │
│  [Three.js] [NumPy] [Pandas]                            │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

### Color Scheme
- **Background**: White or light gray (`#F8F9FA`)
- **Boxes**: Clean rectangles with subtle shadows
- **Arrows**: Bold, directional (→)
- **Highlight**: Blue/teal for selected model (`#3498DB`)
- **Logos**: Full color (official brand colors)

### Visual Elements

#### Flowchart Style
- Clean, modern boxes
- Connecting arrows
- Layered architecture (top to bottom or left to right)
- Color coding by layer:
  - Data: Light blue
  - Features: Light purple
  - Models: Light green
  - Application: Light orange

#### Model Comparison
- Side-by-side cards
- Accuracy prominently displayed
- Star/checkmark on selected model
- Brief reason for selection

#### Tech Stack Display
- Official logos in a row
- OR: Circular badges
- Clean, organized layout
- Group by category

## Design Elements

### Architecture Diagram
- Use standardized architecture diagram style
- Icons for each component
- Clear data flow direction
- Minimal text, maximum clarity

### Performance Metrics
- Large numbers for model accuracy
- Comparison table or bar chart
- Highlight best performer

## Notes
- **Purpose**: Show technical depth without overwhelming
- Keep it visual, not text-heavy
- Judges appreciate seeing the "how" not just "what"
- Architecture diagram should be clean and professional
- Don't list every library - focus on key technologies
- Mention deployment readiness (Streamlit = production-ready)
- Can add: "< 10ms inference time" for real-time capability
- If you have Docker/cloud deployment, mention it
- Tech stack logos add visual interest and credibility
- Keep model comparison simple - just accuracies
