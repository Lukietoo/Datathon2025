# Quick Start Guide - Creating Your Presentation

This guide will help you quickly create your Clinical Command Center presentation using the templates provided.

---

## Step 1: Review the Documentation

### Essential Reading (15 minutes)
1. **Read** `PRESENTATION_GUIDE.md` - Comprehensive design specifications
2. **Scan** `SLIDE_INDEX.md` - Quick overview of all 18 slides
3. **Review** `README.md` - Project overview and structure

---

## Step 2: Set Up Figma

### Create Your Figma File
1. **Create a new Figma file** named "Clinical Command Center Presentation"
2. **Set frame size** to 1920x1080px (16:9 aspect ratio)
3. **Create pages** matching the structure in `PRESENTATION_GUIDE.md`:
   ```
   - Slide Master (components)
   - Design System (colors, typography)
   - Section 1: Problem & Vision
   - Section 2: Platform Overview
   - Section 3: Live Demo
   - Section 4: Technical Depth
   - Section 5: Impact & Validation
   - Section 6: Closing
   ```

### Set Up Design System (30 minutes)

#### 1. Create Color Palette
Add these color styles in Figma:

**Module Colors**:
- Risk Assessment Red: `#E74C3C`
- Optimizer Orange: `#F39C12`
- Digital Twins Purple: `#9B59B6`
- Ward Triage Blue: `#3498DB`
- What-If Green: `#2ECC71`
- Reports Teal: `#1ABC9C`

**Risk Level Colors**:
- Normal: `#2ECC71`
- Low: `#3498DB`
- Medium: `#F39C12`
- High: `#E74C3C`

**Neutral Colors**:
- Background: `#FFFFFF` or `#F8F9FA`
- Text: `#2C3E50`
- Accent: `#34495E`

#### 2. Set Up Typography
Add these text styles:

- **Slide Title**: 42pt, Bold, Montserrat/Inter
- **Section Header**: 28pt, Bold, Montserrat/Inter
- **Body Text**: 18pt, Regular, Roboto/Open Sans
- **Caption**: 14pt, Regular, Roboto/Open Sans
- **Number/Data**: 24pt, Bold, Monospace

#### 3. Create Master Components
Build these reusable components:

- **Module Card**: Standardized box with icon + title + description
- **Metric Card**: Large number with label
- **Patient Card**: Vitals table template
- **Before/After Split**: Comparison layout
- **Callout Box**: Highlight/insight container

---

## Step 3: Build Slides Sequentially

### Priority Order (Most Important First)

#### High Priority (Must Have)
1. **Slide 1**: Title Slide
2. **Slide 4**: Platform - 6 Modules
3. **Slide 9**: Ward Triage (3D visualization - your WOW slide)
4. **Slide 14**: Results & Validation
5. **Slide 18**: Thank You

#### Medium Priority (Should Have)
6. **Slide 2**: The Problem
7. **Slide 3**: Our Vision
8. **Slide 6**: Risk Assessment
9. **Slide 7**: Intervention Optimizer
10. **Slide 8**: Digital Twins

#### Lower Priority (Nice to Have)
11. **Slide 5**: Patient Journey
12. **Slide 10**: What-If Scenarios
13. **Slide 11**: Clinical Reports
14. **Slide 12**: Architecture
15. **Slide 13**: Key Innovations
16. **Slide 15**: Real-World Impact
17. **Slide 16**: Deployment Readiness
18. **Slide 17**: Demo Highlight Reel

### For Each Slide:
1. Open the corresponding `.md` file in `docs/slide_content/`
2. Read the **Content** section (what to include)
3. Review the **Layout** ASCII diagram
4. Follow the **Visual Design** specifications
5. Apply the **Color Scheme**
6. Add **Design Elements** as specified

---

## Step 4: Gather Assets

### Screenshots You'll Need
Create these from your actual platform:

1. **Risk Assessment Dashboard** (Slide 6)
   - Patient vitals table
   - Risk badge showing HIGH/MEDIUM/LOW
   - SHAP explanation chart

2. **Intervention Optimizer** (Slide 7)
   - Before/After vital signs comparison
   - Intervention recommendations
   - Impact visualization

3. **Digital Twins** (Slide 8)
   - 5 similar patient cards
   - Similarity scores

4. **3D Ward Visualization** (Slide 9) ⭐ CRITICAL
   - Three.js 3D hospital layout
   - Color-coded rooms
   - Nurse assignments
   - **Take multiple angles for best view**

5. **What-If Scenarios** (Slide 10)
   - Scenario comparison bar chart

6. **Clinical Reports** (Slide 11)
   - Side-by-side family vs clinical reports

7. **Confusion Matrix** (Slide 14)
   - Heatmap from your model evaluation

8. **ROC Curve** (Slide 14)
   - Curve showing AUC = 0.94

### Other Visual Assets
- Team photos (professional, if available)
- Hospital/medical background images (unsplash.com, pexels.com)
- Icons for each module (noun project, flaticon)
- Tech stack logos (official websites)

---

## Step 5: Customize Content

### Update Placeholders
Use find/replace in the `.md` files to update:

- `[Team Member Name]` → Your actual names
- `[Hackathon Name]` → Actual event name
- `[Date]` → Event date
- `[github.com/...]` → Your repo URL
- `[email]` → Your contact email
- `P0738` → Actual patient ID from your data (if different)

### Insert Real Data
Replace example metrics with your actual results:

- Model accuracy percentages
- Risk predictions
- Performance metrics
- Similarity scores
- Optimization results

---

## Step 6: Quality Check

### Design Checklist
- [ ] All slides use consistent color palette
- [ ] Typography hierarchy is clear
- [ ] Module colors are used consistently
- [ ] Whitespace is balanced (not too crowded)
- [ ] All text is readable (sufficient contrast)
- [ ] Alignment is consistent (use grids)
- [ ] Screenshots are high quality (min 1920px wide)
- [ ] No placeholder text remains
- [ ] Visual flow is smooth (slides connect logically)

### Content Checklist
- [ ] No typos or grammatical errors
- [ ] All numbers are accurate (from your results)
- [ ] Technical details are correct
- [ ] Team information is complete
- [ ] Contact information is accurate
- [ ] Key messages are clear and compelling

### Technical Checklist
- [ ] All screenshots work without live demo
- [ ] PDF export looks good (test it!)
- [ ] File size is reasonable (<50MB)
- [ ] Fonts are embedded or converted to outlines
- [ ] All links work (if interactive PDF)

---

## Step 7: Practice & Refine

### Rehearsal (Do this 3-5 times)
1. **Present to yourself** (record video if possible)
2. **Present to team members** (get feedback)
3. **Present to someone unfamiliar** (test clarity)
4. **Time yourself** (stay within limits)
5. **Anticipate questions** (prepare answers)

### Timing Guide
- Aim for **12-15 minutes** (if 20-minute slot)
- Leave **5-8 minutes** for Q&A
- **1 minute per slide** average
- Spend **2-3 minutes** on star slides (3D viz, optimizer)

### Common Adjustments
- **Too long?** Remove slides 17 (highlight reel) or 16 (deployment)
- **Too short?** Add more detail to module slides
- **Too technical?** Simplify slide 12 (architecture)
- **Not technical enough?** Add code snippets to slide 13

---

## Step 8: Export & Backup

### Export Formats
1. **PDF** (primary format)
   - Figma → File → Export → PDF
   - Settings: Best quality, include all pages
   - Test: Open PDF and check all slides render correctly

2. **PNG** (backup/social media)
   - Export key slides individually
   - Resolution: 2x (3840x2160px)
   - Use for: Social media, handouts, website

3. **Figma Link** (for easy sharing)
   - Share with "view only" access
   - Useful for team review

### Backup Strategy
- Save PDF to cloud (Google Drive, Dropbox)
- Email PDF to yourself
- Save on USB drive (if presenting in person)
- Keep Figma file accessible (for last-minute edits)

---

## Pro Tips

### Design Tips
1. **Use grids** - Figma's layout grids keep things aligned
2. **Master components** - Build once, reuse everywhere
3. **Auto-layout** - Makes adjustments easier
4. **Plugins** - Use Unsplash for images, Iconify for icons
5. **Prototype mode** - Test slide flow before presenting

### Presentation Tips
1. **Start strong** - Slide 2 (problem) should hook judges
2. **WOW moment** - Slide 9 (3D viz) should get reactions
3. **Data credibility** - Use real numbers, not rounded
4. **Storytelling** - Connect slides with narrative flow
5. **Confidence** - Practice eliminates nervousness

### Last-Minute Tips
1. **Backup laptop** - Have a backup device
2. **Offline mode** - PDF works without internet
3. **Presenter notes** - Add notes in Figma (won't show in PDF)
4. **Water bottle** - Stay hydrated during presentation
5. **Arrive early** - Test AV setup before presenting

---

## Troubleshooting

### "I don't have real screenshots yet"
- Use wireframes or mockups
- Clearly label as "Mockup" or "Concept"
- Focus on the idea, not polish
- Judges understand it's a hackathon

### "I'm not a designer"
- Stick to the templates exactly
- Use simple, clean layouts
- Prioritize clarity over creativity
- Less is more - avoid clutter

### "I'm running out of time"
- Focus on high-priority slides (see Step 3)
- Use bullet points instead of fancy graphics
- Simplify complex slides
- Better to have 10 great slides than 18 mediocre ones

### "The 3D visualization isn't ready"
- Use a diagram/mockup instead
- Explain the concept verbally
- Show it as a "future feature"
- Judges care more about the idea than implementation

---

## Resources

### Free Design Assets
- **Icons**: Noun Project, Flaticon, Feather Icons
- **Images**: Unsplash, Pexels (search "hospital", "medical")
- **Illustrations**: unDraw, Humaaans
- **Fonts**: Google Fonts (Montserrat, Inter, Roboto)

### Figma Plugins (Helpful)
- **Unsplash** - Free stock photos
- **Iconify** - Free icons
- **Remove BG** - Remove image backgrounds
- **Charts** - Generate charts quickly
- **Content Reel** - Fill with dummy data

### Inspiration
- Look at past hackathon winners
- Review medical AI publications
- Check Dribbble/Behance for healthcare designs
- Study TED talk slides for clean layouts

---

## Final Checklist

Before you present:

- [ ] All placeholders updated with real information
- [ ] Spelling and grammar checked
- [ ] PDF exported and tested
- [ ] Backup copy saved in cloud
- [ ] Presentation rehearsed at least 3 times
- [ ] Timing fits within allotted slot
- [ ] Q&A answers prepared
- [ ] Team members know their speaking parts
- [ ] Contact information is correct on final slide
- [ ] Laptop fully charged (or power adapter ready)

---

**You're ready to present! Good luck! 🚀**

Remember: The judges want you to succeed. Be confident, be clear, and show your passion for solving this problem.
