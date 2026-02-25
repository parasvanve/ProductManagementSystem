from fastapi import HTTPException
from app.models.product import Product

class ProductService:

    def __init__(self, product_repo):
        self._repo = product_repo

    def createProduct(self, data, user):
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")

        product = Product(
            name=data.name,
            price=data.price,
            created_by=user.id,
            status=1
        )
        return self._repo.create(product)

    def get_products(self, user, status):
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")

        if user.role == "admin":
            return self._repo.get_all(status)

        return self._repo.get_published()

    def approve(self, product_id):
        product = self._repo.get_by_id(product_id)
        if not product:
            return None
        product.status = 2
        self._repo.db.commit()
        self._repo.db.refresh(product)
        return product

    def reject(self, product_id):
        product = self._repo.get_by_id(product_id)
        if not product:
            return None
        product.status = 0
        self._repo.db.commit()
        self._repo.db.refresh(product)
        return product

    def update(self, product_id, data):
        product = self._repo.get_by_id(product_id)
        if not product:
            return None
        product.name = data.name
        product.price = data.price
        self._repo.db.commit()
        self._repo.db.refresh(product)
        return product

    def delete(self, product_id):
        product = self._repo.get_by_id(product_id)
        if not product:
            return None
        self._repo.delete(product)
        return True
