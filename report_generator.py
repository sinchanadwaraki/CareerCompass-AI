
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)
from reportlab.lib.units import inch
from xml.sax.saxutils import escape
from datetime import date

from roadmap import generate_roadmap


def create_career_report(student_name, recommendations):

    file_name = "CareerCompass_Report.pdf"

    doc = SimpleDocTemplate(
        file_name,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=24,
        textColor=colors.HexColor("#173B67"),
        alignment=TA_CENTER,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#176B87"),
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = styles["BodyText"]

    content = []

    # Report heading
    content.append(
        Paragraph("CAREERCOMPASS AI", title_style)
    )

    content.append(
        Paragraph(
            "Personalized Career Assessment Report",
            ParagraphStyle(
                "Subtitle",
                parent=normal_style,
                alignment=TA_CENTER,
                textColor=colors.grey
            )
        )
    )

    content.append(Spacer(1, 25))

    content.append(
        Paragraph(
            f"<b>Student Name:</b> {escape(str(student_name))}",
            normal_style
        )
    )

    content.append(
        Paragraph(
            f"<b>Report Date:</b> {date.today().strftime('%d %B %Y')}",
            normal_style
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Your Career Recommendations", heading_style)
    )

    # Career match summary table
    table_data = [
        ["Career", "Match Score"]
    ]

    for career in recommendations:
        table_data.append([
            Paragraph(escape(str(career["career"])), normal_style),
            f"{career['score']}%"
        ])

    career_table = Table(
        table_data,
        colWidths=[4.5 * inch, 1.5 * inch]
    )

    career_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#173B67")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("BACKGROUND", (0, 1), (-1, -1),
         colors.HexColor("#F0F5FA")),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    content.append(career_table)

    # Detailed career analysis
    content.append(
        Paragraph("Career Skill Analysis", heading_style)
    )

    for career in recommendations:

        content.append(
            Paragraph(
                escape(str(career["career"])),
                styles["Heading3"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Match Score:</b> {career['score']}%",
                normal_style
            )
        )

        matched = career["matched_skills"]
        missing = career["missing_skills"]

        content.append(
            Paragraph(
                "<b>Skills You Have:</b> "
                + escape(", ".join(matched or ["None listed"])),
                normal_style
            )
        )

        content.append(
            Paragraph(
                "<b>Skills to Improve:</b> "
                + escape(", ".join(missing or ["None"])),
                normal_style
            )
        )

        # Personalized learning roadmap
        if missing:

            content.append(
                Paragraph("Suggested Learning Roadmap", styles["Heading4"])
            )

            roadmap = generate_roadmap(missing)

            for step, task in enumerate(roadmap, start=1):

                content.append(
                    Paragraph(
                        f"<b>Step {step}: "
                        f"{escape(str(task['skill']))}</b>",
                        normal_style
                    )
                )

                content.append(
                    Paragraph(
                        escape(str(task["action"])),
                        normal_style
                    )
                )

                content.append(Spacer(1, 5))

        content.append(Spacer(1, 12))

    content.append(Spacer(1, 15))

    content.append(
        Paragraph("Your Next Steps", heading_style)
    )

    next_steps = [
        "Choose a career that matches your interests and strengths.",
        "Work on the missing skills identified in this report.",
        "Build practical projects to demonstrate your knowledge.",
        "Prepare your resume and practice interview questions.",
        "Explore internships and placement opportunities."
    ]

    for step in next_steps:
        content.append(
            Paragraph(f"• {step}", normal_style)
        )
        content.append(Spacer(1, 5))

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "Generated by CareerCompass AI | Your Career Discovery Partner",
            ParagraphStyle(
                "FooterText",
                parent=normal_style,
                alignment=TA_CENTER,
                textColor=colors.grey,
                fontSize=9
            )
        )
    )

    doc.build(content)

    return file_name
