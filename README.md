Twiggy Genie 🍔

Order Food from Any AI Assistant, over MCP

Twiggy Genie is an AI-assisted food ordering application built using Python, FastAPI, MCP, SQLite, HTML, CSS and JavaScript.

Features

- Restaurant and dish discovery
- Vegetarian and non-vegetarian filters
- Jain food filtering
- Budget-based food search
- Allergy-aware filtering
- Add to cart and checkout
- Simulated order placement
- Order tracking
- MCP tools for restaurant search, dish search, order placement and tracking
- SQLite database for storing orders
- 25 sample intent evaluation tests

Technology Stack

- Python 3.13
- FastAPI
- MCP Python SDK
- SQLite
- SQLAlchemy
- HTML, CSS and JavaScript

Run the Backend

Install dependencies:

pip install fastapi uvicorn sqlalchemy "mcp[cli]"

Start the backend:

uvicorn backend.app.main:app --reload

Open:
http://127.0.0.1:8000

API documentation:
http://127.0.0.1:8000/docs

MCP Tools

1. search_restaurants
2. search_dishes
3. place_order
4. track_order

Orders require confirmation before placement.

Evaluation

Metric| Result
Total Tests| 25
Passed| 25
Failed| 0
Success Rate| 100%

These results represent local intent-filter evaluation checks.

Safety and Limitations

- Food preferences and allergy filters are included.
- Budget validation is implemented.
- Orders are simulated; no real payments are processed.
- The current chat uses rule-based filtering, not a connected generative AI model.
- Authentication and production deployment are not yet implemented.

Future Improvements

- Generative AI integration
- User authentication
- Previous order preference memory
- Streaming chat responses
- Voice ordering
- Production deployment
