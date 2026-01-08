from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/home")
def get_home(request: Request):
    response = {
        "name": "Abubakar",
        "truth": True,
        "items": [1, 2, 3, 4, 5],
        "students": [
            {"name": "Tai", "score": 85},
            {"name": "John", "score": 42},
            {"name": "Sade", "score": 90},
            {"name": "Kemi", "score": 49},
        ],
        "messages": [
            {"role": "user", "text": "Hi, who are you?"},
            {"role": "ai", "text": "I am a virtual assistant."},
            {"role": "user", "text": "Can you help me with Python?"},
            {"role": "system", "text": "Error: Connection lost."},  # Tricky edge case!
        ],
        "week_plan": [
            {
                "day": "Monday",
                "tasks": [
                    {"title": "Math Class", "priority": "high"},
                    {"title": "Lunch", "priority": "low"},
                ],
            },
            {
                "day": "Tuesday",
                "tasks": [
                    {"title": "Project Meeting", "priority": "high"},
                    {"title": "Gym", "priority": "medium"},
                ],
            },
            {
                "day": "Wednesday",
                "tasks": [],  # No tasks today
            },
        ],
        "inventory": [
            {"name": "Laptop", "price": 1000, "stock": 5, "on_sale": False},
            {
                "name": "Mouse",
                "price": 20,
                "stock": 0,
                "on_sale": False,
            },  # Out of stock
            {"name": "Monitor", "price": 200, "stock": 10, "on_sale": True},  # On Sale
        ],
    }
    return templates.TemplateResponse(request, "home.html", response)


@app.get("/templates")
def template_inheritance(request: Request):
    return templates.TemplateResponse(request, "template_two.html")


@app.get("/op")
def template_op(request: Request):
    return templates.TemplateResponse(request, "template_three.html")
