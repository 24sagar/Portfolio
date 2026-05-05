# Sagar Khule — Personal Portfolio

> A fast, minimal, and modern developer portfolio built with **FastAPI** + **Jinja2** templates.  
> Live at → [sagarkhule.dev](https://sagarkhule.dev) *(update with your actual URL)*

---

## ✨ Features

- ⚡ FastAPI backend serving Jinja2 HTML templates
- 🎨 Dark terminal-noir design with glowing green accents
- 🖱️ Custom animated cursor with follower effect
- ⌨️ Typed text loop cycling through roles
- 📜 Scroll-triggered reveal animations
- 🃏 3D tilt effect on project cards
- 📱 Fully responsive — mobile, tablet, desktop
- 📄 One-click resume download
- 🔗 `/api/data` JSON endpoint for future use

---

## 🗂 Project Structure

```
portfolio/
├── main.py                  # FastAPI app + all portfolio content
├── requirements.txt         # Python dependencies
├── Procfile                 # For Render deployment
├── .gitignore
├── static/
│   ├── css/
│   │   └── style.css        # All styles
│   ├── js/
│   │   └── main.js          # Animations & interactions
│   └── resume/
│       └── Sagar_Khule_Resume.pdf
└── templates/
    └── index.html           # Jinja2 HTML template
```

---

## 🚀 Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/24sagar/portfolio.git
cd portfolio
```

### 2. Create & activate virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the development server
```bash
python main.py
# OR
uvicorn main:app --reload
```

### 5. Open in browser
```
http://localhost:8000
```

---

## ✏️ Updating Content

All portfolio data is in a single dictionary at the top of **`main.py`**.  
No database, no config files — just edit and save.

| Section | Key in `PORTFOLIO_DATA` |
|---|---|
| Name, role, tagline | `name`, `role`, `tagline` |
| Social links | `github`, `linkedin`, `email` |
| Resume | `resume_link` |
| About paragraph | `about` |
| Tech skills | `skills` |
| Work experience | `experience` |
| Projects | `projects` |
| Education | `education` |
| Certifications | `certifications` |

### Adding a new project
```python
{
    "name": "Your Project Name",
    "description": "Short description of what it does.",
    "tech": ["Python", "FastAPI", "PostgreSQL"],
    "highlights": [
        "Key feature or achievement 1",
        "Key feature or achievement 2",
    ],
    "github": "https://github.com/24sagar/your-repo",
    "live": "https://yourproject.com",
},
```

### Adding your photo
1. Place your photo at `static/images/profile.jpg`
2. In `templates/index.html`, replace the `.avatar-inner` div:
```html
<img
  src="/static/images/profile.jpg"
  alt="Sagar Khule"
  style="width:200px;height:200px;border-radius:50%;object-fit:cover;"
/>
```

---

## 🌐 Deployment (Render)

### 1. Make sure `Procfile` exists in root
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### 2. Push to GitHub
```bash
git add .
git commit -m "deploy: portfolio"
git push origin main
```

### 3. Create Web Service on Render
1. Go to [render.com](https://render.com) → **New → Web Service**
2. Connect your GitHub repo
3. Set the following:

| Field | Value |
|---|---|
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Instance Type | Free |

4. Click **Deploy** — live in ~2 minutes

### 4. Custom Domain (Optional)
Render Dashboard → **Settings → Custom Domains** → add your domain → update DNS with the CNAME provided.

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, Uvicorn |
| Templating | Jinja2 |
| Frontend | Vanilla HTML, CSS, JavaScript |
| Fonts | Syne + Space Mono (Google Fonts) |
| Hosting | Render |

---

## 📬 Contact

**Sagar Khule**  
📧 sagarkhule.2003@gmail.com  
📞 +91 9529122945  
🔗 [linkedin.com/in/sagar-khule-493112252](https://linkedin.com/in/sagar-khule-493112252/)  
🐙 [github.com/24sagar](https://github.com/24sagar)

---

*Designed & built by Sagar Khule — 2025*
