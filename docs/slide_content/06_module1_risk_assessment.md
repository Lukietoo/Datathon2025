# Slide 6: Module 1 - Risk Assessment

## Content

### Header
🎯 **MODULE 1: RISK ASSESSMENT**
"How sick is this patient?"

### Input Section (Left 40%)

#### Patient Vitals Table
| Vital Sign | Value | Normal Range |
|------------|-------|--------------|
| Heart Rate | 151 bpm | 60-100 |
| O2 Saturation | 92% | 95-100% |
| Respiratory Rate | 28 | 12-20 |
| Temperature | 38.9°C | 36.5-37.5°C |
| Blood Pressure | 158/95 | 120/80 |
| Consciousness | Alert | Alert |

#### Patient Info
- Patient ID: P0738
- Age: 67
- Diagnosis: Pneumonia

### Output Section (Right 60%)

#### Risk Badge (Large, Prominent)
```
┌─────────────────────────┐
│                         │
│    🚨 HIGH RISK         │
│    96% Confidence       │
│                         │
└─────────────────────────┘
```

#### SHAP Explanation (Feature Importance)
Bar chart showing:
- Heart Rate: ████████████ (Most important)
- O2 Saturation: ██████████
- Respiratory Rate: ████████
- Temperature: ██████
- Blood Pressure: ████
- Age: ███

#### Key Metrics Box
- **Model Accuracy**: 92%
- **HIGH Risk Recall**: 95%
- **HIGH Risk Precision**: 82%

### Callout Box (Bottom)
💡 **92% overall accuracy, 95% recall for HIGH risk patients**
Early warning system catches deterioration before it's too late

## Visual Design

### Layout
```
┌──────────────────────────────────────────────────────────┐
│  🎯 MODULE 1: RISK ASSESSMENT                            │
│  "How sick is this patient?"                             │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  INPUT                        OUTPUT                     │
│  ┌─────────────────┐         ┌──────────────────────┐  │
│  │ Patient P0738   │         │                      │  │
│  │                 │         │   🚨 HIGH RISK       │  │
│  │ Vitals:         │         │   96% Confidence     │  │
│  │ • HR: 151 ❌    │         │                      │  │
│  │ • O2: 92% ❌    │         └──────────────────────┘  │
│  │ • RR: 28 ❌     │                                   │
│  │ • Temp: 38.9 ❌ │         SHAP Explanation:         │
│  │ • BP: 158/95 ❌ │         [Bar chart showing        │
│  │                 │          feature importance]      │
│  └─────────────────┘                                   │
│                              Accuracy: 92%             │
│                              Recall: 95%               │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │ 💡 92% accuracy, 95% recall for HIGH risk         │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### Color Scheme
- **Primary**: Red (`#E74C3C`) for HIGH risk
- **Header**: Red gradient
- **Risk badge**: Bold red background with white text
- **Warning indicators**: Red ❌ for abnormal vitals
- **Charts**: Red bars in SHAP plot

### Typography
- Risk percentage: Very large (72pt+)
- "HIGH RISK": Bold, uppercase (36pt)
- Vitals: Monospace font for data credibility

## Design Elements

### Risk Badge
- Large, impossible to miss
- Red background
- White text
- Drop shadow for emphasis
- Alert icon (🚨)

### SHAP Chart
- Horizontal bar chart
- Most important features at top
- Red gradient bars
- Feature names on left, values on right
- Clean, modern Plotly style

### Vitals Table
- Clean grid
- Abnormal values highlighted in red
- Normal ranges shown for context
- Icons (❌ or ⚠️) for quick scanning

## Notes
- This establishes the "input → output" pattern used for all demo slides
- SHAP chart provides explainability (critical for medical AI)
- Large risk percentage is the hero element
- Real data from your test set is powerful here
- Color RED throughout reinforces HIGH risk message
