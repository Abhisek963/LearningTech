from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

@app.get('/')

def hello():
    return "hello"

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="high budget laptop", price=899, quantity=50),
    Product(id=3, name="tablet", description="mid range tablet", price=299, quantity=30),
    Product(id=4, name="smartwatch", description="fitness smartwatch", price=149, quantity=75),
    Product(id=5, name="headphones", description="noise cancelling headphones", price=199, quantity=40),
]


def get_db():
    db = session()
    try:
        yield db
    finally:    
        db.close()

def init_db():
    db = session()
    try:
        count = db.query(database_models.Product).count()
        if count == 0:
            for product in products:
                db.add(database_models.Product(**product.model_dump()))
        db.commit()
    finally:
        db.close()
init_db()        

# for fetching the products
@app.get('/products')
def getproducts(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

# for fetching the products by id
@app.get('/products/{id}')
def getProductByID(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
            return db_product
    return "product not found"

# for adding the products
@app.post('/products')
def addProduct(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

    
# for updating products by id
@app.put('/products/{id}')
def updateFunction(id: int, product: Product, db: Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        if db_product:
            db_product.name = product.name
            db_product.description = product.description
            db_product.price = product.price
            db_product.quantity = product.quantity
            db.commit()
            return "Updated Sucessfully"
        else:
            return "Not Found"    
    


# for deleting the prduct
@app.delete('/products/{id}')
def deleteProduct(id: int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        
    else:
        return "Product Not found"    
    