# UniAssist – Intelligent University Inquiry and Student Helpdesk Chatbot

**A Dialogflow ES and Python-powered university inquiry chatbot developed for NASTP Institute of Information Technology (NIIT), Lahore.**

## Project Overview

UniAssist is an intelligent university inquiry chatbot designed to help students obtain information about common university-related queries through natural language conversations.

The system uses Dialogflow ES to recognize user intents and extract relevant parameters. A Python Flask webhook processes the recognized inquiries and generates appropriate responses.

The project demonstrates the integration of conversational AI, backend development, software construction practices, automated testing, version control and cloud deployment.

## Objectives

- Develop an interactive university inquiry chatbot.
- Implement intent recognition using Dialogflow ES.
- Extract relevant information through custom entities.
- Integrate Dialogflow with a Python Flask webhook.
- Apply modular software design and input validation.
- Implement automated unit testing.
- Deploy the webhook to a cloud hosting platform.

## Technologies Used

| Technology | Purpose |
|---|---|
| Dialogflow ES | Intent recognition and entity extraction |
| Python | Backend programming |
| Flask | Webhook API |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code hosting |
| EthioDeploy | Cloud deployment |

## Chatbot Features

UniAssist supports the following inquiries:

1. Admission inquiries
2. Fee inquiries
3. Scholarship inquiries
4. Attendance inquiries
5. Examination inquiries
6. Timetable inquiries
7. Department inquiries
8. Contact inquiries

The chatbot also includes a default welcome intent and a fallback intent.

Each custom intent contains 10 training phrases to help Dialogflow recognize different ways students may express their questions.

## Custom Entities

The project uses custom entities for extracting relevant information from student queries:

- `degree_program`
- `department`
- `semester`
- `inquiry_type`

For example, when a student asks, "What is the fee for Semester 4?", Dialogflow can identify the Fee Inquiry intent and extract the semester parameter.

## System Architecture

The system follows this interaction flow:

1. A student submits a natural language query.
2. Dialogflow ES identifies the intent and extracts available parameters.
3. Dialogflow sends an HTTP POST request to the Flask webhook.
4. The Python intent handler processes the inquiry.
5. The webhook returns a fulfillment response.
6. Dialogflow displays the response to the student.

## Project Structure

```text
UniAssist_NIIT/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── webhook/
│   ├── __init__.py
│   └── services/
│       ├── __init__.py
│       └── intent_handler.py
│
└── tests/
    └── test_webhook.py
```

## Installation and Setup

### Prerequisites

- Python 3
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/urwahejaz14/UniAssist-NIIT.git
cd UniAssist-NIIT
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows Command Prompt:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask application locally:

```bash
python app.py
```

The application runs locally on:

`http://127.0.0.1:5000`

The webhook endpoint is:

`http://127.0.0.1:5000/webhook`

## Testing

The project uses Pytest for automated unit testing.

Run the test suite using:

```bash
python -m pytest tests/ -v
```

**Testing result:** 16 unit tests successfully passed during development.

The tests cover intent responses, parameter extraction, welcome and fallback behavior, invalid requests and missing information.

## Live Deployment

The Flask webhook is deployed using EthioDeploy.

**Live application URL:**

https://uniassist-niit.ethiodeploy.app/

**Webhook endpoint:**

https://uniassist-niit.ethiodeploy.app/webhook

The deployed application exposes a health-check response at its root URL and processes Dialogflow fulfillment requests through the `/webhook` endpoint.

## Software Construction Practices

The project applies the following software construction principles:

- **Modularity:** Backend logic is separated into dedicated modules.
- **Separation of concerns:** Flask handles HTTP requests while the intent handler processes inquiry logic.
- **Input validation:** Incoming webhook data is checked before processing.
- **Exception handling:** Unexpected errors are handled gracefully.
- **Reusability:** Parameter extraction and response generation use reusable functions.
- **Automated testing:** Pytest validates important backend behavior.
- **Version control:** Git and GitHub track project development.

## Limitations and Future Enhancements

The current version provides predefined inquiry responses and does not connect to an actual university student information database.

Potential future improvements include:

- Integration with official university databases.
- Real-time student attendance and fee information.
- Personalized student assistance.
- Multilingual chatbot support.
- Administrative dashboard.
- Expanded intent and entity coverage.

## Project Information

**Project:** UniAssist – Intelligent University Inquiry and Student Helpdesk Chatbot

**Institution:** NASTP Institute of Information Technology (NIIT), Lahore

**Student:** Urwa Ejaz

**Registration ID:** F2024SE012

**Course:** Software Construction and Development

**Project Type:** Open-Ended Lab – Dialogflow Chatbot

## Repository

https://github.com/urwahejaz14/UniAssist-NIIT

---

*Developed as an academic software engineering project.*