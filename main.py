from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request},
    )


@app.post("/submit-feedback", response_class=HTMLResponse)
def submit_feedback(
    name: str = Form(...),
    email: str = Form(...),
    department: str = Form(...),
    rating: int = Form(...),
    feedback: str = Form(...)
):

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Feedback Submitted</title>

        <style>

        body{{
            font-family:Arial;
            background:#f4f8fb;
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }}

        .card{{
            width:450px;
            background:white;
            padding:30px;
            border-radius:15px;
            box-shadow:0 10px 30px rgba(0,0,0,.2);
        }}

        h2{{
            color:green;
            text-align:center;
        }}

        p{{
            font-size:18px;
            margin:10px 0;
        }}

        a{{
            display:block;
            margin-top:25px;
            text-align:center;
            background:#0093E9;
            color:white;
            padding:12px;
            border-radius:8px;
            text-decoration:none;
        }}

        </style>

    </head>

    <body>

        <div class="card">

            <h2>✅ Feedback Submitted Successfully</h2>

            <p><b>Name:</b> {name}</p>

            <p><b>Email:</b> {email}</p>

            <p><b>Department:</b> {department}</p>

            <p><b>Rating:</b> {rating}/5</p>

            <p><b>Feedback:</b> {feedback}</p>

            <a href="/">Back to Feedback Form</a>

        </div>

    </body>
    </html>
    """