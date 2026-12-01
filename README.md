# AI Loan Qualification System

An AI-powered loan lead qualification system built using Python, Google Gemini AI, and MySQL. The system automates customer conversations, extracts loan-related information, evaluates leads, and stores structured records in a database.

## Project Overview

This project demonstrates how Generative AI can automate the initial loan lead qualification process by interacting with potential customers and collecting relevant financial and personal information.

## Features

- **AI-Powered Conversations:** Uses Google Gemini AI to interact with potential loan customers.
- **Lead Information Extraction:** Extracts loan amount, employment type, monthly income, location, and customer interest.
- **Automated Lead Scoring:** Evaluates leads using predefined qualification criteria.
- **Lead Categorization:** Classifies leads into HOT, WARM, and COLD categories.
- **MySQL Integration:** Stores structured customer and qualification information.
- **Python-Based Processing:** Handles lead extraction, scoring, and database operations.

## Technology Stack

- Python
- Google Gemini AI
- MySQL
- SQL
- Pandas
- Git and GitHub

## System Workflow

1. Read customer details from input data.
2. Initiate an AI-powered conversation.
3. Collect loan qualification information.
4. Extract structured customer details.
5. Calculate the lead score.
6. Categorize the lead.
7. Store the qualified lead information in MySQL.

## Lead Scoring

The system evaluates leads using five criteria:

| Criteria | Maximum Score |
|---|---:|
| Customer interest | 20 |
| Loan amount | 20 |
| Employment type | 20 |
| Monthly income | 20 |
| Loan urgency | 20 |
| **Total** | **100** |

### Lead Categories

- HOT: 80 and above
- WARM: 50–79
- COLD: Below 50

## Project Structure

```text
AI-Loan-Qualification-System/
├── agent.py
├── conversation.py
├── database.py
├── extract_lead.py
├── full_agent.py
├── lead_record.py
├── qualification.py
├── read_leads.py
├── save_ai_lead.py
├── scoring.py
├── test_database.py
├── test_gemini.py
├── test_qualification.py
└── test_scoring.py
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/amarvr526/AI-Loan-Qualification-System.git
cd AI-Loan-Qualification-System
```

### 2. Install dependencies

```bash
pip install pandas google-genai mysql-connector-python
```

### 3. Configure environment variables

Set your Gemini API key securely:

```bash
export GEMINI_API_KEY="your_api_key"
```

Configure your MySQL connection credentials locally.

### 4. Run the application

```bash
python full_agent.py
```

## Future Enhancements

- Voice-based AI conversations.
- Real-time lead qualification dashboard.
- CRM integration.
- Cloud deployment.
- Advanced lead analytics.

## Author

**Amar V R**

Computer Science and Engineering Graduate

GitHub: [amarvr526](https://github.com/amarvr526)

---

*Developed as a practical project to explore Generative AI, Python automation, SQL databases, and automated lead qualification.*
