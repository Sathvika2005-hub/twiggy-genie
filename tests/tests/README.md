# Twiggy Genie 🍔
### Order Food from Any AI Assistant, over MCP

Twiggy Genie is an AI-assisted food ordering project built using Python, FastAPI, MCP (Model Context Protocol), SQLite, HTML, CSS and JavaScript.

Users can explore restaurants, search dishes, filter food based on preferences, add items to cart, place simulated orders and track order status.

## Features

- Restaurant and dish discovery
- Vegetarian, non-vegetarian and Jain food filters
- Budget-based dish filtering
- Allergy-aware dish filtering
- Add to cart and checkout
- Simulated order placement
- Order tracking
- MCP tools for restaurant search, dish search, order placement and tracking
- SQLite database for storing orders
- Evaluation of 25 sample food-ordering intents

## Technology Stack

- Python 3.13
- FastAPI
- MCP Python SDK
- SQLite
- SQLAlchemy
- HTML
- CSS
- JavaScript

## Project Structure

```text
twiggy-genie/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── database.py
│   ├── mcp_server/
│   │   └── server.py
│   └── mcp_bridge.py
├── frontend/
│   └── index.html
├── data/
│   ├── dishes.json
│   ├── restaurants.json
│   └── intents.json
├── tests/
│   └── tests/
│       └── evaluate.py
├── twiggy.db
└── README.md
```

## Installation

Install the required packages:

```bash
pip install fastapi uvicorn sqlalchemy "mcp[cli]"
```

## Run the Backend

Open a terminal in the project folder and run:

```bash
uvicorn backend.app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## MCP Tools

The project provides these MCP tools:

1. search_restaurants
2. search_dishes
3. place_order
4. track_order

Orders require confirmation before placement.

## Run the Evaluation

```bash
python tests/tests/evaluate.py
```

### Evaluation Results

| Metric | Result |
|---|---:|
| Total Tests | 25 |
| Passed | 25 |
| Failed | 0 |
| Success Rate | 100% |

These results represent the 25 local intent-filter evaluation checks.

## Safety and Limitations

- Food preferences and allergy filters are included.
- Budget restrictions are checked during order validation.
- Orders are simulated; no real payments or restaurant orders are processed.
- This version uses rule-based JavaScript filtering and does not yet include a connected generative AI model.
- Authentication and production deployment are not yet implemented.

## Future Improvements

- Generative AI integration
- User authentication
- Previous order preference memory
- Streaming chat responses
- Voice-based food ordering
- Production deployment

## Project Goal

To demonstrate how food ordering workflows can be exposed through MCP tools and accessed by AI assistants using structured interfaces.