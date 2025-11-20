# User Manual
## Student Performance Predictor - User Guide

---

## 📖 Table of Contents

1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Making Predictions](#making-predictions)
4. [Using AI Assistant](#using-ai-assistant)
5. [Viewing History](#viewing-history)
6. [Troubleshooting](#troubleshooting)

---

## 🚀 Getting Started

### System Requirements

**Minimum Requirements:**
- Modern web browser (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)
- Internet connection
- Screen resolution: 1280x720 or higher

**Recommended:**
- Chrome 120+ or Firefox 120+
- 1920x1080 resolution
- Stable internet connection (5 Mbps+)

### Accessing the Application

1. Open your web browser
2. Navigate to: `http://localhost:8080`
3. The home page will load automatically

**First Time Setup:**
- No registration required (for now)
- All features are immediately accessible
- Data is stored locally in your browser

---

## 📊 Dashboard Overview

### Home Page

The home page provides an overview of the application:

**Features:**
- Welcome message
- Quick start guide
- Feature highlights
- Navigation to main sections

**Navigation Menu:**
- **Home**: Overview and introduction
- **Dashboard**: Analytics and visualizations
- **Predictor**: Make predictions
- **AI Assistant**: Chat with AI
- **History**: View past predictions

---

## 🎯 Making Predictions

### Method 1: Single Student Prediction

**Step 1: Navigate to Predictor**
- Click "Predictor" in the navigation menu

**Step 2: Enter Student Data**
Fill in the following fields:
- **Weekly Study Hours** (0-40): Hours spent studying per week
- **Attendance %** (0-100): Percentage of classes attended
- **Assignments Submitted** (0-20): Number of assignments completed
- **Class Participation** (0-10): Participation score
- **Total Score** (0-100): Current academic score

**Step 3: Get Prediction**
- Click "Predict Grade" button
- Results appear instantly

**Understanding Results:**
- **Predicted Grade**: A, B, C, D, or F
- **Probability**: Confidence in prediction (0-100%)
- **Confidence Score**: Model certainty
- **Explanation**: Key factors affecting the grade
- **Feature Importance**: Which factors matter most

**Example:**
```
Input:
- Study Hours: 15
- Attendance: 85%
- Assignments: 18/20
- Participation: 8/10
- Total Score: 78

Output:
- Grade: B
- Probability: 92%
- Confidence: 85%
- Key Factor: Total Score (78) - Positive impact
```

---

### Method 2: CSV File Upload

**Step 1: Prepare CSV File**

Create a CSV file with these columns:
```csv
student_id,weekly_self_study_hours,attendance_percentage,assignments_submitted,class_participation,total_score
S001,15.5,85.0,18,8.5,78.0
S002,12.0,75.0,15,7.0,70.0
S003,20.0,95.0,20,9.5,92.0
```

**Required Columns:**
- `student_id`: Unique identifier
- `weekly_self_study_hours`: 0-40
- `attendance_percentage`: 0-100
- `assignments_submitted`: 0-20
- `class_participation`: 0-10
- `total_score`: 0-100

**Step 2: Upload File**
1. Click "Upload CSV" button
2. Select your CSV file
3. Click "Open"
4. Wait for processing (may take a few seconds for large files)

**Step 3: View Results**
- **Summary Statistics**: Total students, grade distribution
- **At-Risk Students**: Students predicted to fail or struggle
- **Detailed Table**: Individual predictions for each student
- **Charts**: Visual representation of results

**Batch Processing Features:**
- Process up to 10,000 students at once
- Automatic validation of data
- Error reporting for invalid rows
- Export results as CSV

---

### Method 3: Google Sheets Import

**Step 1: Prepare Google Sheet**
1. Create a Google Sheet with the same columns as CSV
2. Click "Share" in Google Sheets
3. Change to "Anyone with the link can view"
4. Copy the full URL

**Step 2: Import Data**
1. Click "Google Sheets" tab
2. Paste the Google Sheets URL
3. Click "Import from Google Sheets"
4. Wait for processing

**Step 3: View Results**
Same as CSV upload method

**Troubleshooting Google Sheets:**
- Ensure sheet is publicly accessible
- Check that column names match exactly
- Verify data types are correct
- Remove any empty rows

---

## 🤖 Using AI Assistant

### Starting a Conversation

**Step 1: Navigate to AI Assistant**
- Click "AI Assistant" in the menu

**Step 2: Ask Questions**
Type your question in the chat box and press Enter or click Send.

**Example Questions:**
- "How can I improve my grade?"
- "What factors affect my performance?"
- "What if I increase my attendance to 90%?"
- "Why did I get a C grade?"
- "What should at-risk students do?"

**Step 3: Review Suggestions**
The AI will provide:
- Personalized recommendations
- Specific action items
- Explanation of factors
- Improvement strategies

---

### Quick Questions

Click on pre-defined questions for instant answers:
- **How can I improve my grade?** - Get improvement tips
- **What factors affect predictions?** - Understand the model
- **What should at-risk students do?** - Intervention strategies
- **Explain prediction confidence scores** - Technical details
- **How much should I study per week?** - Study recommendations

---

### Context-Aware Chat

The AI assistant understands context from:
- Your recent predictions
- Current student data
- Previous conversation
- Risk levels

**Example Conversation:**
```
You: I got a C grade. How can I improve?

AI: Based on your prediction, here are specific recommendations:
1. Increase attendance from 75% to 85% (+10%)
2. Complete 3 more assignments (currently 15/20)
3. Participate more in class (aim for 8/10)
4. Add 3 hours of study time per week

These changes could improve your grade to B.

You: What if I only improve attendance?

AI: Improving attendance alone to 85% would increase your 
probability of getting a B from 45% to 62%. However, 
combining it with more study hours would be more effective.
```

---

## 📈 Dashboard Analytics

### Overview Cards

**Total Students**: Number of students analyzed  
**Average Grade**: Mean predicted grade  
**At-Risk Count**: Students needing intervention  
**Success Rate**: Percentage predicted to pass

### Grade Distribution Chart

**Bar Chart** showing:
- Number of students per grade (A, B, C, D, F)
- Percentage distribution
- Color-coded by performance level

**Interpretation:**
- Green (A, B): Excellent/Good performance
- Yellow (C): Average performance
- Red (D, F): Below average/At-risk

### Risk Level Analysis

**Pie Chart** showing:
- High Risk: Immediate intervention needed
- Medium Risk: Monitor closely
- Low Risk: On track

**Risk Criteria:**
- High: Predicted D or F with >70% probability
- Medium: Predicted C or D with 50-70% probability
- Low: Predicted A or B

### Performance Trends

**Line Chart** showing:
- Historical prediction trends
- Grade improvements over time
- Intervention effectiveness

---

## 📜 Viewing History

### Prediction History

**Access:** Click "History" in navigation menu

**Features:**
- View all past predictions
- Filter by date, grade, or student
- Export history as CSV
- Delete individual records

**Information Displayed:**
- Student ID
- Prediction date and time
- Input features
- Predicted grade
- Confidence score

**Actions:**
- **View Details**: See full prediction breakdown
- **Re-predict**: Use same data for new prediction
- **Export**: Download as CSV
- **Delete**: Remove from history

---

## 🔧 Troubleshooting

### Common Issues

**Issue 1: "Failed to load resource: 500 Internal Server Error"**

**Solution:**
1. Check if backend server is running
2. Verify model file exists in `2-backend/models/`
3. Restart backend server: `.\start-backend.bat`
4. Check console for detailed error messages

---

**Issue 2: "No students were successfully processed"**

**Solution:**
1. Verify CSV column names match exactly
2. Check data types (numbers should be numeric)
3. Remove empty rows
4. Ensure values are within valid ranges
5. Check for special characters in data

---

**Issue 3: "Failed to get AI response"**

**Solution:**
1. Check Gemini API key in `2-backend/.env`
2. Verify internet connection
3. Check API quota limits
4. Restart backend server

---

**Issue 4: Google Sheets import not working**

**Solution:**
1. Make sheet publicly accessible
2. Use full URL (not shortened link)
3. Check column names match exactly
4. Verify sheet has data
5. Remove any protected ranges

---

**Issue 5: Slow performance with large files**

**Solution:**
1. Limit CSV to 5,000 rows at a time
2. Close other browser tabs
3. Use Chrome or Firefox (better performance)
4. Wait for processing to complete
5. Consider batch processing in smaller chunks

---

### Getting Help

**Error Messages:**
- Read error messages carefully
- Check browser console (F12)
- Review backend logs

**Support Resources:**
- Documentation: `/5-docs/`
- API Reference: `/5-docs/3-API-DOCUMENTATION.md`
- GitHub Issues: [Repository Link]

**Contact Team:**
- Email: team@studentpredictor.com
- GitHub: [Repository Link]

---

## 💡 Tips & Best Practices

### For Teachers

1. **Regular Monitoring**: Check predictions weekly
2. **Early Intervention**: Act on at-risk alerts immediately
3. **Data Quality**: Ensure accurate input data
4. **Batch Processing**: Use CSV for entire classes
5. **AI Insights**: Consult AI assistant for strategies

### For Students

1. **Self-Assessment**: Use predictor to track progress
2. **Goal Setting**: Aim for specific improvements
3. **AI Guidance**: Ask AI for personalized tips
4. **Regular Updates**: Re-predict after improvements
5. **Focus Areas**: Prioritize high-impact factors

### Data Entry Tips

1. **Accuracy**: Double-check all numbers
2. **Consistency**: Use same scale for all students
3. **Completeness**: Fill all required fields
4. **Validation**: Review data before upload
5. **Backup**: Keep original data files

---

## 📱 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + /` | Focus search |
| `Ctrl + P` | Go to Predictor |
| `Ctrl + D` | Go to Dashboard |
| `Ctrl + H` | Go to History |
| `Esc` | Close modal |

---

## 🎓 Glossary

**Confidence Score**: Model's certainty in prediction (0-1)  
**Feature Importance**: Impact of each factor on prediction  
**Probability**: Likelihood of predicted grade (0-100%)  
**At-Risk**: Students predicted to fail or struggle  
**SHAP Values**: Explanation of feature contributions  
**Batch Processing**: Analyzing multiple students at once

---

**Document Version**: 1.0  
**Last Updated**: November 20, 2025  
**Author**: Anjum  
**For**: End Users (Teachers, Administrators)
