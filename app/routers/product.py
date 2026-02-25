from fastapi import APIRouter, Depends, HTTPException, Query
from app.schemas.product import ProductCreate
from app.Auth.dependencies import (
    get_current_user_optional,
    get_product_service,
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/createProduct")
def create_product(
    data: ProductCreate,
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    return service.createProduct(data, user)


@router.get("/Getproduct")
def get_products(
    status: int | None = Query(None),
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    return service.get_products(user, status)


@router.post("/{product_id}/approve")
def approve_product(
    product_id: int,
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    product = service.approve(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@router.post("/{product_id}/reject")
def reject_product(
    product_id: int,
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    product = service.reject(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@router.put("/{product_id}")
def update_product(
    product_id: int,
    data: ProductCreate,
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    product = service.update(product_id, data)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    user = Depends(get_current_user_optional),
    service = Depends(get_product_service),
):
    if not user or user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")

    ok = service.delete(product_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Product not found")

    return {"message": "Product deleted"}
