from fastapi import FastAPI
from database import Base, engine
import models.category
import models.product  # ضفته عشان الجدول يتعمل
from routes import categories, product  # شيلنا app. من قدامها

app = FastAPI()

# 📌 إنشاء الجداول في الداتابيز
Base.metadata.create_all(bind=engine)

# 📌 ربط الـ routes (مرة واحدة بس)
app.include_router(categories.router)
app.include_router(product.router)