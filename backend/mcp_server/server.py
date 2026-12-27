from mcp.server.fastmcp import FastMCP
import json
import urllib.request
import urllib.error

mcp = FastMCP("Twiggy Genie")

API_URL = "http://127.0.0.1:8000"


def api_get(endpoint):
    url = API_URL + endpoint

    try:
        with urllib.request.urlopen(url) as response:
            return json.loads(response.read().decode())
    except Exception as error:
        return {"error": str(error)}


def api_post(endpoint, data):
    url = API_URL + endpoint
    payload = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            return json.loads(response.read().decode())
    except Exception as error:
        return {"error": str(error)}


@mcp.tool()
def search_restaurants():
    """Get all available restaurants."""
    return api_get("/restaurants")


@mcp.tool()
def search_dishes(restaurant_id: str = ""):
    """Search dishes, optionally by restaurant ID."""
    dishes = api_get("/dishes")

    if isinstance(dishes, dict):
        return dishes

    if restaurant_id:
        dishes = [
            dish for dish in dishes
            if dish.get("restaurant_id") == restaurant_id
        ]

    return dishes


@mcp.tool()
def place_order(
    items: list,
    total: float,
    confirmation: bool = False,
    budget: float = None,
    vegetarian: bool = False,
    jain: bool = False,
    allergies: list = None
):
    """Place an order after user confirmation and enforce food restrictions."""

    if not confirmation:
        return {
            "message": "Please confirm before placing the order.",
            "requires_confirmation": True
        }

    if not items:
        return {"error": "Cart is empty"}

    return api_post(
        "/orders",
        {
            "items": items,
            "total": total,
            "budget": budget,
            "vegetarian": vegetarian,
            "jain": jain,
            "allergies": allergies or []
        }
    )


@mcp.tool()
def track_order(order_id: str):
    """Track an existing order using its order ID."""
    return api_get("/orders/" + order_id)


if __name__ == "__main__":
    mcp.run()