# 🎬 OTT Streaming Platform

A full-stack **Over-The-Top (OTT) streaming platform** built with **Django REST Framework** and **React** — featuring a React-powered user interface, a Django-template-based admin panel, JWT authentication, watchlist management, watch history tracking, and more.

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Django, Django REST Framework (DRF) |
| **User Frontend** | React, HTML5, CSS3 |
| **Admin Panel** | Django Templates (Server-side rendered) |
| **Auth** | Token-based Authentication |
| **Database** | SQLite (dev) / MySQL (prod) |
| **API** | RESTful API |

---

## 🗂️ Project Structure

```
ott-streaming-platform/
├── admin/
│   └── admin_ott/          # Admin panel — Django Templates
├── user/                   # User-facing frontend — React
├── .gitignore
└── README.md
```

---

## ✨ Features

### 👤 User Side (React)
- Browse and stream movies
- User registration and login
- Token-secured protected routes
- Watchlist — add and remove movies
- Watch history — track and delete viewed content
- Change password from profile
- Logout

### 🛠️ Admin Side (Django Templates)
- Server-side rendered admin dashboard
- Add, edit, and delete movies/shows
- Manage user accounts
- Monitor platform content

---

## 📡 API Reference

Base URL: `http://localhost:8000`

### 🔐 Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/signup` | Register a new user |
| POST | `/api/login` | Login and receive auth token |
| POST | `/api/logout` | Logout and invalidate token |
| POST | `/api/change_password` | Change user password |

### 🎥 Movies

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/movies_list` | Get all available movies |
| GET | `/api/movie_detail/<id>` | Get details of a specific movie |

### 📋 Watchlist

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/get_watchlist` | Get the user's watchlist |
| POST | `/api/add_watchlist/<movie_id>` | Add a movie to the watchlist |
| DELETE | `/api/delete_watchlist/<movie_id>` | Remove a movie from the watchlist |

### 🕒 Watch History

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/get_watchhistory` | Get the user's watch history |
| POST | `/api/add_watchhistory/<movie_id>` | Add a movie to watch history |
| DELETE | `/api/delete_watchhistory/<movie_id>` | Remove a movie from watch history |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- pip & npm

---

### 🔧 Backend Setup

```bash
# Clone the repository
git clone https://github.com/muhammedashiq-dev/ott-streaming-platform.git
cd ott-streaming-platform

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run the development server
python manage.py runserver
```

The backend API will be available at `http://localhost:8000/`

---

### 🎨 User Frontend Setup (React)

```bash
# Navigate to the user frontend directory
cd user

# Install dependencies
npm install

# Start the development server
npm start
```

The React app will be available at `http://localhost:3000/`

---

### 🖥️ Admin Panel

The admin panel is built with Django Templates and runs on the same backend server.

```
http://localhost:8000/admin/
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
DATABASE_URL=your_database_url
ALLOWED_HOSTS=localhost,127.0.0.1
```
---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/YourFeature`
3. Commit your changes: `git commit -m 'Add YourFeature'`
4. Push to the branch: `git push origin feature/YourFeature`
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Muhammed Ashiq**
- GitHub: [@muhammedashiq-dev](https://github.com/muhammedashiq-dev)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/muhammed-ashiq-605459355/)

---

> ⭐ If you found this project useful, please give it a star!
