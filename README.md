# Smart Ration PDS

**A Django-based Smart Ration Distribution System (PDS) for efficient and transparent allocation of essential commodities.**

---

##  Project Overview

The **Smart Ration PDS** digitizes the traditional Public Distribution System by providing:

- Transparent record-keeping of ration transactions
- Role-based access for admins, shopkeepers, and citizens
- AI-powered chatbot for user queries
- Digital billing and real-time monitoring
- Fraud reduction and error minimization

---

##  Features

- **User Authentication:** Secure login for citizens, shopkeepers, and administrators
- **Ration Management:** View and manage ration allocations
- **Real-Time Tracking:** Monitor stock availability and distribution in real-time
- **AI Chatbot Support:** Assist citizens in checking entitlements and PDS status
- **Digital Billing:** Generate automated bills to reduce manual errors

---

##  Technology Stack

- **Backend:** Django, Python
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite (can be upgraded to MySQL/PostgreSQL)
- **Version Control:** Git & GitHub

---

## Project Structure
smart_ration/
│
├── smart_ration/ # Django project folder
├── app_name/ # Django app folder (replace with actual app name)
├── templates/ # HTML templates
├── static/ # CSS, JS, images
├── manage.py
├── requirements.txt
└── .gitignore

##  Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/Smart_Ration_PDS.git
cd Smart_Ration_PDS

2.Create & activate virtual environment

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate


3.Install dependencies
pip install -r requirements.txt

4.Run migrations
python manage.py makemigrations
python manage.py migrate

5.Run the server
python manage.py runserver
