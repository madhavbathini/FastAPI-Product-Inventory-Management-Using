from fastapi import Depends, FastAPI
import database_models
from models import Product
from database_config import session, engine
from  sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind= engine)

# Root endpoint: returns a welcome message
@app.get("/")
def greet():
    return "welcome to my inventory management system"

products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=1200.00, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=800.00, quantity=20),
    Product(id=3, name="Tablet", description="A portable tablet", price=500.00, quantity=15),
    Product(id=4, name="Headphones", description="Noise-cancelling headphones", price=150.00, quantity=30),
    Product(id=5, name="Smartwatch", description="A smartwatch with fitness tracking", price=200.00, quantity=25)
]


# Dependency: opens a database session for each request and closes it afterwards
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

# Initialize the database with initial products if the products table is empty
def init_db():
    db = session()
    try:
        # Check if the products table is empty
        if not db.query(database_models.Product).first():
            # If empty, add the initial products to the database
            for product in products:
                db_product = database_models.Product(
                    id=product.id,
                    name=product.name,
                    description=product.description,
                    price=product.price,
                    quantity=product.quantity
                )
                db.add(db_product)
            db.commit()
    finally:
        db.close()

init_db()

#Get method
# Returns all products from the database
@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

#Get method
# Returns the single product whose id matches the {id} in the URL
@app.get("/products/{id}")
def get_productBy_Id(id :int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product       
    return "Product not found"

#Post Method
# Adds a new product to the database
@app.post("/products")
def add_product(product:Product, db:Session = Depends(get_db)):
    db_product = database_models.Product(
        id=product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )
    db.add(db_product)
    db.commit()
    return product

#Put method
# Updates the product whose id matches the {id} in the URL
@app.put("/products/{id}")
def update_product(id:int, updated_product:Product, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.description = updated_product.description
        db_product.price = updated_product.price
        db_product.quantity = updated_product.quantity
        db.commit()
        return "product updated successfully"
    return "Product not found" 


#Delete Method
# Deletes the product whose id matches the {id} in the URL
@app.delete("/products/{id}")
def delete_product(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted successfully"   
    return "Product not found"