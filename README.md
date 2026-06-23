# 🎓 AI Career Guidance System

A full-stack web application that recommends career paths based on student skills, interests, and CGPA.

---

## 🛠️ Tech Stack

| Layer      | Technology                     |
|------------|-------------------------------|
| Backend    | Python 3.11+ · Flask           |
| Database   | SQLite (no installation needed)|
| Frontend   | HTML5 · Bootstrap 5 · CSS3     |
| AI Engine  | Rule-based scoring (recommendation.py) |

---

## 📁 Project Structure

```
AI_Career_Guidance_System/
│
├── app.py               ← Flask backend (routes, auth, DB)
├── recommendation.py    ← AI recommendation engine
├── requirements.txt     ← Python dependencies
│
├── templates/
│   ├── base.html        ← Base layout (navbar, footer)
│   ├── index.html       ← Home / landing page
│   ├── register.html    ← Student registration
│   ├── login.html       ← Login page
│   ├── assessment.html  ← Skills & interests form
│   ├── result.html      ← Top 3 career results
│   └── history.html     ← Past assessments
│
└── static/
    └── style.css        ← Custom styling
```

---

## ⚡ Quick Start (5 Minutes)

### Step 1 – Install Python packages

Open terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### Step 2 – Run the app

```bash
python app.py
```

### Step 3 – Open in browser

```
http://127.0.0.1:5000
```

The SQLite database (`career_guidance.db`) is created automatically. ✅

---

## 🔑 Features

- ✅ **User Registration & Login** (with password hashing)
- ✅ **Session Management** (Flask sessions)
- ✅ **Career Assessment Form** (18 skills · 16 interests · CGPA)
- ✅ **AI Recommendation Engine** (15 career profiles, weighted scoring)
- ✅ **Top 3 Career Results** with gold/silver/bronze rankings
- ✅ **Assessment History** (view all past results)
- ✅ **SQLite Database** (zero configuration needed)
- ✅ **Responsive Design** (works on mobile & desktop)

---

## 🤖 How the AI Works

The recommendation engine (`recommendation.py`) uses a **weighted scoring algorithm**:

1. Each career has a list of matching **skills** and **interests**
2. Student's selections are compared against each career profile
3. Skills matches score **2.0 points** each
4. Interest matches score **1.5 points** each
5. CGPA bonuses applied: 3.5+ → ×1.2, 3.0+ → ×1.1
6. Careers with CGPA below minimum are excluded
7. Top 3 highest-scoring careers are returned

---

## 👨‍💻 Developer

Developed as a semester project for BS Software Engineering.
