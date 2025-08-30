# AI-Powered Content Orchestration Platform

A complete marketing automation tool that uses the Groq API to generate social media content, allows users to schedule it, and provides a modern web interface for content management.

## Features

- 🤖 **AI Content Generation**: Generate engaging social media content using Groq's fast AI models
- 📅 **Content Scheduling**: Schedule posts for automatic publishing
- 🔐 **User Authentication**: Secure JWT-based authentication system
- 📱 **Modern UI**: Clean, responsive interface built with Next.js and Tailwind CSS
- 🚀 **Real-time Updates**: Live content management and status tracking
- 🐳 **Containerized**: Fully containerized with Docker for easy deployment

## Tech Stack

- **Frontend**: Next.js 15 with TypeScript, Tailwind CSS
- **Backend**: FastAPI (Python) with SQLAlchemy ORM
- **Database**: PostgreSQL for primary data storage
- **Cache & Message Broker**: Redis
- **AI**: Groq API for content generation
- **Async Tasks**: Celery with Redis
- **Containerization**: Docker & Docker Compose

## Prerequisites

- Docker and Docker Compose installed
- Groq API key (get one at [https://console.groq.com/](https://console.groq.com/))

## Quick Start

1. **Clone and navigate to the project:**
   ```bash
   cd ai-content-platform
   ```

2. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   SECRET_KEY=your_super_secret_key_here
   ```

3. **Start the application:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Usage

1. **Register/Login**: Create an account or sign in with existing credentials
2. **Generate Content**: Enter a topic and click "Generate" to create AI-powered content
3. **Create Posts**: Write content manually or use AI-generated content
4. **Schedule Posts**: Set a date and time for automatic publishing
5. **Manage Posts**: Edit, delete, or view the status of your posts

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login user

### Posts
- `GET /posts/` - Get all posts for authenticated user
- `POST /posts/` - Create a new post
- `PUT /posts/{id}` - Update a post
- `DELETE /posts/{id}` - Delete a post
- `POST /posts/generate` - Generate AI content

## Project Structure

```
ai-content-platform/
├── backend/
│   ├── routers/
│   │   ├── auth.py
│   │   └── posts.py
│   ├── database.py
│   ├── models.py
│   ├── auth.py
│   ├── ai_service.py
│   ├── celery_worker.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app/
│   │   ├── dashboard/
│   │   │   └── page.tsx
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── components/
│   │   ├── PostCreator.tsx
│   │   └── PostList.tsx
│   ├── lib/
│   │   └── api.ts
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Development

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

### Running Celery Worker
```bash
cd backend
celery -A celery_worker.celery_app worker --loglevel=info
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key | Yes |
| `SECRET_KEY` | Secret key for JWT tokens | Yes |
| `DATABASE_URL` | PostgreSQL connection string | Auto-set |
| `REDIS_URL` | Redis connection string | Auto-set |

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support, please open an issue in the GitHub repository or contact the development team.
