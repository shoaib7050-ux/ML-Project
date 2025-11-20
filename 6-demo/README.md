# Demo Resources

This folder contains resources for demonstrating the Student Performance Predictor.

## Contents

1. **demo-script.md** - Complete presentation script (2-3 minutes)
2. **sample-data.csv** - Sample student data for testing
3. **google-sheets-template.md** - Template for Google Sheets import
4. **tech-stack.md** - Complete technology stack documentation
5. **demo-checklist.md** - Pre-demo checklist

## Quick Start

1. Start both servers:
   ```bash
   # Terminal 1 - Backend
   .\start-backend.bat
   
   # Terminal 2 - Frontend
   .\start-frontend.bat
   ```

2. Open browser: http://localhost:8080

3. Follow the demo script in `demo-script.md`

## Demo URLs

- **Frontend**: http://localhost:8080
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## Sample Predictions

### At-Risk Student
- Study Hours: 6
- Attendance: 65%
- Assignments: 8/20
- Participation: 3/10
- Score: 55
→ **Predicts: D grade**

### Good Student
- Study Hours: 15
- Attendance: 92%
- Assignments: 18/20
- Participation: 9/10
- Score: 88
→ **Predicts: A grade**

## Troubleshooting

- If backend fails: Check if port 8000 is free
- If frontend fails: Check if port 8080 is free
- If chatbot fails: Verify GEMINI_API_KEY in 2-backend/.env
- If predictions fail: Ensure model file exists in 2-backend/models/

## Contact

For questions during demo, refer to the documentation in `5-docs/` folder.
