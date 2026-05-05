from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI(title="Sagar Khule | Portfolio")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ──────────────────────────────────────────────
# PORTFOLIO DATA — Edit this section freely
# ──────────────────────────────────────────────

PORTFOLIO_DATA = {
    "name": "Sagar Khule",
    "role": "Python Backend Developer",
    "tagline": "Building scalable backends, RESTful APIs & AI-powered systems.",
    "email": "sagarkhule.2003@gmail.com",
    "phone": "+91 9529122945",
    "github": "https://github.com/24sagar",
    "linkedin": "https://linkedin.com/in/sagar-khule-493112252/",
    "resume_link": "https://drive.google.com/file/d/1JuQPxiLQJZpNgQ_CL_rysrIr-AxtyCL0/view?usp=sharing", 

    "about": (
        "I'm a Computer Engineering student specializing in Python backend development "
        "with hands-on production experience at Predis.ai. I love building efficient, "
        "scalable systems — from REST APIs and Django backends to AI-powered platforms "
        "deployed on AWS. I thrive in Agile teams and enjoy turning complex problems into "
        "clean, maintainable solutions."
    ),

    "skills": [
        {"category": "Languages",    "tags": ["Python", "SQL"]},
        {"category": "Frameworks",   "tags": ["Django", "FastAPI"]},
        {"category": "Cloud",        "tags": ["AWS EC2", "AWS S3", "AWS RDS"]},
        {"category": "Databases",    "tags": ["PostgreSQL", "MySQL"]},
        {"category": "Tools",        "tags": ["Git", "GitHub", "Postman", "VS Code", "Power BI"]},
        {"category": "Concepts",     "tags": ["REST API", "OOP", "DSA", "SDLC", "Agile"]},
        {"category": "Data Science", "tags": ["NumPy", "Pandas", "Matplotlib", "TensorFlow", "OpenCV"]},
    ],

    "experience": [
        {
            "title": "Software Developer",
            "company": "MichaCare",
            "duration": "Present",
            "type": "Current",
            "points": [
                "Built the complete backend for micha.co.in using Python and FastAPI, handling product data, user management, and order flows.",
                "Engineered an AI agent for real-time skin condition analysis using OpenAI Vision API, generating personalized skincare recommendations.",
                "Deployed scalable infrastructure on AWS (EC2, S3, RDS) ensuring high availability and secure data handling.",
                "Integrated Razorpay payment gateway and PDF report generation for seamless end-to-end user experience.",
            ],
        },
        {
            "title": "Software Developer Intern",
            "company": "Predis.ai",
            "duration": "Nov 2025 – May 2026",
            "type": "Internship",
            "points": [
                "Developing and enhancing backend features using Python in a live production environment.",
                "Identifying and resolving critical bugs, reducing system errors and improving reliability.",
                "Collaborating with cross-functional teams to design scalable backend solutions.",
                "Implementing best practices in code quality, version control, and Agile workflows.",
            ],
        },
        {
            "title": "Python Full-Stack Developer Trainee",
            "company": "QSpider Training Institute Deccan",
            "duration": "Feb 2025 – Jun 2025",
            "type": "Training",
            "points": [
                "Designed full-stack web applications using Python, Django, and REST APIs.",
                "Built end-to-end systems with optimized PostgreSQL and MySQL performance.",
                "Implemented secure authentication and authorization systems.",
                "Used NumPy, Pandas, and Matplotlib for data analysis and visualization.",
            ],
        },
        {
            "title": "Python Developer Intern",
            "company": "Blueticks Software Pvt. Ltd., Pune",
            "duration": "Dec 2023 – Jun 2024",
            "type": "Internship",
            "points": [
                "Engineered backend modules using Django, improving request handling and efficiency.",
                "Integrated RESTful APIs for dynamic, data-driven features across applications.",
                "Refactored and optimized code to enhance scalability and maintainability.",
                "Collaborated in Agile teams ensuring timely delivery of quality software.",
            ],
        },
    ],

    "projects": [
        {
            "name": "AI-Powered Skin Analysis & E-commerce Platform",
            "description": (
                "Full backend & AI agent built for MichaCare (micha.co.in). "
                "Analyzes skin conditions via OpenAI Vision API and delivers "
                "personalized skincare recommendations with a complete e-commerce flow."
            ),
            "tech": ["Django", "Python", "OpenAI API", "AWS", "Razorpay", "PostgreSQL"],
            "highlights": [
                "Sole backend developer — designed and built all APIs from scratch",
                "AI agent for real-time skin analysis using OpenAI Vision API",
                "PDF report generation, Razorpay payments & AWS (EC2, S3, RDS) deployment",
            ],
            "github": "#",          # add your repo link here
            "live": "https://micha.co.in",
        },
        {
            "name": "Crowd Counting Using MCNN",
            "description": (
                "Deep learning model using Multi-Column CNN for real-time crowd counting and "
                "density estimation, integrated into a Django web app."
            ),
            "tech": ["Python", "TensorFlow", "OpenCV", "Django", "HTML/CSS"],
            "highlights": [
                "Trained on ShanghaiTech dataset with density map generation",
                "Real-time crowd analysis from user-uploaded images",
                "Responsive Django frontend with OpenCV image processing",
            ],
            "github": "#",
            "live": "#",
        },
        {
            "name": "E-commerce Website for Electronics",
            "description": (
                "A full-featured e-commerce platform with product catalog, cart, checkout, "
                "payment integration, and AWS deployment."
            ),
            "tech": ["Django", "JavaScript", "Bootstrap", "AWS", "PostgreSQL"],
            "highlights": [
                "Product catalog, cart management, and secure checkout",
                "Responsive UI with Bootstrap across all devices",
                "Payment gateway integration and AWS deployment",
            ],
            "github": "#",
            "live": "#",
        },
    ],

    "education": [
        {
            "degree": "B.E. Computer Engineering (Honors in Data Science)",
            "institution": "Dr. D.Y. Patil College of Engineering & Innovation, Pune",
            "year": "2021 – 2025",
            "score": "CGPA: 8.4",
        },
        {
            "degree": "HSC (12th)",
            "institution": "Adarsh Junior College, Pune",
            "year": "2021",
            "score": "77%",
        },
        {
            "degree": "SSC (10th)",
            "institution": "Adv. P.V. Paranjape Vidya Mandir, Pune",
            "year": "2019",
            "score": "83.20%",
        },
    ],

    "certifications": [
        "Python Essential Training",
        "Programming with C++ Language",
        "Storytelling with Power BI Dashboards",
        "2022 Complete SQL Bootcamp: Zero to Hero in SQL",
        "Fundamentals of Big Data",
    ],
}


# ──────────────────────────────────────────────
# ROUTES
# ──────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, **PORTFOLIO_DATA}
    )


@app.get("/api/data")
async def get_data():
    """JSON endpoint — useful if you ever build a React front-end later."""
    return PORTFOLIO_DATA


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
