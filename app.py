from fastapi import FastAPI
from fastapi import Request
from fastapi.templating import Jinja2Templates

import requests

app = FastAPI()

templates = Jinja2Templates(directory="templates")

BASE_URL = "https://simple-grocery-store-api.glitch.me"


@app.get("/")
def home(request: Request):

    response = requests.get(
        f"{BASE_URL}/products"
    )

    products = response.json()

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "products": products
        }
    )


@app.get("/product/{product_id}")
def product_details(
    request: Request,
    product_id: int
):

    response = requests.get(
        f"{BASE_URL}/products/{product_id}"
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    product = response.json()

    return templates.TemplateResponse(
        request=request,
        name="product.html",
        context={
            "product": product
        }
    )