
"""
UniAssist - NIIT Student Helpdesk
Demo responses use assumed information, not official NIIT policies.
"""

def get_parameter(parameters: dict, *names: str) -> str:
    """Safely retrieve and normalize a Dialogflow parameter."""
    for name in names:
        value = parameters.get(name)
        if value is None or value == "":
            continue
        if isinstance(value, dict):
            value = value.get("name") or value.get("value") or str(value)
        if isinstance(value, list):
            value = ", ".join(str(item) for item in value)
        return str(value).strip()
    return ""


def build_response(intent_name: str, parameters: dict) -> str:
    intent = intent_name.split("/")[-1].strip()
    parameters = parameters if isinstance(parameters, dict) else {}

    program = get_parameter(parameters, "degree_program", "program")
    semester = get_parameter(parameters, "semester")
    department = get_parameter(parameters, "department")

    responses = {
        "Admission_Inquiry": (
            f"Interested in {program}? " if program else ""
        ) + (
            "Welcome to NIIT! For this demonstration, the assumed admission "
            "process includes completing an application form, submitting "
            "academic documents, and attending an admission assessment if required. "
            "Please confirm actual admission dates and eligibility with the admissions office."
        ),

        "Fee_Inquiry": (
    f"For {semester}, " if semester else ""
) + (
    "Regarding university fees, the illustrative semester tuition fee "
    "for this demo is PKR 85,000. An additional examination or registration "
    "fee may apply. These are sample figures, not official NIIT fees. "
    "Please confirm the actual fee voucher with the accounts office."
),

        "Scholarship_Inquiry": (
    "NIIT students can explore scholarships, including illustrative "
    "merit-based and need-based opportunities. For this demonstration, "
    "assume merit consideration starts at a GPA of 3.5, subject to "
    "eligibility and available funding. This is not an official NIIT policy. "
    "Contact Student Affairs for verified scholarship details."
),

        "Attendance_Inquiry": (
            f"For {semester}, " if semester else ""
        ) + (
            "the assumed attendance requirement for this demonstration is 75% "
            "in each course. Students should monitor their attendance regularly "
            "and contact their department regarding shortages. "
            "This percentage is illustrative, not a verified NIIT rule."
        ),

        "Examination_Inquiry": (
            "NIIT examinations generally involve midterm and final assessments "
            "along with applicable sessional work. For this demo, students should "
            "check their department announcements for examination dates, "
            "seating plans, and result updates. Actual schedules must be confirmed "
            "through official university announcements."
        ),

        "Timetable_Inquiry": (
            "Class timetables are organized according to department, semester, "
            "and course. Students should check their department's latest timetable "
            "for lecture timings, classrooms, and instructor details. "
            "Always follow the latest official schedule."
        ),

        "Department_Inquiry": (
            f"You're asking about {department}. " if department else ""
        ) + (
            "NIIT offers academic learning through its departments and programs. "
            "The BS Software Engineering program focuses on programming, "
            "software design, databases, testing, and modern software development. "
            "For verified program details, contact the relevant department."
        ),

        "Contact_Inquiry": (
    "For contact information and administrative assistance, contact "
    "your department for academic questions, the accounts office for "
    "fee matters, admissions for application queries, or Student Affairs "
    "for student support. Please consult official NIIT channels for "
    "verified contact numbers and office timings."
),

        "Default Welcome Intent": (
            "Assalam-o-Alaikum! Welcome to UniAssist, your NIIT student helpdesk. "
            "I can help you with admissions, semester fees, scholarships, "
            "attendance, examinations, timetables, departments, and university contacts. "
            "What would you like to know today?"
        ),

        "Default Fallback Intent": (
            "Sorry, I couldn't understand your question. You can ask me about "
            "admissions, fees, scholarships, attendance, examinations, "
            "timetables, departments, or contact information."
        )
    }

    return responses.get(
        intent,
        "I'm sorry, I couldn't process your inquiry. Please try again."
    )
