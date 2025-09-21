# FastAPI Boot Camp - CRUD with PostgreSQL

A FastAPI application demonstrating CRUD operations with PostgreSQL database integration.

## Features

- 🚀 FastAPI framework with automatic API documentation
- 🐘 PostgreSQL database integration
- 📝 Complete CRUD operations for Users and Posts
- 🔧 SQLAlchemy ORM with Pydantic schemas
- 📁 Clean, modular project structure
- 🔄 Database migrations and table creation

## Project Structure

```
fastAPIBootCamp/
├── app/
│   ├── api/          # API route handlers
│   ├── core/         # Database configuration
│   ├── crud/         # Database operations
│   ├── models/       # SQLAlchemy models
│   └── schemas/      # Pydantic schemas
├── scripts/          # Utility scripts
├── tests/            # Test files
├── main.py           # FastAPI application entry point
├── requirements.txt  # Python dependencies
└── .env             # Environment variables
```

## Setup and Installation

### 1. Clone and Setup Virtual Environment

```bash
# Clone the repository
git clone <repository-url>
cd fastAPIBootCamp

# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. PostgreSQL Setup

#### Option A: Install PostgreSQL locally

1. **Install PostgreSQL** on your system:
   - macOS: `brew install postgresql`
   - Ubuntu: `sudo apt-get install postgresql postgresql-contrib`
   - Windows: Download from [postgresql.org](https://www.postgresql.org/download/)

2. **Start PostgreSQL service**:
   - macOS: `brew services start postgresql`
   - Ubuntu: `sudo systemctl start postgresql`
   - Windows: Use Services or pgAdmin

3. **Create database and user**:
   ```bash
   # Connect to PostgreSQL
   psql -U postgres
   
   # Create database and user
   CREATE DATABASE fastapi_db;
   CREATE USER fastapi_user WITH PASSWORD 'fastapi_password';
   GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;
   \q
   ```

4. **Update .env file** with your database credentials:
   ```
   DATABASE_URL=postgresql://fastapi_user:fastapi_password@localhost:5432/fastapi_db
   ```

#### Option B: Use the database creation script

If you have PostgreSQL running but need to create the database:

```bash
python scripts/create_db.py
```

### 4. Run the Application

```bash
# Start the development server
fastapi dev main.py

# Or alternatively
uvicorn main:app --reload
```

The application will be available at:
- **API**: http://localhost:8000
- **Interactive Documentation**: http://localhost:8000/docs
- **Alternative Documentation**: http://localhost:8000/redoc

## API Endpoints

### Users
- `POST /users/` - Create a new user
- `GET /users/` - Get all users (with pagination)
- `GET /users/{user_id}` - Get a specific user
- `PUT /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user

### Posts
- `POST /posts/` - Create a new post
- `GET /posts/` - Get all posts (with pagination)
- `GET /posts/{post_id}` - Get a specific post
- `GET /posts/author/{author_id}` - Get posts by author
- `PUT /posts/{post_id}` - Update a post
- `DELETE /posts/{post_id}` - Delete a post

## Example Usage

### Create a User
```bash
curl -X POST "http://localhost:8000/users/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "John Doe",
       "email": "john@example.com"
     }'
```

### Create a Post
```bash
curl -X POST "http://localhost:8000/posts/" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "My First Post",
       "content": "This is the content of my first post.",
       "author_id": 1
     }'
```

### Get All Users
```bash
curl "http://localhost:8000/users/"
```

## Database Models

### User
- `id`: Primary key
- `name`: User's name
- `email`: User's email (unique)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Post
- `id`: Primary key
- `title`: Post title
- `content`: Post content
- `author_id`: Reference to user ID
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Environment Variables

Create a `.env` file in the root directory:

```
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

## Development

### Running Tests
```bash
# TODO: Add test framework and run tests
pytest
```

### Code Formatting
```bash
# TODO: Add code formatting tools
black .
isort .
```

## Troubleshooting

### Database Connection Issues
1. Ensure PostgreSQL is running
2. Verify database credentials in `.env` file
3. Check if the database exists
4. Ensure the user has proper permissions

### Import Errors
1. Activate the virtual environment
2. Install all dependencies: `pip install -r requirements.txt`
3. Ensure you're in the project root directory

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is for educational purposes as part of FastAPI Boot Camp.
