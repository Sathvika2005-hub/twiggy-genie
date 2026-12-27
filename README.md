# 🍔 Twiggy Genie
### Order Food from Any AI Assistant, over MCP

Twiggy Genie is an AI-assisted food ordering application that helps users discover restaurants, search dishes, apply food preferences, place simulated orders, and track orders.

## 🚀 Live Demo

- **Frontend:** https://twiggy-genie-1-7wz4.onrender.com
- **Backend API:** https://twiggy-genie-mmsp.onrender.com
- **API Documentation:** https://twiggy-genie-mmsp.onrender.com/docs

## ✨ Features

- Restaurant discovery
- Dish and menu search
- Vegetarian and non-vegetarian filtering
- Jain-friendly food filtering
- Budget-based food search
- Allergy-aware filtering
- Add to cart and checkout
- Simulated order placement
- Order tracking
- MCP tools for restaurant search, dish search, placing orders and tracking orders

## 🛠 Technology Stack

- Python
- FastAPI
- Model Context Protocol (MCP)
- SQLite
- SQLAlchemy
- HTML
- CSS
- JavaScript

## 🏗 Project Structure

- backend/ – FastAPI backend and MCP server
- frontend/ – Food ordering web application
- data/ – Restaurant, dish and intent datasets
- tests/ – Evaluation test scripts

## 🔌 MCP Tools

1. search_restaurants
2. search_dishes
3. place_order
4. track_order

Order placement requires user confirmation.

## 🧪 Evaluation Results

| Metric | Result |
|---|---:|
| Total Tests | 25 |
| Passed | 25 |
| Failed | 0 |
| Success Rate | 100% |

These results are from local intent evaluation tests.

## ✅ Live Testing

The following features were tested on the deployed website:

- Restaurant loading
- Menu loading
- Add to Cart
- Checkout
- Order Tracking
- Vegetarian food search
- Budget-based food search

## 🔒 Safety and Limitations

- Food preference and allergy filtering are implemented.
- Budget restrictions are checked.
- Orders are simulated; no real payments are processed.
- The current frontend chat uses rule-based filtering, not a connected generative AI model.
- MCP tools were tested locally using MCP Inspector.
- Hosted MCP connectivity and authentication are not yet verified.

## ▶ Run Locally

Install dependencies:

pip install fastapi uvicorn sqlalchemy "mcp[cli]"

Start backend:

uvicorn backend.app.main:app --reload

Open:

http://127.0.0.1:8000/docs

## 🔮 Future Improvements

- Generative AI integration
- User authentication
- Previous order preference memory
- Streaming chat responses
- Voice ordering
