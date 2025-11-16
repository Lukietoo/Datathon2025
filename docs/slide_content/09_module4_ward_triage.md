# Slide 9: Module 4 - Ward Triage System ⭐

## Content

### Header
📋 **MODULE 4: WARD TRIAGE SYSTEM**
"Who should handle this?"
**⭐ INNOVATION: 3D Hospital Visualization**

### Input Section (Left 40%)

#### Ward Overview - Current State

**Total Patients**: 40

**Risk Distribution**:
- 🔴 HIGH: 12 patients (30%)
- 🟠 MEDIUM: 15 patients (37.5%)
- 🔵 LOW: 10 patients (25%)
- 🟢 NORMAL: 3 patients (7.5%)

**Available Resources**:
- 👩‍⚕️ Nurses: 5 on duty
- 🛏️ ICU Beds: 2 available
- 📍 Monitored Rooms: 8 available

**Challenge**: Optimize nurse assignments and resource allocation

### Output Section (Right 60%)

#### 3D Hospital Layout Visualization
**[THIS IS THE WOW MOMENT]**

Screenshot/mockup showing:
- **3D ward layout** with rooms rendered in three.js
- **Color-coded rooms** by patient risk level:
  - Red rooms: HIGH risk patients
  - Orange rooms: MEDIUM risk
  - Blue rooms: LOW risk
  - Green rooms: NORMAL
- **Nurse avatars** positioned at assigned zones
- **Connecting lines** showing nurse-patient assignments
- **Monitoring schedule** overlay

#### Optimal Assignments

**Nurse 1** (Senior):
- 4 HIGH risk patients (Rooms: 201, 204, 207, 210)
- Estimated workload: 95%
- Monitoring frequency: Every 15 min

**Nurse 2** (Senior):
- 3 HIGH risk + 2 MEDIUM (Rooms: 202, 205, 211, 213, 216)
- Estimated workload: 92%
- Monitoring frequency: Every 20 min

**Nurse 3** (Mid-level):
- 5 HIGH risk (Rooms: 203, 206, 208, 209, 212)
- Estimated workload: 98%
- Monitoring frequency: Every 15 min

**Nurse 4** (Mid-level):
- 8 MEDIUM risk patients
- Estimated workload: 85%
- Monitoring frequency: Every 30 min

**Nurse 5** (Junior):
- 10 LOW + 3 NORMAL risk patients
- Estimated workload: 75%
- Monitoring frequency: Every 60 min

#### Optimization Metrics
- ✅ Workload Balance: 92% average (85-98% range)
- ✅ Response Time: < 2 min for HIGH risk
- ✅ Coverage: 100% patient monitoring
- ✅ Skill Match: Senior nurses → HIGH risk patients

### Callout Box (Bottom)
💡 **Optimal resource allocation with 90%+ accuracy**
3D visualization enables instant situational awareness for charge nurses

## Visual Design

### Layout
```
┌──────────────────────────────────────────────────────────┐
│  📋 MODULE 4: WARD TRIAGE SYSTEM                         │
│  "Who should handle this?" | ⭐ 3D Visualization         │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  INPUT                        OUTPUT                     │
│  ┌─────────────────┐         ┌──────────────────────┐  │
│  │ Ward Overview   │         │                      │  │
│  │                 │         │  3D HOSPITAL LAYOUT  │  │
│  │ 40 Patients:    │         │                      │  │
│  │ • 🔴 12 HIGH    │         │  [Screenshot of 3D   │  │
│  │ • 🟠 15 MEDIUM  │         │   ward visualization │  │
│  │ • 🔵 10 LOW     │         │   showing:           │  │
│  │ • 🟢 3 NORMAL   │         │   - Color-coded      │  │
│  │                 │         │     rooms            │  │
│  │ 5 Nurses        │         │   - Nurse positions  │  │
│  │                 │         │   - Assignment lines]│  │
│  │ Need: Optimal   │         │                      │  │
│  │ allocation      │         └──────────────────────┘  │
│  └─────────────────┘                                   │
│                              ASSIGNMENTS:              │
│                              👩‍⚕️ Nurse 1: 4 HIGH (95%)│
│                              👩‍⚕️ Nurse 2: 3H+2M (92%) │
│                              👨‍⚕️ Nurse 3: 5 HIGH (98%)│
│                              👨‍⚕️ Nurse 4: 8 MED (85%) │
│                              👩‍⚕️ Nurse 5: 13 L+N (75%)│
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │ 💡 90%+ optimization accuracy with balanced load  │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### Color Scheme
- **Primary**: Blue (`#3498DB`) gradient
- **Header**: Blue gradient background
- **Risk levels**: Standard color coding (Red/Orange/Blue/Green)
- **3D visualization**: Realistic hospital colors with risk overlays
- **Workload bars**: Gradient from green (light) to red (heavy)

### 3D Visualization Details

#### Elements to Show
1. **Floor plan**: Hospital ward layout (bird's eye view)
2. **Rooms**: Individual patient rooms as 3D boxes/cubes
3. **Color coding**: Room colors based on patient risk
4. **Nurse icons**: 3D avatars or markers at nurse stations
5. **Connection lines**: Dotted lines from nurses to assigned rooms
6. **Labels**: Room numbers, patient risk scores
7. **Interactive elements** (if demo): Hover for patient details

#### Rendering
- Use Three.js screenshot from actual implementation
- OR create high-fidelity mockup in Figma using 3D plugins
- OR use isometric illustration showing room layout
- Ensure it looks futuristic but professional

### Assignment Cards

#### Nurse Card Template
```
┌──────────────────────────┐
│ 👩‍⚕️ Nurse 1 (Senior)     │
│ ─────────────────────    │
│ Patients: 4 HIGH         │
│ Rooms: 201,204,207,210   │
│ Workload: ████████░ 95%  │
│ Frequency: q15min        │
└──────────────────────────┘
```

## Design Elements

### Workload Visualization
- Horizontal bars showing 0-100%
- Color gradient: Green (low) → Yellow (optimal) → Red (high)
- Target range: 80-95% (sweet spot)

### Optimization Badges
- ✅ icons for achieved metrics
- Large checkmarks for key successes
- Metric cards with numbers

## Notes
- **WOW FACTOR**: 3D visualization is your differentiator
- This slide should get audible reactions ("Whoa!")
- If you can demo this live with rotation/interaction, even better
- Shows complexity of optimization problem
- Demonstrates actionable output (not just predictions)
- Charge nurses/nurse managers will immediately see value
- Consider adding: "Reduces nurse burnout by X%"
- Screenshot should be high quality, well-lit, professional
- Alternative: Video/GIF of rotating 3D model (if Figma supports)
