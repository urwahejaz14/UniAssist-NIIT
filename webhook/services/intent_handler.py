
"""
UniAssist - Intent Handler
Processes Dialogflow intents and generates appropriate responses.
"""

from typing import Any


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
    """
    Generate a response based on the detected Dialogflow intent.
    Official university policies must be confirmed with administration.
    """

    intent = intent_name.split("/")[-1].strip()
    parameters = parameters if isinstance(parameters, dict) else {}

    program = get_parameter(
        parameters, "degree_program", "program"
    )
    semester = get_parameter(
        parameters, "semester"
    )
    department = get_parameter(
        parameters, "department"
    )

    responses = {
        "Admission_Inquiry": (
            f"You're asking about admission in {program}. "
            if program else "You're asking about university admissions. "
        ) + (
            "For verified eligibility criteria, application deadlines, "
            "required documents and available programs, please contact "
            "the NIIT admissions office."
        ),

        "Fee_Inquiry": (
            f"You're asking about fees for {semester}. "
            if semester else "You're asking about university fees. "
        ) + (
            "Please contact the NIIT accounts or administration office "
            "for the latest fee structure, payment deadlines and "
            "available payment methods."
        ),

        "Scholarship_Inquiry": (
            "NIIT students can contact the administration or student "
            "affairs office to confirm available scholarships, "
            "eligibility requirements, application procedures and deadlines."
        ),

        "Attendance_Inquiry": (
            f"You're asking about attendance for {semester}. "
            if semester else "You're asking about attendance requirements. "
        ) + (
            "Please confirm the minimum attendance requirement and "
            "your current attendance record with your department."
        ),

        "Examination_Inquiry": (
            "For examination schedules, paper dates, examination rules "
            "and result information, please check official university "
            "announcements or contact your department."
        ),

        "Timetable_Inquiry": (
            "For the latest class timetable, lecture timings and room "
            "information, please consult your department or official "
            "university timetable."
        ),

        "Department_Inquiry": (
            f"You're asking about {department}. "
            if department else "You're asking about university departments. "
        ) + (
            "Please contact the relevant department or university "
            "administration for verified program and department information."
        ),

        "Contact_Inquiry": (
            "For official contact information, office timings and "
            "administrative assistance, please consult the NIIT official "
            "website or visit the university administration office."
        ),

        "Default Welcome Intent": (
            "Welcome to UniAssist! I'm your NIIT student helpdesk "
            "assistant. You can ask me about admissions, fees, "
            "scholarships, attendance, examinations, timetables, "
            "departments and contact information."
        ),

        "Default Fallback Intent": (
            "I'm sorry, I couldn't understand your question. "
            "Please try asking about admissions, fees, scholarships, "
            "attendance, examinations, timetables or departments."
        ),
    }

    return responses.get(
        intent,
        "I'm sorry, I couldn't process that inquiry. "
        "Please try rephrasing your question."
    )
