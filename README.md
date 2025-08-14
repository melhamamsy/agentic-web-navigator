# Agentic Web Navigator

A FastAPI web application with multiple routes for exploring books, articles, courses, and projects. Features a beautiful homepage with a text input form.

## Features

- **Homepage**: Modern, responsive design with a centered text box for user input
- **AI Navigation**: OpenAI-powered text analysis to navigate between tabs
- **Books Route**: `/books` - Access to a collection of books with author, year, and genre information
- **Articles Route**: `/articles` - Browse articles with categories and read times
- **Courses Route**: `/courses` - Explore educational courses with instructors and pricing
- **Projects Route**: `/projects` - View portfolio projects with technologies and links

## Project Structure

```
agentic_web_navigator/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── .env                # Environment variables (create this file)
├── .gitignore          # Git ignore rules
├── data/               # JSON data files
│   ├── books.json
│   ├── articles.json
│   ├── courses.json
│   └── projects.json
├── templates/          # HTML templates
│   ├── homepage.html
│   ├── books.html
│   ├── articles.html
│   ├── courses.html
│   └── projects.html
└── static/            # Static assets
    └── .gitkeep
```

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up OpenAI API key**:
   - Create a `.env` file in the project root
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY="your-openai-api-key-here"
     ```

4. **Run the application**:
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload
   ```

5. **Access the application**:
   - Homepage: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Alternative API docs: http://localhost:8000/redoc

## API Endpoints

- `GET /` - Homepage with text input form
- `POST /` - Process text from the homepage form and navigate based on AI analysis
- `GET /books` - Returns HTML page with books data and pagination
- `GET /articles` - Returns HTML page with articles data and pagination
- `GET /courses` - Returns HTML page with courses data and pagination
- `GET /projects` - Returns HTML page with projects data and pagination

## Data Structure

All data is stored in JSON files in the `data/` directory:

- **books.json**: Book information including title, author, year, genre, and description
- **articles.json**: Article details with title, author, date, category, and summary
- **courses.json**: Course information with instructor, duration, level, and topics
- **projects.json**: Project details with technologies, status, and links

## Customization

### Adding New Data

To add new items to any category, simply edit the corresponding JSON file in the `data/` directory. The application will automatically load the updated data.

### Modifying the Homepage

The homepage template is located at `templates/homepage.html`. You can customize the styling, layout, and functionality by editing this file.

### Adding New Routes

To add new routes, edit `main.py` and add new endpoint functions following the existing pattern.

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **OpenAI API**: AI-powered text analysis for navigation
- **Jinja2**: Template engine for HTML rendering
- **Uvicorn**: ASGI server for running the application
- **HTML/CSS**: Frontend styling with modern design

## AI Navigation

The application uses OpenAI's GPT-3.5-turbo model to analyze user text input and determine navigation intent. The AI can understand requests like:

- "I want to see all the projects" → Navigates to Projects tab
- "Show me the books tab" → Navigates to Books tab
- "Take me to articles" → Navigates to Articles tab
- "I want to browse courses" → Navigates to Courses tab
- "What's the weather like?" → Shows "not supported" message

## Development

The application uses hot reloading when run with `uvicorn main:app --reload`, so changes to the code will automatically restart the server.

## License

This project is open source and available under the MIT License.
