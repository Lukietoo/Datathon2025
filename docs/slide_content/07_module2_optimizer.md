# Slide 7: Module 2 - Intervention Optimizer ⭐

## Content

### Header
🔧 **MODULE 2: INTERVENTION OPTIMIZER**
"What should we do?"
**⭐ INNOVATION: Reverse Optimization via Inverse ML**

### Input Section (Left 40%)

#### Current Patient State
**Patient P0738 - HIGH RISK (96%)**

| Vital Sign | Current Value | Status |
|------------|---------------|--------|
| Heart Rate | 151 bpm | ❌ Critical |
| O2 Saturation | 92% | ❌ Critical |
| Respiratory Rate | 28 | ❌ Elevated |
| Temperature | 38.9°C | ⚠️ High |
| Blood Pressure | 158/95 | ⚠️ High |

**Target**: Reduce to MEDIUM or LOW risk

### Output Section (Right 60%)

#### AI-Prescribed Interventions
1. **Oxygen Therapy**: Increase O2 to 4L/min via nasal cannula
2. **IV Fluids**: 500mL normal saline bolus
3. **Antipyretic**: Acetaminophen 650mg PO
4. **Monitoring**: Vital signs every 15 minutes

#### Before → After Comparison
```
BEFORE                    AFTER (Predicted)
─────────────────────────────────────────
O2 Sat:    92% ❌    →   96% ✅  (+4%)
Heart Rate: 151 ❌   →   115 ✅  (-36 bpm)
Resp Rate:  28 ❌    →   20 ✅   (-8)
Risk Level: 96% ❌   →   45% ✅  (-51%)
```

#### Impact Breakdown (Pie Chart)
- O2 Therapy: 40% of risk reduction
- IV Fluids: 30% of risk reduction
- Temperature management: 20% of risk reduction
- Combined effect: 10% of risk reduction

### Callout Box (Bottom)
💡 **AI prescribes interventions, not just predicts risk**
First platform to use inverse ML for treatment optimization

## Visual Design

### Layout
```
┌──────────────────────────────────────────────────────────┐
│  🔧 MODULE 2: INTERVENTION OPTIMIZER                     │
│  "What should we do?" | ⭐ Reverse Optimization          │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  INPUT                        OUTPUT                     │
│  ┌─────────────────┐         ┌──────────────────────┐  │
│  │ Patient P0738   │         │ AI-Prescribed:       │  │
│  │ HIGH RISK 96%   │         │ 1. O2: 4L/min       │  │
│  │                 │         │ 2. IV: 500mL        │  │
│  │ Current:        │         │ 3. Antipyretic      │  │
│  │ • HR: 151 ❌    │         │ 4. Monitor q15min   │  │
│  │ • O2: 92% ❌    │         └──────────────────────┘  │
│  │ • RR: 28 ❌     │                                   │
│  │                 │         BEFORE  →  AFTER          │
│  │ Target:         │         ─────────────────         │
│  │ MEDIUM/LOW risk │         92% ──→ 96% ✅           │
│  └─────────────────┘         151 ──→ 115 ✅           │
│                              96% ──→ 45% ✅           │
│                                                          │
│                              [Pie chart: Impact]        │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │ 💡 AI prescribes interventions, not just predicts │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### Color Scheme
- **Primary**: Orange (`#F39C12`) gradient
- **Header**: Orange gradient background
- **Before values**: Red (❌)
- **After values**: Green (✅)
- **Arrows**: Bold, large (→)
- **Impact chart**: Orange/amber tones

### Visual Elements

#### Before/After Display
- Side-by-side comparison
- Large arrows (→) showing change
- Color coding: Red → Green
- Percentage/value changes in parentheses
- Icons: ❌ for before, ✅ for after

#### Pie Chart
- Clean, modern style
- Orange color palette (varying shades)
- Labels with percentages
- Show contribution of each intervention

## Innovation Highlight

### "Reverse Optimization" Callout
- Prominent star icon (⭐)
- Brief explanation: "First platform to use inverse ML"
- Math notation (optional, small): `min f(x) s.t. g(x) ≤ target_risk`

## Notes
- **KEY DIFFERENTIATOR**: Most AI just predicts; you PRESCRIBE
- This is a major innovation - emphasize it heavily
- Before/After comparison is visually powerful
- Use real predicted values from your model
- Large arrows and color change (red→green) create impact
- Pie chart shows that interventions work synergistically
- This slide often gets the most judge questions - be ready!
