# Figma Slide Template Guide for Clinical Command Center

## Overview
Professional, medical-themed presentation showcasing a complex AI platform while maintaining visual clarity. The deck balances technical sophistication with accessibility.

---

## Recommended Slide Structure (15-20 slides)

### SECTION 1: PROBLEM & VISION (3 slides)

#### Slide 1: Title Slide
- **Project name**: "Clinical Command Center"
- **Tagline**: "From Assessment to Action: AI-Powered Clinical Decision Support"
- Team names
- Hackathon name/date
- **Visual**: Subtle hospital/medical background (blurred ICU or vital signs monitor)

#### Slide 2: The Problem
- **Left half**: Statistics/pain points
  - "Nurses manage 8-10 patients simultaneously"
  - "Critical deterioration often missed until too late"
  - "Resource allocation decisions made manually"
- **Right half**: Visual of overwhelmed clinical setting
- **Color scheme**: Dark/serious tones (grays, muted blues)

#### Slide 3: Our Vision
- **Central image**: Conceptual dashboard mockup or workflow diagram
- **Text**: "What if AI could predict risk, prescribe interventions, and optimize resources - all in one platform?"
- **Transition**: From problem (dark) to solution (brighter, cleaner)

---

### SECTION 2: PLATFORM OVERVIEW (2 slides)

#### Slide 4: The Platform - 6 Modules
**Layout**: 2x3 grid or circular hub-and-spoke

Each module gets icon + one-line description:
1. 🎯 **Risk Assessment** - "How sick is this patient?"
2. 🔧 **Intervention Optimizer** - "What should we do?"
3. 👥 **Digital Twins** - "Has this happened before?"
4. 📋 **Triage System** - "Who should handle this?"
5. 🎮 **What-If Scenarios** - "What if we try X?"
6. 📄 **Clinical Reports** - "How do we communicate?"

- **Visual style**: Clean, modern icons with module names
- **Color-code each module** (maintain consistency throughout deck)

#### Slide 5: The Workflow - Patient Journey
- **Layout**: Horizontal flow diagram (left to right)
- Show one patient (P0738) flowing through all 6 modules
- Use arrows to connect modules
- Each module box shows key output in mini format
- **Purpose**: Your "cohesion proof" slide

---

### SECTION 3: LIVE DEMO SLIDES (6 slides - one per module)

**Design Pattern for Each Module Slide:**
- Top banner: Module name + icon
- Left side (40%): "Input" section
- Right side (60%): "Output/Result" section
- Bottom: Key insight in bold callout box

#### Slide 6: Module 1 - Risk Assessment
- **Input**: Table of patient vitals
- **Output**:
  - Large risk badge: "HIGH RISK - 96% confidence"
  - SHAP explanation chart (feature importance bars)
  - Callout: "92% overall accuracy, 95% recall for HIGH risk patients"
- **Color**: Red gradient for HIGH risk

#### Slide 7: Module 2 - Intervention Optimizer ⭐
- **Input**: Current patient state (vitals table)
- **Output**:
  - Before/After comparison (vital signs side-by-side)
  - Arrow graphics showing changes:
    - O2 Sat: 92% → 96% (+4%)
    - Heart Rate: 151 → 115 (-36 bpm)
  - Impact breakdown (pie chart or bar chart)
  - Callout: "AI prescribes interventions, not just predicts risk"
- **Color**: Orange/yellow gradient (optimization theme)

#### Slide 8: Module 3 - Digital Twins ⭐
- **Input**: New patient profile card
- **Output**:
  - 5 patient cards showing digital twins
  - Similarity scores (98%, 95%, 93%, 91%, 89%)
  - Common pattern highlighted: "Sepsis with respiratory involvement"
  - Callout: "Evidence-based decision support from historical cases"
- **Color**: Purple gradient (similarity/matching theme)

#### Slide 9: Module 4 - Ward Triage ⭐
- **Input**: Ward overview (40 patients, risk distribution pie chart)
- **Output**:
  - **3D hospital layout visualization** (THIS IS YOUR WOW MOMENT)
  - Screenshot or mockup of 3D interface showing:
    - Different rooms color-coded by risk level
    - Nurse assignments
    - Monitoring schedule
  - Callout: "Optimal resource allocation with 90%+ accuracy"
- **Color**: Blue gradient (organization/efficiency theme)

#### Slide 10: Module 5 - What-If Scenarios
- **Input**: Proposed interventions (3-4 scenarios)
- **Output**:
  - Comparison bar chart showing risk scores for each scenario
  - Winner highlighted (biggest risk reduction)
  - Timeline estimate
  - Callout: "Evidence-based decision simulation"
- **Color**: Green gradient (exploration/testing theme)

#### Slide 11: Module 6 - Clinical Reports
- **Input**: All previous module data
- **Output**:
  - Split screen showing two report versions:
    - Left: Family-friendly language
    - Right: Clinical/technical language
  - Callout: "Explainable AI for all stakeholders"
- **Color**: Teal gradient (communication theme)

---

### SECTION 4: TECHNICAL DEPTH (2 slides)

#### Slide 12: Architecture & ML Pipeline
- **Layout**: Flowchart/architecture diagram
- **Show**:
  - Data preprocessing
  - Feature engineering (MEWS, Shock Index, etc.)
  - Model training (Logistic Regression, Random Forest, XGBoost)
  - Model registry
  - Dashboard integration
- **Include logos** of tech stack: sklearn, XGBoost, SHAP, Streamlit, Plotly, Three.js (for 3D)
- Keep it visual, minimal text

#### Slide 13: Key Innovations
**Layout**: 3 columns or cards

- **Column 1: Reverse Optimization**
  - "First platform to prescribe interventions via inverse ML"
  - Math notation or algorithm pseudocode (small, for credibility)

- **Column 2: 3D Ward Simulation**
  - "Real-time 3D visualization of hospital resources"
  - Screenshot of 3D model

- **Column 3: Integrated Ecosystem**
  - "6 modules, 1 shared data foundation"
  - Connection diagram

---

### SECTION 5: IMPACT & VALIDATION (3 slides)

#### Slide 14: Results & Validation
**Layout**: Metrics dashboard style

- **Key metrics** in large numbers:
  - 92% overall accuracy
  - 95% HIGH risk recall
  - 82% precision for HIGH risk
  - 90%+ triage optimization accuracy
- Include confusion matrix or ROC curve (small, tasteful)
- Bar chart comparing your model to traditional scores (NEWS, MEWS)

#### Slide 15: Real-World Impact
**Layout**: Before/After comparison

- **Before**: Manual process (slow, error-prone, resource waste)
- **After**: AI-assisted process (fast, accurate, optimized)
- **Include estimated impact metrics**:
  - "30% reduction in response time to high-risk patients"
  - "20% better nurse workload distribution"
  - "50% faster intervention planning"
- Icons/graphics for each metric

#### Slide 16: Deployment Readiness
**Layout**: Checklist or roadmap

- **Current State**:
  - ✅ Validated on 1000-patient dataset
  - ✅ Streamlit dashboard (production-ready)
  - ✅ Explainable AI (SHAP integration)

- **Future Integration**:
  - EHR systems (HL7/FHIR APIs)
  - Real-time vital sign feeds
  - Mobile app for bedside use

- **Visual**: Hospital IT infrastructure diagram

---

### SECTION 6: CLOSING (2 slides)

#### Slide 17: Demo Highlight Reel
- **Layout**: Screenshot montage (4-6 screenshots)
- Best visuals from each module
- No text needed - pure visual impact
- This is for judges flipping through later

#### Slide 18: Thank You + Q&A
- Team photo (if available)
- Contact info / GitHub repo
- Call to action: "Ready to revolutionize clinical decision support"
- Keep it clean and minimal

---

## Visual Design System

### Color Palette

#### Primary Colors (Risk Levels)
- **Normal**: `#2ECC71` (Green)
- **Low**: `#3498DB` (Blue)
- **Medium**: `#F39C12` (Orange)
- **High**: `#E74C3C` (Red)

#### Secondary Colors (Modules)
- **Module 1 (Assessment)**: `#E74C3C` (Red)
- **Module 2 (Optimizer)**: `#F39C12` (Orange)
- **Module 3 (Twins)**: `#9B59B6` (Purple)
- **Module 4 (Triage)**: `#3498DB` (Blue)
- **Module 5 (Scenarios)**: `#2ECC71` (Green)
- **Module 6 (Reports)**: `#1ABC9C` (Teal)

#### Neutral Colors
- **Background**: `#FFFFFF` (White) or `#F8F9FA` (Light gray)
- **Text**: `#2C3E50` (Dark blue-gray)
- **Accent**: `#34495E` (Medium gray)

### Typography

**Fonts**:
- **Headings**: Bold, sans-serif (Montserrat, Inter, or Poppins)
- **Body text**: Clean sans-serif (Roboto, Open Sans)
- **Data/Numbers**: Monospace or geometric sans-serif for credibility

**Hierarchy**:
- Slide titles: 36-48pt
- Section headers: 24-32pt
- Body text: 16-20pt
- Captions: 12-14pt

### Layout Principles

1. **Whitespace is your friend** - Don't overcrowd slides
2. **Consistent margins** - Use 60-80px margins on all sides
3. **Alignment** - Everything should snap to a grid
4. **Visual hierarchy** - Most important info = biggest/boldest
5. **Rule of thirds** - Place key visuals at intersection points

### Graphics & Icons

- Use medical/healthcare icons (stethoscope, heart rate, hospital bed)
- Data visualization: Plotly-style charts (modern, clean, interactive-looking)
- 3D mockup: Render from Three.js or use Figma 3D mockup plugins
- Screenshots: Add subtle shadows/borders to make them pop
- **Avoid**: Clip art, cheesy stock photos, overly busy backgrounds

### Animation Notes (for presentation mode)

- **Slide transitions**: Fade or slide (nothing flashy)
- **Build animations**: Reveal bullet points one at a time on workflow slides
- **No animations on demo slides** - You want to control pacing live

---

## Figma-Specific Tips

### Master Slides/Components

Create reusable components:
- **Module card** - Standardized box for each module
- **Metric card** - For displaying key numbers
- **Patient card** - For showing vital signs
- **Before/After comparison** - Reusable split-screen layout

### Page Organization in Figma

```
Pages:
├─ 📋 Slide Master (all reusable components)
├─ 🎨 Design System (colors, typography, spacing)
├─ 📊 Section 1: Problem & Vision
├─ 🏥 Section 2: Platform Overview
├─ 💻 Section 3: Live Demo
├─ 🔬 Section 4: Technical Depth
├─ 📈 Section 5: Impact & Validation
└─ 👋 Section 6: Closing
```

### Export Settings

- Export as PDF (for presentation)
- Export key slides as PNG (for backup/social media)
- Create 16:9 aspect ratio frames (1920x1080px)

---

## Pro Tips for Maximum Impact

1. **Tell a story, not just facts** - Each slide should flow into the next
2. **Use real data** - Show actual predictions from your test set
3. **Highlight the "wow" modules** - Spend more visual real estate on Modules 2, 3, 4
4. **Make numbers big** - 92% accuracy should be HUGE on the slide
5. **Use color strategically** - RED for problems/HIGH risk, GREEN for solutions/improvements
6. **One key message per slide** - If you can't summarize a slide in one sentence, it's too busy
7. **Practice with the deck** - Design should support your narrative, not compete with it

---

## Sample Slide Mockup

### Example: Slide 9 (Ward Triage Module)

```
┌─────────────────────────────────────────────────────┐
│  [Module 4 Icon] WARD TRIAGE OPTIMIZER              │ ← Header (blue gradient)
├─────────────────────────────────────────────────────┤
│                                                      │
│  INPUT                      OUTPUT                   │
│  ┌────────────────┐         ┌─────────────────────┐ │
│  │ 40 Patients    │         │  3D HOSPITAL VIEW   │ │
│  │ ■ 12 HIGH      │         │                     │ │
│  │ ■ 15 MEDIUM    │         │  [Screenshot of     │ │
│  │ ■ 10 LOW       │         │   3D ward with      │ │
│  │ ■ 3 NORMAL     │         │   color-coded rooms]│ │
│  │                │         │                     │ │
│  │ 5 Nurses       │         │  Nurse assignments: │ │
│  └────────────────┘         │  • Nurse 1: 4 HIGH  │ │
│                             │  • Nurse 2: 3 HIGH  │ │
│                             │  • Workload: 92% ✓  │ │
│                             └─────────────────────┘ │
│                                                      │
│  ┌─────────────────────────────────────────────┐   │
│  │ 💡 Optimal allocation achieves 90%+         │   │
│  │    accuracy with balanced nurse workload    │   │
│  └─────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

---

## Implementation Checklist

- [ ] Set up Figma file with proper page structure
- [ ] Create design system (colors, typography, components)
- [ ] Build slide master templates
- [ ] Create Section 1: Problem & Vision (3 slides)
- [ ] Create Section 2: Platform Overview (2 slides)
- [ ] Create Section 3: Live Demo (6 slides)
- [ ] Create Section 4: Technical Depth (2 slides)
- [ ] Create Section 5: Impact & Validation (3 slides)
- [ ] Create Section 6: Closing (2 slides)
- [ ] Add real data and screenshots from platform
- [ ] Review flow and narrative coherence
- [ ] Export as PDF
- [ ] Practice presentation timing

---

**Good luck! 🚀**
