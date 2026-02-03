from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def home(request):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Home - Examen Django</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #1DF2E7;
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }
            .container {
                background: linear-gradient(250deg, #7DB3AF 0%, #FFB6C1 100%);
                border-radius: 10px;
                padding: 30px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                max-width: 800px;
                width: 90%;
                text-align: center;
            }
            h1 {
                color: #333;
                margin-bottom: 20px;
            }
            .info-box {
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
                border-left: 4px solid #007bff;
            }
            .btn {
                display: inline-block;
                padding: 10px 25px;
                margin: 10px;
                background: #007bff;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-weight: bold;
            }
            .btn:hover {
                background: #0056b3;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>VISTA HOME</h1>
            <p>Esta es la pagina principal del examen Django.</p>
            
            <div class="info-box">
                <p><strong>Proyecto:</strong> examen</p>
                <p><strong>App:</strong> parcial1</p>
                <p><strong>Fecha:</strong> """ + datetime.now().strftime("%Y-%m-%d") + """</p>
                <p><strong>Hora:</strong> """ + datetime.now().strftime("%H:%M:%S") + """</p>
            </div>
            
            <div>
                <a href="/" class="btn">Home</a>
                <a href="/about/" class="btn">About</a>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

def about(request):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>About - Examen Django</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #C72E2E;
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }
            .container {
                background: black;
                border-radius: 10px;
                padding: 30px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                max-width: 800px;
                width: 90%;
            }
            h1 {
                color:white;
                text-align: center;
                margin-bottom: 20px;
            }
            .step {
                background: #f8f9fa;
                padding: 15px;
                border-radius: 5px;
                margin: 10px 0;
                border-left: 3px solid #28a745;
            }
            .command {
                background: #333;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-family: monospace;
                margin: 5px 0;
                font-size: 14px;
            }
            .btn {
                display: inline-block;
                padding: 10px 25px;
                margin: 10px;
                background: #28a745;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-weight: bold;
            }
            .btn:hover {
                background: #218838;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>VISTA ABOUT</h1>
            
            <div class="step">
                <h3>Pasos realizados:</h3>
                <div class="command">python -m venv venv</div>
                <div class="command">source venv/bin/activate</div>
                <div class="command">pip install django</div>
                <div class="command">django-admin startproject examen</div>
                <div class="command">python manage.py startapp parcial1</div>
            </div>
            
            <div style="text-align: center; margin-top: 20px;">
                <a href="/" class="btn">Home</a>
                <a href="/about/" class="btn">About</a>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)
