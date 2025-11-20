# Sprint Backlog

## Current Sprint: Sprint 1
**Start Date:** November 14, 2025  
**End Date:** November 20, 2025  
**Duration:** 1 week  
**Sprint Goal:** Build core prediction functionality and basic UI

**Team Members:**
- **Shreya** - Backend Developer
- **Faizan** - Backend Developer  
- **Iqra** - Frontend Developer
- **Anjum** - Documentation Lead

---

## Sprint Items

### 🔴 High Priority

#### 1. ML Model Development
- [x] Data collection and preprocessing
- [x] Train Random Forest model
- [x] Train Gradient Boosting model
- [x] Train XGBoost model
- [x] Model evaluation and selection
- [x] Save best model (99.6% accuracy achieved)

**Story Points:** 13  
**Assigned to:** Shreya & Faizan  
**Status:** ✅ Completed

---

#### 2. Backend API Development
- [x] Setup FastAPI project structure
- [x] Create prediction endpoint (`/predict`)
- [x] Implement model loading
- [x] Add CORS middleware
- [x] Create batch prediction endpoint
- [x] Integrate Google Gemini AI chatbot
- [ ] Add authentication/authorization
- [ ] Implement rate limiting

**Story Points:** 21  
**Assigned to:** Shreya & Faizan  
**Status:** 🟡 In Progress (80% complete)

---

#### 3. Frontend Dashboard
- [x] Setup React + TypeScript + Vite
- [x] Create routing structure
- [x] Build Home page
- [x] Build Dashboard page with analytics
- [x] Build Predictor page
- [x] Build AI Assistant page
- [x] Implement CSV upload
- [x] Implement Google Sheets import
- [x] Add data visualization (Recharts)
- [ ] Add user authentication UI
- [ ] Implement error boundaries

**Story Points:** 21  
**Assigned to:** Iqra  
**Status:** 🟡 In Progress (85% complete)

---

### 🟡 Medium Priority

#### 4. AI Chatbot Integration
- [x] Setup Google Gemini API
- [x] Create chat endpoint
- [x] Implement conversation history
- [x] Add context-aware responses
- [ ] Add chat history persistence
- [ ] Implement suggested questions

**Story Points:** 8  
**Assigned to:** Faizan  
**Status:** 🟡 In Progress (70% complete)

---

#### 5. Data Visualization
- [x] Grade distribution chart
- [x] Risk level pie chart
- [x] Performance trends
- [x] Feature importance display
- [ ] Interactive filters
- [ ] Export charts as images

**Story Points:** 8  
**Assigned to:** Iqra  
**Status:** 🟡 In Progress (75% complete)

---

### 🟢 Low Priority

#### 6. Documentation
- [x] README.md
- [x] Setup guide
- [x] Project structure documentation
- [ ] API documentation (Swagger)
- [ ] User manual
- [ ] Deployment guide

**Story Points:** 5  
**Assigned to:** Anjum (with team support)  
**Status:** 🟡 In Progress (60% complete)

---

#### 7. Testing
- [ ] Unit tests for backend
- [ ] Integration tests
- [ ] Frontend component tests
- [ ] E2E tests
- [ ] Performance testing

**Story Points:** 13  
**Assigned to:** All Team Members  
**Status:** 🔴 Not Started (Sprint 2)

---

## Backlog Items (Future Sprints)

### Sprint 2 Candidates
- User authentication and authorization
- Database integration (PostgreSQL)
- Advanced analytics dashboard
- Email notifications for at-risk students
- Bulk student management
- Export reports (PDF/Excel)

### Sprint 3 Candidates
- Mobile responsive design improvements
- Dark mode
- Multi-language support
- Advanced AI features
- Integration with LMS systems
- Real-time collaboration features

---

## Sprint Metrics

**Total Story Points:** 89  
**Completed:** 67  
**In Progress:** 22  
**Not Started:** 0  

**Velocity:** ~35 points per week  
**Burn Rate:** On track  

---

## Blockers & Risks

### Current Blockers
1. ~~Gemini API quota exceeded~~ ✅ Resolved (new API key)
2. ~~Model version mismatch~~ ✅ Resolved (retrained with sklearn 1.7.2)
3. ~~Pickle serialization issues~~ ✅ Resolved (using protocol 4)

### Risks
1. **Medium Risk:** Authentication implementation may take longer than estimated
2. **Low Risk:** Performance issues with large CSV files (>10k rows)
3. **Low Risk:** Browser compatibility issues with older browsers

---

## Definition of Done

- [ ] Code reviewed and approved
- [ ] Unit tests written and passing
- [ ] Integration tests passing
- [ ] Documentation updated
- [ ] Deployed to staging environment
- [ ] Product owner approval
- [ ] No critical bugs

---

**Last Updated:** November 20, 2025  
**Sprint Review:** Today at 2:00 PM  
**Sprint Retrospective:** Today at 3:30 PM  
**Sprint 2 Planning:** Tomorrow (November 21) at 10:00 AM  

---

## 👥 Team Capacity

**Total Team Members:** 4  
**Sprint Capacity:** 89 story points  
**Average Velocity:** ~45 points per week  

### Individual Capacity
- **Shreya (Backend):** ~25 points
- **Faizan (Backend):** ~25 points  
- **Iqra (Frontend):** ~30 points
- **Anjum (Documentation):** ~9 points
