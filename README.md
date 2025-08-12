# 🚀 API Learning Journey with Flask  

This repository documents my hands-on journey of learning **APIs from scratch to advanced level** — from making my first GET request to building full-fledged REST APIs with authentication, database integration, and AI-powered responses.  

## 📚 What I’ve Learned So Far  

### **Phase 1 — API Basics**  
- Consumed public APIs using Python’s `requests` library  
- Built my first Flask API with:
  - `GET` routes for static responses
  - `POST` routes to handle JSON requests  
- Learned to test APIs using **Postman** and `curl`  

---

### **Phase 2 — Intermediate API Use & Creation**  
#### **Concepts Practiced**
- REST API creation with Flask  
- Path variables & query parameters  
- API key authentication  
- CRUD operations with SQLite database  
- Integrating AI APIs (Ollama) into a Flask app  
- Handling JSON input & output  

#### **Projects Completed**
1. **Menstrual Cycle Predictor API v1**  
   - Accepts cycle data, predicts next period date using ML model  
   - Stores history of predictions in memory  
   - Integrated with **Ollama** to generate chatbot-style menstrual health advice  

2. **Library Book Management API**  
   - CRUD operations for managing books in a library  
   - SQLite for data persistence  
   - API key authentication  

---

## ⏳ What’s Next  
- Add **token-based authentication** (JWT)  
- Store chatbot responses in database for persistent history  
- Consume more external APIs (Weather, News, AI cloud APIs)  
- Implement pagination, filtering, and error handling middleware  
- API documentation with **Swagger/OpenAPI**  
- Deploy projects to the cloud (Render, Railway, AWS, etc.)  

---

## 🛠️ Tech Stack  
- **Python** (Flask, Requests, SQLite3, Pickle)  
- **Postman** for API testing  
- **Ollama** for local AI integration  
- **Git & GitHub** for version control  

---

## 💡 How to Run Locally  
1. Clone this repository:  
```bash
git clone https://github.com/<ashwinitadkale>/<flask_api_learning_journey>.git
cd <flask_api_learning_journey>
```

2. Create & activate a virtual environment:  
```bash
python -m venv venv
source venv/bin/activate    # Mac/Linux
venv\Scripts\activate       # Windows
```

3. Install dependencies:  
```bash
pip install -r requirements.txt
```

4. Run the API:  
```bash
python <filename>.py
```

5. Test using Postman or curl.  

---

## 🎯 Goal of This Journey  
To gain the **practical skills** needed to confidently build, test, secure, and deploy real-world APIs for projects in data science, AI, and web applications.  
