# 🚀 ChexBuilds Email Microservice

A **FastAPI-based email microservice** that receives project requests from a frontend form and sends **professional HTML emails** to both the client and the developer using the **Brevo Email API**.

This project demonstrates how modern SaaS applications handle **contact forms, transactional emails, and backend email automation**.

---

## ✨ Features

* 📩 Send confirmation email to the client
* 🧑‍💻 Notify developer of new project leads
* 🎨 Professional HTML email templates
* ⚡ FastAPI REST API backend
* 📧 Brevo transactional email integration
* 🌐 Ready for deployment on Render
* 🔐 Environment variable configuration
* 🧾 Auto API documentation with Swagger

---

## 🧠 Architecture

```
Frontend Website (HTML + JS)
           │
           │  POST /submit-project
           ▼
FastAPI Backend (Render)
           │
           ▼
Brevo Email API
           │
           ▼
Emails delivered to:
  • Client
  • Developer
```

---

## 🛠 Tech Stack

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| FastAPI      | Backend API             |
| Python       | Core language           |
| Brevo API    | Email delivery          |
| Pydantic     | Data validation         |
| Uvicorn      | ASGI server             |
| HTML Email   | Styled email templates  |
| Render       | Backend deployment      |
| InfinityFree | Static frontend hosting |

---

## 📁 Project Structure

```
email_service/
│
├── main.py
├── email_service.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/email-service.git
cd email-service
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory.

```
BREVO_API_KEY=your_brevo_api_key
SENDER_EMAIL=your_verified_sender_email
DEVELOPER_EMAIL=your_email_for_leads
```

---

## ▶️ Run the Server

Start the FastAPI server locally.

```bash
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI automatically generates API docs.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 📩 API Endpoint

### Submit Project Request

**POST**

```
/submit-project
```

Example request:

```json
{
  "name": "John Doe",
  "email": "john@gmail.com",
  "project": "AI Chatbot",
  "description": "Need chatbot for my website"
}
```

Response:

```json
{
  "status": "emails sent successfully"
}
```

---

## 📧 Email Workflow

When a project is submitted:

1️⃣ Client receives confirmation email
2️⃣ Developer receives project lead notification

Client email example:

```
Hello John,

We received your project request.
Our team will contact you shortly.

— ChexBuilds
```

---

## 🌍 Deployment (Render)

Push project to GitHub and deploy.

Start command:

```
uvicorn main:app --host 0.0.0.0 --port 10000
```

Build command:

```
pip install -r requirements.txt
```

Add environment variables in Render dashboard.

---

## 🔐 Security Notes

* Never commit `.env` files
* Rotate Brevo API keys regularly
* Use verified sender domains for production
* Add rate limiting for public APIs

---

## 🚀 Future Improvements

* Email templates using Jinja2
* Async background email sending
* CAPTCHA for spam protection
* Project request database
* Analytics & logging
* Email tracking

---

## 👨‍💻 Author

**Chennurichandrasekhar**

* GitHub: https://github.com/Chanduchennuri
* Portfolio: https://chexfoliobuilds.page.gd

---

## ⭐ Support

If you found this project useful, consider giving it a **star ⭐ on GitHub**.

---

## 📜 License

MIT License

