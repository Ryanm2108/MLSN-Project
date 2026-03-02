from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


OUT_DIR = Path(__file__).resolve().parent


RESUMES = [
    {
        "slug": "demo_resume_software_engineer",
        "name": "Aarav Mehta",
        "headline": "Software Engineer",
        "contact": "San Jose, CA | aarav.mehta@email.com | github.com/amehta | linkedin.com/in/amehta",
        "sections": [
            (
                "Summary",
                [
                    "Software engineer with experience building web applications, backend APIs, analytics dashboards, and customer-facing platform features. Strong background in Python, Flask, SQL, React, Docker, and cloud deployment."
                ],
            ),
            (
                "Experience",
                [
                    "Software Engineering Intern | NovaTech | Jun 2025 - Sep 2025",
                    "- Built backend APIs using Python and Flask for internal analytics dashboards and reporting workflows.",
                    "- Developed React components for customer-facing web applications and improved application performance.",
                    "- Wrote SQL queries, optimized data pipelines, and supported cloud deployment with Docker.",
                    "- Partnered with engineering teams to ship platform features and improve scalability.",
                ],
            ),
            (
                "Projects",
                [
                    "TaskFlow Platform",
                    "- Built a full-stack web application using React, Flask, SQL, and Docker.",
                    "- Added analytics dashboards, REST APIs, and deployment automation for internal teams.",
                ],
            ),
            (
                "Skills",
                [
                    "Python, Flask, SQL, React, Docker, Cloud Deployment, Backend APIs, Web Applications, Analytics Dashboards, Application Performance"
                ],
            ),
            (
                "Education",
                [
                    "B.S. Computer Science | University of California, Davis | Expected Jun 2027"
                ],
            ),
        ],
        "job_description": """Software Engineer

Required Qualifications
- Experience building web applications and backend APIs
- Strong knowledge of Python, Flask, SQL, and React
- Familiarity with Docker and cloud deployment
- Ability to work across engineering teams to ship platform features
- Experience improving application performance and scalability

Preferred Qualifications
- Experience with analytics dashboards
- Experience with REST APIs and customer-facing products

Skills Needed
Python
Flask
SQL
React
Docker
Cloud deployment
Backend APIs
Web applications
Application performance
Software engineering""",
    },
    {
        "slug": "demo_resume_data_analyst",
        "name": "Maya Chen",
        "headline": "Data Analyst",
        "contact": "Seattle, WA | maya.chen@email.com | github.com/mayachen | linkedin.com/in/mayachen",
        "sections": [
            (
                "Summary",
                [
                    "Data analyst with experience in SQL, Python, Tableau, Excel, dashboard creation, KPI tracking, and business reporting. Comfortable cleaning data, identifying trends, and presenting insights to business teams."
                ],
            ),
            (
                "Experience",
                [
                    "Data Analytics Intern | BrightMetrics | Jun 2025 - Sep 2025",
                    "- Built Tableau dashboards for KPI tracking and executive reporting.",
                    "- Used SQL and Python for data cleaning, analysis, and business reporting workflows.",
                    "- Automated Excel reports for weekly reviews and trend analysis across operations and marketing data.",
                    "- Partnered with business stakeholders to present actionable insights and improve decision-making.",
                ],
            ),
            (
                "Projects",
                [
                    "Sales Insights Dashboard",
                    "- Created a Tableau dashboard to track revenue, conversion, and campaign performance.",
                    "- Used Python and SQL to clean data sources and generate reporting metrics.",
                ],
            ),
            (
                "Skills",
                [
                    "SQL, Python, Tableau, Excel, Data Visualization, Dashboard Creation, KPI Tracking, Reporting, Data Cleaning, Business Analysis"
                ],
            ),
            (
                "Education",
                [
                    "B.S. Statistics | University of Washington | Expected Jun 2027"
                ],
            ),
        ],
        "job_description": """Data Analyst

Required Qualifications
- Experience with SQL, Python, Tableau, and Excel
- Strong data visualization and dashboard creation skills
- Experience with KPI tracking and business reporting
- Ability to clean, analyze, and interpret business data
- Strong communication and analytical skills

Preferred Qualifications
- Experience working with operations or marketing data
- Experience identifying trends and presenting insights

Skills Needed
SQL
Python
Tableau
Excel
Data visualization
Dashboard creation
KPI tracking
Reporting
Data cleaning
Business analysis""",
    },
    {
        "slug": "demo_resume_mechanical_engineer",
        "name": "Sofia Ramirez",
        "headline": "Mechanical Engineering Student",
        "contact": "Austin, TX | sofia.ramirez@email.com | linkedin.com/in/sofiamramirez",
        "sections": [
            (
                "Summary",
                [
                    "Mechanical engineering student with experience in CAD modeling, thermodynamics, manufacturing processes, and prototype testing. Skilled in SolidWorks, AutoCAD, engineering drawings, and mechanical design."
                ],
            ),
            (
                "Experience",
                [
                    "Engineering Intern | Axis Manufacturing | Jun 2025 - Aug 2025",
                    "- Assisted with CAD modeling and mechanical part design for production teams.",
                    "- Created engineering drawings and supported prototype testing and quality checks.",
                    "- Worked on manufacturing documentation, process improvements, and design revisions.",
                ],
            ),
            (
                "Projects",
                [
                    "Portable Cooling Assembly",
                    "- Built and tested a prototype cooling assembly using SolidWorks and fabrication tools.",
                    "- Documented mechanical design tradeoffs, dimensions, and manufacturing constraints.",
                ],
            ),
            (
                "Skills",
                [
                    "SolidWorks, AutoCAD, Mechanical Design, CAD Modeling, Thermodynamics, Manufacturing Processes, Engineering Drawings, Prototyping"
                ],
            ),
            (
                "Education",
                [
                    "B.S. Mechanical Engineering | Texas A&M University | Expected May 2027"
                ],
            ),
        ],
        "job_description": """Social Media Marketing Coordinator

Required Qualifications
- Experience with content creation and social media platforms
- Familiarity with Google Analytics, SEO, and digital marketing
- Strong communication and storytelling skills
- Ability to manage campaigns and track engagement metrics

Skills Needed
Social media
Content creation
Google Analytics
SEO
Digital marketing
Campaign management
Storytelling
Engagement metrics""",
    },
]


def build_pdf(path: Path, resume: dict) -> None:
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="ResumeBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            textColor=HexColor("#1f2937"),
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ResumeHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=HexColor("#0f172a"),
            spaceBefore=10,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ResumeName",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=19,
            leading=22,
            textColor=HexColor("#0f172a"),
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ResumeSub",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=13,
            textColor=HexColor("#334155"),
            spaceAfter=4,
        )
    )

    doc = SimpleDocTemplate(
        str(path),
        pagesize=LETTER,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch,
    )

    story = [
        Paragraph(resume["name"], styles["ResumeName"]),
        Paragraph(resume["headline"], styles["ResumeSub"]),
        Paragraph(resume["contact"], styles["ResumeBody"]),
        Spacer(1, 0.08 * inch),
    ]

    for heading, lines in resume["sections"]:
        story.append(Paragraph(heading, styles["ResumeHeading"]))
        for line in lines:
            story.append(Paragraph(line.replace("&", "&amp;"), styles["ResumeBody"]))

    doc.build(story)


def build_source_text(path: Path, resume: dict) -> None:
    lines = [
        f"Name: {resume['name']}",
        f"Headline: {resume['headline']}",
        f"Contact: {resume['contact']}",
        "",
    ]
    for heading, content in resume["sections"]:
        lines.append(heading)
        lines.extend(content)
        lines.append("")
    lines.append("Suggested Job Description")
    lines.append(resume["job_description"])
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary_lines = [
        "# Demo Resume Set",
        "",
        "These resumes are tuned to work well with the current demo logic in appdesign_editing.py.",
        "",
    ]
    for resume in RESUMES:
        pdf_path = OUT_DIR / f"{resume['slug']}.pdf"
        txt_path = OUT_DIR / f"{resume['slug']}.txt"
        build_pdf(pdf_path, resume)
        build_source_text(txt_path, resume)
        summary_lines.extend(
            [
                f"## {resume['name']} - {resume['headline']}",
                f"PDF: {pdf_path.name}",
                "Suggested job description:",
                resume["job_description"],
                "",
            ]
        )
    (OUT_DIR / "demo_resume_notes.md").write_text("\n".join(summary_lines), encoding="utf-8")


if __name__ == "__main__":
    main()
