# FastAPI Form Application (REST API + Form Handling)

This project is a backend application built using **FastAPI** that demonstrates how to handle **form data submission** along with RESTful API design. It shows how to accept, validate, and process user input from forms instead of just JSON-based APIs.
---

## 🚀 Overview
This project focuses on building a form-based application where users can submit data (e.g., registration form, contact form, or feedback form), and the backend processes and stores that data.
It covers:
* Handling form data using FastAPI
* Validating user input
* Storing submitted data (optional database integration)
* Building REST endpoints for form submission and retrieval
---

## ⚙️ Features
* Submit form data (name, email, message, etc.)
* Validate input fields
* Retrieve submitted form data
* Update submitted entries
* Delete form records
* RESTful API design
* Automatic API documentation (`/docs`)
---

## 🛠️ Tech Stack
* **Backend**: FastAPI
* **Language**: Python
* **Validation**: Pydantic
* **Form Handling**: FastAPI Form class
* **Server**: Uvicorn
* **Database (optional)**: SQLite
---



## ▶️ How to Run
1. Run server:

   ```
   uvicorn main:app --reload
   ```
2. Open API docs:

   ```
   http://127.0.0.1:8000/docs
   ```

---

## 🧠 What This Project Teaches

Most beginners only work with JSON APIs and ignore real-world input handling. This project forces you to understand:
* Handling form data instead of only JSON
* Input validation and field constraints
* Backend processing of user-submitted data
* Structuring APIs for real-world applications
---
## 📎 Conclusion
This project demonstrates how to handle form-based input using FastAPI and integrate it with backend logic. It’s a practical step toward building real-world applications where user input plays a critical role.
