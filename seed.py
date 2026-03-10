import os
import sys

# Ensure current directory is in path for imports
sys.path.append(os.getcwd())

from app import app, db
from models import User, Category, Product

def init_db():
    with app.app_context():
        # Create database and tables
        db.create_all()
        
        # Check if sample data already exists
        if Category.query.first():
            print("Database already initialized.")
            return

        # Create Categories
        tech = Category(name="Technology")
        lifestyle = Category(name="Lifestyle")
        apparel = Category(name="Apparel")
        smarthome = Category(name="Smart Home")
        audio = Category(name="Audio")
        wearables = Category(name="Wearables")
        
        db.session.add_all([tech, lifestyle, apparel, smarthome, audio, wearables])
        db.session.commit()

        # Create Products
        p1 = Product(
            name="Nova Pro Headphones",
            description="High-fidelity audio with active noise cancellation and glass-finish design.",
            price=299.99,
            stock=15,
            image_file="nova_pro_headphones.png",
            category_id=audio.id
        )
        p2 = Product(
            name="Zen Desk Lamp",
            description="Minimalist smart lamp with dynamic color temperature control.",
            price=89.00,
            stock=30,
            image_file="zen_desk_lamp.png",
            category_id=smarthome.id
        )
        p3 = Product(
            name="Solar One Watch",
            description="Sustainable solar-powered timepiece with sapphire crystal glass.",
            price=450.00,
            stock=10,
            image_file="solar_one_watch.png",
            category_id=wearables.id
        )
        p4 = Product(
            name="Aero Stealth Hoodie",
            description="Performance fabric with hidden pockets and sleek aesthetic.",
            price=120.00,
            stock=50,
            image_file="aero_stealth_hoodie.png",
            category_id=apparel.id
        )
        p5 = Product(
            name="Aura Smart Speaker",
            description="Sleek, minimalist smart speaker with wovne fabric texture and premium sound.",
            price=199.00,
            stock=25,
            image_file="aura_smart_speaker.png",
            category_id=smarthome.id
        )
        p6 = Product(
            name="Vector Smart Glasses",
            description="Futuristic smart glasses with augmented reality display.",
            price=899.00,
            stock=5,
            image_file="vector_smart_glasses.png",
            category_id=wearables.id
        )
        p7 = Product(
            name="Glide Gaming Mouse",
            description="Pro-grade ergonomic gaming mouse with infinite customization.",
            price=79.99,
            stock=40,
            image_file="glide_gaming_mouse.png",
            category_id=tech.id
        )
        p8 = Product(
            name="Pulse Fitness Tracker",
            description="Track your vitals with medical-grade precision in style.",
            price=149.00,
            stock=60,
            image_file="pulse_fitness_tracker.png",
            category_id=wearables.id
        )

        db.session.add_all([p1, p2, p3, p4, p5, p6, p7, p8])
        db.session.commit()
        print("Database initialized with sample data.")

if __name__ == "__main__":
    init_db()
