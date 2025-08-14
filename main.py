from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json
import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

app = FastAPI(title="Agentic Web Navigator", version="1.0.0")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Data directory
DATA_DIR = Path("data")

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def load_json_data(filename: str):
    """Load data from JSON file"""
    file_path = DATA_DIR / filename
    if file_path.exists():
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Unified tab rendering configuration and helper
ITEMS_PER_PAGE = 5

TAB_CONFIG = {
    "books": {"template": "books.html", "data_file": "books.json", "context_key": "books"},
    "articles": {"template": "articles.html", "data_file": "articles.json", "context_key": "articles"},
    "courses": {"template": "courses.html", "data_file": "courses.json", "context_key": "courses"},
    "projects": {"template": "projects.html", "data_file": "projects.json", "context_key": "projects"},
}

def render_tab_page(request: Request, tab_key: str, page: int):
    config = TAB_CONFIG[tab_key]
    data_items = load_json_data(config["data_file"]) or []
    total_pages = (len(data_items) + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE or 1
    page = max(1, min(page, total_pages))
    start_idx = (page - 1) * ITEMS_PER_PAGE
    end_idx = start_idx + ITEMS_PER_PAGE
    current_items = data_items[start_idx:end_idx]

    context = {
        "request": request,
        "current_page": page,
        "total_pages": total_pages,
        "has_prev": page > 1,
        "has_next": page < total_pages,
        config["context_key"]: current_items,
    }
    return templates.TemplateResponse(config["template"], context)

def analyze_user_intent(text: str) -> dict:
    """Analyze user text to determine navigation intent using OpenAI"""
    try:
        # Check if API key is configured
        if not os.getenv("OPENAI_API_KEY"):
            return {"error": "OpenAI API key not configured. Please add your API key to the .env file."}
        
        # Define the system prompt for navigation
        system_prompt = """You are a web navigator assistant. Your job is to analyze user requests and determine if they want to navigate to one of these specific tabs:
        - books
        - articles  
        - courses
        - projects
        
        If the user wants to see any of these tabs, respond with the exact tab name (books, articles, courses, or projects).
        If the request is unrelated to these tabs, respond with "not_supported".
        
        Examples:
        - "I want to see all the projects" -> "projects"
        - "Show me the books tab" -> "books"
        - "Take me to articles" -> "articles"
        - "I want to browse courses" -> "courses"
        - "What's the weather like?" -> "not_supported"
        - "Tell me a joke" -> "not_supported"
        
        Respond with only the tab name or "not_supported", nothing else."""
        
        # Make API call to OpenAI
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            max_tokens=10,
            temperature=0
        )
        
        # Extract the response
        intent = response.choices[0].message.content.strip().lower()
        
        # Validate the response
        valid_tabs = ["books", "articles", "courses", "projects", "not_supported"]
        if intent in valid_tabs:
            return {"intent": intent}
        else:
            return {"intent": "not_supported"}
            
    except Exception as e:
        return {"error": f"Error analyzing intent: {str(e)}"}

@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    """Homepage with text box"""
    return templates.TemplateResponse("homepage.html", {"request": request})

@app.post("/", response_class=HTMLResponse)
async def process_text(request: Request, text: str = Form(...)):
    """Process text from the homepage text box and analyze intent"""
    # Analyze user intent using OpenAI
    intent_result = analyze_user_intent(text)
    
    # Check if there was an error
    if "error" in intent_result:
        return templates.TemplateResponse("homepage.html", {
            "request": request, 
            "submitted_text": text,
            "message": intent_result["error"]
        })
    
    intent = intent_result["intent"]
    
    # If intent is to navigate to a tab, redirect
    if intent in ["books", "articles", "courses", "projects"]:
        return RedirectResponse(url=f"/{intent}", status_code=303)
    
    # If not supported, show message
    elif intent == "not_supported":
        return templates.TemplateResponse("homepage.html", {
            "request": request, 
            "submitted_text": text,
            "message": "Sorry, I can only help you navigate to Books, Articles, Courses, or Projects tabs. Please try asking to see one of these sections."
        })
    
    # Fallback
    else:
        return templates.TemplateResponse("homepage.html", {
            "request": request, 
            "submitted_text": text,
            "message": "I couldn't understand your request. Please try asking to see Books, Articles, Courses, or Projects."
        })

@app.get("/books", response_class=HTMLResponse)
async def get_books(request: Request, page: int = 1):
    """Books page with pagination (unified)"""
    return render_tab_page(request, "books", page)

@app.get("/articles", response_class=HTMLResponse)
async def get_articles(request: Request, page: int = 1):
    """Articles page with pagination (unified)"""
    return render_tab_page(request, "articles", page)

@app.get("/courses", response_class=HTMLResponse)
async def get_courses(request: Request, page: int = 1):
    """Courses page with pagination (unified)"""
    return render_tab_page(request, "courses", page)

@app.get("/projects", response_class=HTMLResponse)
async def get_projects(request: Request, page: int = 1):
    """Projects page with pagination (unified)"""
    return render_tab_page(request, "projects", page)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
