# Twiggy Genie – Architecture

## 1. System Overview

Twiggy Genie is a food ordering application built with FastAPI, Python, MCP, SQLite, HTML, CSS and JavaScript.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Frontend - HTML CSS JavaScript]
    B --> C[FastAPI Backend]
    C --> D[Restaurant JSON Dataset]
    C --> E[Dish JSON Dataset]
    C --> F[SQLite Database]
    G[MCP Client] --> H[Twiggy Genie MCP Server]
    H --> C
    C --> I[Order Management]
    I --> F
```

## 3. Data Model

### Restaurant
- id
- name
- Restaurant information is stored in restaurants.json.

### Dish
- id
- restaurant_id
- name
- veg_type
- jain_friendly
- spice_level
- allergens
- price
- prep_minutes
- rating

Dish information is stored in dishes.json.

### Order
- id
- order_id
- items
- total
- status

Orders are stored in the SQLite database.

## 4. Backend API Endpoints

| Method | Endpoint |
|---|---|
| GET | / |
| GET | /health |
| GET | /restaurants |
| GET | /dishes |
| GET | /intents |
| GET | /mcp/search-restaurants |
| GET | /mcp/search-dishes |
| GET | /mcp/track-order/{order_id} |
| POST | /mcp/place-order |
| POST | /orders |
| GET | /orders/{order_id} |

## 5. MCP Tool Names

1. search_restaurants
2. search_dishes
3. place_order
4. track_order

Order placement requires user confirmation.

## 6. Safety

- Vegetarian and Jain food filtering.
- Allergy-aware dish filtering.
- Budget validation.
- Simulated orders without real payments.

## 7. Evaluation

- Total test cases: 25
- Passed: 25
- Failed: 0
- Success rate: 100%

Evaluation results are from local intent-filter tests.

## 8. Technology Stack

- Python
- FastAPI
- Model Context Protocol (MCP)
- SQLite
- SQLAlchemy
- HTML, CSS and JavaScript
-
