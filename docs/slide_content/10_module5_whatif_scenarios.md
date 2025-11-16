# Slide 10: Module 5 - What-If Scenarios

## Content

### Header
🎮 **MODULE 5: WHAT-IF SCENARIOS**
"What if we try X?"
**Evidence-Based Decision Simulation**

### Input Section (Left 40%)

#### Patient Context
**Patient P0738 - Current Risk: 96% (HIGH)**

#### Proposed Intervention Scenarios

**Scenario 1: Conservative**
- Monitor closely
- Basic O2 support (2L/min)
- Oral antipyretics
- Re-assess in 2 hours

**Scenario 2: Moderate (AI Recommended)**
- Increase O2 to 4L/min
- IV fluid bolus (500mL)
- IV antibiotics
- Monitor q15min

**Scenario 3: Aggressive**
- High-flow O2 (10L/min)
- Rapid IV hydration (1000mL)
- Broad-spectrum IV antibiotics
- Prepare for ICU transfer

**Scenario 4: ICU Transfer**
- Immediate ICU admission
- Intubation readiness
- Invasive monitoring
- Full critical care protocol

**Question**: Which scenario achieves best risk reduction with optimal resource use?

### Output Section (Right 60%)

#### Scenario Comparison (Bar Chart)

```
Risk Reduction Comparison
─────────────────────────────────────────────
Scenario 1:  96% → 78%  ████░░░░░░  (18% ↓)
Scenario 2:  96% → 45%  ████████░░  (51% ↓) ⭐ OPTIMAL
Scenario 3:  96% → 38%  █████████░  (58% ↓)
Scenario 4:  96% → 25%  ██████████  (71% ↓)
```

#### Detailed Analysis of Optimal Scenario (Scenario 2)

**Predicted Outcomes**:
- **Risk Score**: 96% → 45% (MEDIUM)
- **Time to Stabilization**: 3-4 hours
- **Success Probability**: 87%
- **Resource Cost**: Moderate ($$)

**Expected Vital Changes**:
- O2 Sat: 92% → 96%
- Heart Rate: 151 → 115 bpm
- Respiratory Rate: 28 → 20
- Temperature: 38.9°C → 37.8°C

**Reasoning**:
- ✅ Significant risk reduction (51%)
- ✅ Balanced resource utilization
- ✅ High success probability (87%)
- ✅ Avoids unnecessary ICU admission
- ⚠️ Requires close monitoring

#### Resource Comparison Table

| Scenario | Cost | Staff Time | ICU Bed | Risk Reduction |
|----------|------|------------|---------|----------------|
| 1: Conservative | $ | 1 hr | No | 18% |
| 2: Moderate ⭐ | $$ | 2 hr | No | 51% |
| 3: Aggressive | $$$ | 3 hr | No | 58% |
| 4: ICU Transfer | $$$$ | 4+ hr | Yes | 71% |

### Callout Box (Bottom)
💡 **Evidence-based decision simulation**
Compare outcomes before committing resources - optimize for patient safety AND efficiency

## Visual Design

### Layout
```
┌──────────────────────────────────────────────────────────┐
│  🎮 MODULE 5: WHAT-IF SCENARIOS                          │
│  "What if we try X?" | Decision Simulation               │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  INPUT                        OUTPUT                     │
│  ┌─────────────────┐         ┌──────────────────────┐  │
│  │ Patient P0738   │         │ RISK REDUCTION       │  │
│  │ Current: 96%    │         │                      │  │
│  │                 │         │ S1: 96%→78% ████░░   │  │
│  │ Scenarios:      │         │ S2: 96%→45% ████████ │  │
│  │                 │         │     ⭐ OPTIMAL        │  │
│  │ 1️⃣ Conservative │         │ S3: 96%→38% █████████│  │
│  │   Monitor+Basic │         │ S4: 96%→25% ██████████│  │
│  │                 │         └──────────────────────┘  │
│  │ 2️⃣ Moderate     │                                   │
│  │   O2+IV+Abx     │         SCENARIO 2 DETAILS:      │
│  │                 │         • Risk: 45% (MEDIUM)     │
│  │ 3️⃣ Aggressive   │         • Time: 3-4 hrs          │
│  │   High-flow O2  │         • Success: 87%           │
│  │                 │         • Cost: Moderate         │
│  │ 4️⃣ ICU Transfer │         • Avoids ICU ✅          │
│  │   Full critical │                                   │
│  │                 │         [Resource table]         │
│  └─────────────────┘                                   │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │ 💡 Compare outcomes before committing resources   │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### Color Scheme
- **Primary**: Green (`#2ECC71`) gradient
- **Header**: Green gradient background
- **Optimal scenario**: Gold star (⭐) and highlight
- **Risk levels**: Color-coded (Red → Yellow → Green)
- **Resource costs**: Dollar signs ($, $$, $$$, $$$$)

### Visual Elements

#### Comparison Bar Chart
- Horizontal bars showing risk reduction
- Longer bars = better risk reduction
- Color gradient from red (low reduction) to green (high reduction)
- Star icon (⭐) marking optimal choice
- Clear labels with before/after values

#### Scenario Cards (Input)
- Numbered scenarios (1️⃣, 2️⃣, 3️⃣, 4️⃣)
- Brief description of each approach
- Progressive intensity (conservative → aggressive)

#### Resource Table
- Clean grid layout
- Visual indicators ($ symbols for cost)
- Color-coded best values
- Highlight optimal row

## Design Elements

### Optimal Scenario Highlight
- Gold/yellow background tint
- Star icon (⭐)
- Border to make it stand out
- Enlarged or bold text

### Decision Matrix
- Multi-criteria visualization showing:
  - Risk reduction (primary axis)
  - Cost (secondary axis)
  - Time (tertiary axis)
- Scatter plot or radar chart showing trade-offs

### Success Probability
- Percentage with confidence indicator
- Visual meter or gauge
- Color coding: >80% = green, 60-80% = yellow, <60% = red

## Notes
- **Key Value**: Helps clinicians make informed decisions
- Shows AI can simulate "what if" questions
- Demonstrates trade-off analysis (risk vs. cost vs. time)
- Scenario 2 is optimal because it balances all factors
- Real clinical decision-making is about trade-offs
- This module reduces "analysis paralysis"
- Can mention: "Reduces decision time from 30 min to 30 seconds"
- Use real model outputs for credibility
- Consider adding confidence intervals if available
