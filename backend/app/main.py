from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import json

from backend.app.database import SessionLocal, Order
from backend.mcp_bridge import call_mcp_tool

app = FastAPI(title="Twiggy Genie API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Genie!",
        "status": "Backend is running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/restaurants")
def get_restaurants():
    return load_json("restaurants.json")


@app.get("/dishes")
def get_dishes():
    return load_json("dishes.json")


@app.get("/intents")
def get_intents():
    return load_json("intents.json")


# MCP INTEGRATION

@app.get("/mcp/search-restaurants")
async def mcp_search_restaurants():
    try:
        return await call_mcp_tool("search_restaurants")
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"MCP restaurant search failed: {str(error)}"
        )


@app.get("/mcp/search-dishes")
async def mcp_search_dishes(restaurant_id: str = ""):
    try:
        return await call_mcp_tool(
            "search_dishes",
            {"restaurant_id": restaurant_id}
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"MCP dish search failed: {str(error)}"
        )


@app.get("/mcp/track-order/{order_id}")
async def mcp_track_order(order_id: str):
    try:
        return await call_mcp_tool(
            "track_order",
            {"order_id": order_id}
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"MCP order tracking failed: {str(error)}"
        )


@app.post("/mcp/place-order")
async def mcp_place_order(order_data: dict):
    try:
        return await call_mcp_tool(
            "place_order",
            {
                "items": order_data.get("items", []),
                "total": order_data.get("total", 0),
                "confirmation": order_data.get("confirmation", False),
                "budget": order_data.get("budget"),
                "vegetarian": order_data.get("vegetarian", False),
                "jain": order_data.get("jain", False),
                "allergies": order_data.get("allergies", [])
            }
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"MCP order placement failed: {str(error)}"
        )


# ORDER VALIDATION

def validate_order(
    items,
    budget=None,
    vegetarian=False,
    jain=False,
    allergies=None
):
    dishes = load_json("dishes.json")
    allergies = allergies or []
    errors = []

    for item in items:
        dish = next(
            (d for d in dishes if d.get("id") == item.get("id")),
            None
        )

        if not dish:
            errors.append("Invalid dish selected.")
            continue

        if vegetarian and dish.get("veg_type") != "veg":
            errors.append(dish["name"] + " is not vegetarian.")

        if jain and not dish.get("jain_friendly", False):
            errors.append(dish["name"] + " is not Jain-friendly.")

        dish_allergens = [
            str(a).lower() for a in dish.get("allergens", [])
        ]

        for allergy in allergies:
            if str(allergy).lower() in dish_allergens:
                errors.append(
                    dish["name"] + " contains " + str(allergy)
                )

    total = sum(float(item.get("price", 0)) for item in items)

    if budget is not None and total > budget:
        errors.append("Order exceeds your budget.")

    return errors


# NORMAL CHECKOUT

@app.post("/orders")
def create_order(order_data: dict):
    db = SessionLocal()

    try:
        items = order_data.get("items", [])

        if not items:
            return {"error": "Cart is empty"}

        errors = validate_order(
            items=items,
            budget=order_data.get("budget"),
            vegetarian=order_data.get("vegetarian", False),
            jain=order_data.get("jain", False),
            allergies=order_data.get("allergies", [])
        )

        if errors:
            return {"error": errors}

        last_order = db.query(Order).order_by(
            Order.id.desc()
        ).first()

        next_number = last_order.id + 1 if last_order else 1

        order = Order(
            order_id=f"TWG{next_number:04d}",
            items=json.dumps(items),
            total=order_data.get("total", 0),
            status="Order Confirmed"
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        return {
            "order_id": order.order_id,
            "items": json.loads(order.items),
            "total": order.total,
            "status": order.status
        }

    finally:
        db.close()


@app.get("/orders/{order_id}")
def track_order(order_id: str):
    db = SessionLocal()

    try:
        order = db.query(Order).filter(
            Order.order_id == order_id
        ).first()

        if not order:
            return {"error": "Order not found"}

        return {
            "order_id": order.order_id,
            "items": json.loads(order.items),
            "total": order.total,
            "status": order.status
        }

    finally:
        db.close()