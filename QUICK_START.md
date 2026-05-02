# 🚀 ClassLink Quick Start Guide

## Getting Started in 5 Minutes

### Step 1: Open the Web App
1. Open `classlink.html` in your web browser
2. You'll see the role selection page

### Step 2: Student Account

#### Sign Up as a Student
```
1. Click "Սովորող" (Student)
2. Click "Գրանցվել" (Sign Up)
3. Fill in:
   - Անուն (Name): Your full name
   - Էլ. փոստ (Email): example@student.com
   - Գաղտնաբառ (Password): Your password (min 6 chars)
   - Դասարան (Grade): Select 10, 11, or 12
   - Դասասենյակ (Classroom): e.g., 10-A, 11-B, 12-Գ
4. Click "Գրանցվել" (Sign Up)
```

#### Login as a Student
```
1. Click "Սովորող" (Student)
2. Click "Մուտք գործել" (Login)
3. Enter your email, password, and grade
4. Click "Մուտք գործել"
```

#### Mark Attendance
```
1. Allow location access when prompted
2. Check if you're within school radius
3. Click "✓ Ներկա" (Present) or "✗ Բացակա" (Absent)
4. See your attendance history in the History section
```

---

### Step 3: Teacher Account

#### Sign Up as a Teacher
```
1. Click "Ուսուցիչ" (Teacher)
2. Click "Գրանցվել" (Sign Up)
3. Fill in:
   - Անուն (Name): Your full name
   - Էլ. փոստ (Email): example@teacher.com
   - Գաղտնաբառ (Password): Your password (min 6 chars)
   - Առարկա (Subject): Mathematics, Physics, etc.
4. Click "Գրանցվել" (Sign Up)
5. Wait for admin approval
```

#### Login as a Teacher
```
1. Click "Ուսուցիչ" (Teacher)
2. Click "Մուտք գործել" (Login)
3. Enter your email and password
4. Click "Մուտք գործել"
5. (Note: You must be approved by admin first)
```

---

### Step 4: Admin Access

#### Access Admin Panel
```
1. From the home page
2. Click the 🔐 icon (top-right corner) THREE times quickly
3. Enter password: admin123
4. Click "Մուտք" (Login)
```

#### Admin Functions
```
Dashboard:
- View total students, teachers, attendance records
- See today's attendance

Students Section:
- View all registered students
- Manage student accounts

Teachers Section:
- View all teachers
- Approve pending teacher requests

Attendance Section:
- View attendance records
- Download reports

Data Management:
- Export all data to CSV
- Import/export functionality
- Backup system
```

---

## 📊 Using Python Tools

### 1. Export Data to CSV
```bash
python classlink_export.py
```
**Creates:**
- `classlink_exports/students_*.csv`
- `classlink_exports/teachers_*.csv`
- `classlink_exports/attendance_*.csv`

### 2. Analyze Data & Create Charts
```bash
python classlink_analysis.py
```
**Creates:**
- Pie chart of attendance status
- Bar chart of attendance by grade
- Bar chart of student attendance %
- CSV analysis report

### 3. Manage Database
```bash
python classlink_manager.py
```
**Interactive menu to:**
- View statistics
- Add/delete students
- Add/delete teachers
- Approve teachers
- View records
- Clear database

---

## 🎯 Common Tasks

### Add Multiple Students (Using Python)
```bash
python classlink_manager.py
Select option: 3 (Add Student)
Follow prompts...
```

### Approve a Teacher Request
```bash
python classlink_manager.py
Select option: 7 (Approve Teacher)
Enter teacher email
```

### Export All Data
```bash
Option 1 (Web): Login as admin → Data Management → Export buttons
Option 2 (Python): Run classlink_export.py
```

### View Attendance Reports
```bash
python classlink_analysis.py
```
Check the `classlink_analysis/` folder for charts and reports

### Backup Data
```bash
# Copy classlink_data.json to a safe location
cp classlink_data.json classlink_data_backup_$(date +%Y%m%d).json
```

---

## ⚠️ Important Notes

### Passwords
- Student/Teacher passwords: minimum 6 characters
- Admin password: `admin123` (can be changed in code)
- All passwords are case-sensitive

### Classroom Names
- Format suggestions: 10-A, 10-Բ, 11-Գ, 12-Դ
- Can be any text value
- Required during student registration

### Geolocation
- Browser must have permission to access location
- Student must be within 500m of school
- School location: Armavir, Armenia

### Data Storage
- Web app: Browser localStorage
- Python scripts: `classlink_data.json` file
- Can export to CSV anytime

---

## 🛠️ Troubleshooting

**Q: Can't login as student?**
- Make sure you have signed up first
- Check email and password are correct
- Select the correct grade

**Q: Can't mark attendance?**
- Allow location permission in browser
- Check if you're within school radius
- Try in a different browser

**Q: Can't export data?**
- Make sure you're logged in as admin
- Click 🔐 icon 3 times to access admin
- Default password is `admin123`

**Q: CSV files have weird characters?**
- Use the Python scripts for export
- They have proper UTF-8 encoding

**Q: Can't approve teachers?**
- Login as admin
- Go to Teachers section
- Find pending teacher and approve

---

## 📱 Classroom Information Display

### For Students
Students see their assigned classroom on:
- Dashboard header (e.g., "10-Դ դասարան (Դասասենյակ՝ 10-Դ)")
- Settings page
- Stored during registration

### For Teachers
Teachers can see:
- Their subject taught
- List of classes they teach
- Student rosters

---

## 🎓 Class Schedule

The system shows 4 class periods:
- **1st:** 08:15 - 09:00
- **2nd:** 09:05 - 09:50
- **3rd:** 09:55 - 10:40
- **4th:** 10:50 - 11:35

Current active period is highlighted in green

---

## 💾 Sample Data for Testing

To quickly test the system, you can:

**1. Add test student via web:**
```
Name: Test Student
Email: test@example.com
Password: test123
Grade: 10
Classroom: 10-Test
```

**2. Add test teacher via Python:**
```bash
python classlink_manager.py
Select: 6 (Add Teacher)
Name: Test Teacher
Email: teacher@example.com
Password: test123
Subject: Mathematics
```

**3. Approve the teacher:**
```bash
python classlink_manager.py
Select: 7 (Approve Teacher)
Email: teacher@example.com
```

---

## 🎉 You're Ready!

ClassLink is now set up and ready to use. Start with:
1. Creating student and teacher accounts
2. Having students mark attendance
3. Exporting data for analysis
4. Viewing reports and statistics

Enjoy! 📚👨‍🎓👩‍🎓
