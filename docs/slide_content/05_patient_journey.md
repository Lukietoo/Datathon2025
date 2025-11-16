# Slide 5: The Workflow - Patient Journey

## Content

### Header
**Patient Journey Through the Platform**
Example: Patient P0738

### Patient Profile (Left side box)
**Patient P0738**
- Age: 67
- Diagnosis: Pneumonia
- Admission: 2 days ago
- Current Status: Monitoring required

### Workflow (Left to Right)

#### Step 1: Risk Assessment 🎯
- **Input**: Current vitals
- **Output**: HIGH RISK (96%)
- **Color**: Red badge

#### Step 2: Intervention Optimizer 🔧
- **Input**: HIGH risk + vitals
- **Output**: Prescribed interventions (O2, IV fluids)
- **Color**: Orange badge

#### Step 3: Digital Twins 👥
- **Input**: Patient profile
- **Output**: 5 similar cases found
- **Color**: Purple badge

#### Step 4: Ward Triage 📋
- **Input**: HIGH risk patient
- **Output**: Assigned to Nurse 1, Room 204
- **Color**: Blue badge

#### Step 5: What-If Scenarios 🎮
- **Input**: Proposed interventions
- **Output**: Risk reduction: 96% → 45%
- **Color**: Green badge

#### Step 6: Clinical Reports 📄
- **Input**: All above data
- **Output**: Family report + Clinical note
- **Color**: Teal badge

## Visual Design

### Layout: Horizontal Flow
```
┌────────────────────────────────────────────────────────────┐
│  PATIENT JOURNEY THROUGH THE PLATFORM                      │
│  Patient P0738: 67yo, Pneumonia, Day 2                     │
│                                                            │
│  [P0738] ──→ [🎯 Risk] ──→ [🔧 Interv.] ──→ [👥 Twins]   │
│   Card         96%          O2+IV           5 similar      │
│                HIGH                         cases          │
│                                                            │
│           ──→ [📋 Triage] ──→ [🎮 What-If] ──→ [📄 Rep]  │
│                Nurse 1        96%→45%        Generated     │
│                Room 204       reduction                    │
│                                                            │
│  ────────────────────────────────────────────────────────→ │
│         Data flows seamlessly through all 6 modules        │
└────────────────────────────────────────────────────────────┘
```

### Alternative Layout: Winding Path
```
┌────────────────────────────────────────────────────────────┐
│  PATIENT JOURNEY                                           │
│                                                            │
│  [P0738] ──→ [1:Risk] ──→ [2:Optimizer] ──→ [3:Twins]    │
│              96% HIGH     O2+IV           5 cases         │
│                │                            │             │
│                └──→ [4:Triage] ←───────────┘             │
│                     Nurse 1                               │
│                        │                                   │
│                        └──→ [5:What-If] ──→ [6:Reports]  │
│                             45% predicted   Family+Clin    │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

## Design Elements

### Module Boxes
- Small rectangular cards
- Module color as border/accent
- Icon + key output
- Arrow connectors between modules

### Patient Card
- Photo placeholder or avatar
- Key demographics
- Current status indicator

### Data Flow
- Arrows showing direction
- Subtle animation (fade in boxes sequentially)
- Color-coded to match module colors

## Notes
- **Purpose**: Prove cohesion across all 6 modules
- Shows that modules work together, not in isolation
- Use real example patient ID for authenticity
- Keep individual module outputs concise (just the headline)
- This slide demonstrates end-to-end workflow
- Consider animation: reveal modules one by one during presentation
