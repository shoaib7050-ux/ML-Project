# Google Sheets Template for Demo

## How to Create Your Demo Sheet

1. Go to Google Sheets: https://sheets.google.com
2. Create a new spreadsheet
3. Name it: "Student Performance Demo Data"
4. Copy the data below into your sheet
5. Make sure the sheet is publicly accessible (Share > Anyone with link can view)
6. Copy the URL for your demo

## Required Column Headers (Row 1)

```
student_id | student_name | weekly_self_study_hours | attendance_percentage | class_participation | assignments_submitted | total_score
```

## Sample Data (Copy this into your Google Sheet)

```
S001	Alice Johnson	15	92	9	18	88
S002	Bob Smith	6	65	3	8	55
S003	Carol White	12	85	7	15	78
S004	David Brown	8	70	4	10	62
S005	Emma Davis	18	95	10	20	95
S006	Frank Miller	5	60	2	7	48
S007	Grace Lee	14	88	8	17	82
S008	Henry Wilson	7	68	4	9	58
S009	Ivy Martinez	16	90	9	19	90
S010	Jack Taylor	9	75	5	12	68
S011	Kate Anderson	11	80	6	14	72
S012	Liam Thomas	4	55	2	6	45
S013	Mia Jackson	13	86	7	16	80
S014	Noah Harris	10	78	6	13	70
S015	Olivia Clark	17	93	9	19	92
S016	Paul Lewis	6	62	3	8	52
S017	Quinn Walker	14	87	8	17	84
S018	Ryan Hall	8	72	5	11	65
S019	Sophia Allen	16	91	9	18	89
S020	Tom Young	7	66	4	9	56
```

## Expected Results

When you upload this data, you should see:

- **Total Students**: 20
- **Pass Rate**: ~40% (8 students with A or B)
- **At Risk**: ~60% (12 students with C or D)
- **Average Score**: ~68

### Grade Distribution:
- **A grades**: 4 students (Emma, Ivy, Olivia, Sophia)
- **B grades**: 4 students (Alice, Carol, Grace, Mia, Quinn)
- **C grades**: 7 students (David, Jack, Kate, Noah, Ryan, etc.)
- **D grades**: 5 students (Bob, Frank, Henry, Liam, Paul, Tom)

## Making Your Sheet Public

1. Click "Share" button (top right)
2. Click "Change to anyone with the link"
3. Set permission to "Viewer"
4. Copy the link
5. Test the link in an incognito window

## Alternative: Use CSV Upload

If Google Sheets doesn't work during demo, you can:
1. Save the data as CSV
2. Use the "Upload CSV" option in the dashboard
3. Same results, different method

## Tips for Demo

- Have the Google Sheets URL copied before demo starts
- Test the URL works before presenting
- If it fails, switch to CSV upload seamlessly
- Explain: "We support both Google Sheets and CSV uploads"

## Troubleshooting

**If import fails:**
- Check sheet is public
- Verify column names match exactly
- Ensure no empty rows
- Check data types are correct

**Column Requirements:**
- `weekly_self_study_hours`: Number (0-40)
- `attendance_percentage`: Number (0-100)
- `class_participation`: Number (0-10)
- `assignments_submitted`: Number (0-20)
- `total_score`: Number (0-100)

## Quick Test

Before demo, test your sheet:
1. Copy the URL
2. Paste in dashboard
3. Verify it loads correctly
4. Check the metrics make sense

Good luck! 📊
