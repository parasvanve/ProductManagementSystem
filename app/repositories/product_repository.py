from app.models.product import Product

class ProductRepository:

    def __init__(self, db):
        self.db = db

    def create(self, product: Product):
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_all(self, status=None):
        q = self.db.query(Product)
        if status is not None:
            q = q.filter(Product.status == status)
        return q.all()

    def get_published(self):
        return self.db.query(Product).filter(Product.status == 2).all()

    def get_by_id(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()

    def delete(self, product: Product):
        self.db.delete(product)
        self.db.commit()
