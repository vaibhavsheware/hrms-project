from database.database import SessionLocal
from database.models import Job

jobs = [
  {
    "title": "Software Engineer",
    "description": "Responsible for building backend services using FastAPI and SQLAlchemy.",
    "department": "Engineering",
    "location": "Pune, India",
    "employment_type": "Full-time",
    "experience_required": 2
  },
  {
    "title": "Frontend Developer",
    "description": "Work with React and Tailwind to build user-facing applications.",
    "department": "Engineering",
    "location": "Mumbai, India",
    "employment_type": "Full-time",
    "experience_required": 1
  },
  {
    "title": "HR Executive",
    "description": "Manage employee onboarding, recruitment and HR operations.",
    "department": "Human Resources",
    "location": "Delhi, India",
    "employment_type": "Full-time",
    "experience_required": 1
  },
  {
    "title": "Data Analyst",
    "description": "Analyze data and create BI dashboards for stakeholders.",
    "department": "Business Intelligence",
    "location": "Remote",
    "employment_type": "Full-time",
    "experience_required": 3
  },
  {
    "title": "Project Manager",
    "description": "Plan, track, and deliver software projects on timeline.",
    "department": "Management",
    "location": "Hyderabad, India",
    "employment_type": "Full-time",
    "experience_required": 5
  },
  {
    "title": "QA Engineer",
    "description": "Perform manual and automated testing of software products.",
    "department": "Quality Assurance",
    "location": "Bangalore, India",
    "employment_type": "Full-time",
    "experience_required": 2
  },
  {
    "title": "DevOps Engineer",
    "description": "Maintain CI/CD pipelines, cloud infra, and monitoring tools.",
    "department": "DevOps",
    "location": "Pune, India",
    "employment_type": "Full-time",
    "experience_required": 3
  },
  {
    "title": "Backend Intern",
    "description": "Assist in building REST APIs under senior engineers.",
    "department": "Engineering",
    "location": "Remote",
    "employment_type": "Internship",
    "experience_required": 0
  },
  {
    "title": "UI/UX Designer",
    "description": "Design wireframes, prototypes and improve user experience.",
    "department": "Design",
    "location": "Chennai, India",
    "employment_type": "Full-time",
    "experience_required": 1
  },
  {
    "title": "Accountant",
    "description": "Handle billing, invoices, and financial compliance tasks.",
    "department": "Finance",
    "location": "Mumbai, India",
    "employment_type": "Full-time",
    "experience_required": 2
  },
  {
    "title": "Customer Support Executive",
    "description": "Assist customers via phone and email for issue resolution.",
    "department": "Support",
    "location": "Pune, India",
    "employment_type": "Full-time",
    "experience_required": 0
  },
  {
    "title": "Network Engineer",
    "description": "Manage and troubleshoot network infrastructure.",
    "department": "IT",
    "location": "Noida, India",
    "employment_type": "Full-time",
    "experience_required": 4
  },
  {
    "title": "Content Writer",
    "description": "Write blogs, scripts, social media content and marketing copies.",
    "department": "Marketing",
    "location": "Remote",
    "employment_type": "Part-time",
    "experience_required": 1
  },
  {
    "title": "Operations Manager",
    "description": "Ensure smooth execution of daily company operations.",
    "department": "Operations",
    "location": "Bangalore, India",
    "employment_type": "Full-time",
    "experience_required": 6
  },
  {
    "title": "Security Analyst",
    "description": "Monitor systems for potential security risks and incidents.",
    "department": "Cybersecurity",
    "location": "Hyderabad, India",
    "employment_type": "Full-time",
    "experience_required": 3
  },
  {
    "title": "Machine Learning Engineer",
    "description": "Build ML models and integrate them with production systems.",
    "department": "AI/ML",
    "location": "Bangalore, India",
    "employment_type": "Full-time",
    "experience_required": 2
  },
  {
    "title": "Recruiter",
    "description": "Manage hiring process, interviews and candidate pipeline.",
    "department": "Human Resources",
    "location": "Chennai, India",
    "employment_type": "Full-time",
    "experience_required": 1
  },
  {
    "title": "Office Admin",
    "description": "Handle office documentation, vendor management and supplies.",
    "department": "Administration",
    "location": "Delhi, India",
    "employment_type": "Full-time",
    "experience_required": 0
  },
  {
    "title": "Sales Executive",
    "description": "Handle client meetings, demos and negotiate deals.",
    "department": "Sales",
    "location": "Pune, India",
    "employment_type": "Full-time",
    "experience_required": 1
  },
  {
    "title": "Python Developer",
    "description": "Build backend services, scripts and automation tools using Python.",
    "department": "Engineering",
    "location": "Remote",
    "employment_type": "Full-time",
    "experience_required": 2
  }
]


db =SessionLocal()
for job_data in jobs:
    job = Job(**job_data)
    db.add(job)

db.commit()
db.close()