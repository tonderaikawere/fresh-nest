import os
import random
from app import app, db
from models import Category, Product, User
from extensions import bcrypt

def seed_food_market():
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()

        print("Seeding Fresh Nest Food Market with Image Mapping...")

        # Create Categories
        categories_data = [
            "Fresh Produce", "Artisan Bakery", "Farm-Fresh Dairy", "Premium Meats",
            "Pantry Essentials", "Organic Beverages", "Deli & Prepared", "Snacks & Treats",
            "Fine Cheeses", "Pantry Staples"
        ]
        
        categories = {}
        for cat_name in categories_data:
            cat = Category(name=cat_name)
            db.session.add(cat)
            categories[cat_name] = cat
        
        db.session.commit()

        # Specific Image Mapping
        image_map = {
            "Organic Kale": "organic_kale.png",
            "Heirloom Tomatoes": "heirloom_tomatoes.png",
            "Pink Lady Apples": "pink_lady_apples.png",
            "Hass Avocados": "hass_avocados.png",
            "Organic Carrots": "organic_carrots.png",
            "Vine-Ripened Grapes": "vine_ripened_grapes.png",
            "Wild Mushrooms": "wild_mushrooms.png",
            "Baby Spinach": "baby_spinach.png",
            "Fresh Basil": "fresh_basil.png",
            "Brussels Sprouts": "brussels_sprouts.png",
            "Sweet Potatoes": "sweet_potatoes.png",
            "Golden Beets": "golden_beets.png",
            "Sourdough Loaf": "sourdough_loaf.png",
            "Butter Croissants": "butter_croissants.png",
            "Rosemary Focaccia": "rosemary_focaccia.png",
            "Whole Grain Batard": "whole_grain_batard.png",
            "Cinnamon Swill Bun": "cinnamon_roll.png"
        }

        # Food item generation data
        food_pool = {
            "Fresh Produce": [
                "Organic Kale", "Heirloom Tomatoes", "Pink Lady Apples", "Hass Avocados", 
                "Organic Carrots", "Vine-Ripened Grapes", "Wild Mushrooms", "Baby Spinach",
                "Fresh Basil", "Brussels Sprouts", "Sweet Potatoes", "Golden Beets"
            ],
            "Artisan Bakery": [
                "Sourdough Loaf", "Butter Croissants", "Rosemary Focaccia", "Whole Grain Batard",
                "Cinnamon Swill Bun", "Bagels (4-pack)", "Olive Ciabatta", "Brioche Buns"
            ],
            "Farm-Fresh Dairy": [
                "Grass-Fed Milk", "Greek Yogurt", "Cultured Butter", "Heavy Cream",
                "Organic Eggs", "Almond Milk", "Goat Milk", "Cottage Cheese"
            ],
            "Premium Meats": [
                "Ribeye Steak", "Free-Range Chicken", "Wagyu Beef Burger", "Lamb Chops",
                "Smoked Bacon", "Italian Sausages", "Pork Loin", "Ground Turkey"
            ],
            "Pantry Essentials": [
                "Extra Virgin Olive Oil", "Balsamic Vinegar", "Sea Salt", "Maple Syrup",
                "Wildflower Honey", "Dijon Mustard", "Organic Quinoa", "Lentils"
            ],
            "Organic Beverages": [
                "Cold Brew Coffee", "Matcha Powder", "Sparkling Water", "Kombucha",
                "Pomegranate Juice", "Green Tea", "Oat Milk Latte", "Heritage Apple Cider"
            ],
            "Deli & Prepared": [
                "Roasted Beet Salad", "Hummus Trio", "Quiche Lorraine", "Turkey Club Wrap",
                "Lentil Soup", "Stuffed Vine Leaves", "Chicken Salad", "Olive Tapenade"
            ],
            "Snacks & Treats": [
                "Dark Chocolate Sea Saltbar", "Roasted Almonds", "Dried Mango", "Rice Crackers",
                "Truffle Popcorn", "Granola Clusters", "Pretzel Sticks", "Fruit Leathers"
            ],
            "Fine Cheeses": [
                "Aged Cheddar", "Triple Cream Brie", "Manchego", "Gorgonzola Dolce",
                "Smoked Gouda", "Burrata", "Parmigiano-Reggiano", "Feta in Brine"
            ],
            "Pantry Staples": [
                "Basmati Rice", "Fusilli Pasta", "Red Wine Vinegar", "Soy Sauce",
                "Peanut Butter", "Fruit Preserves", "Old Fashioned Oats", "Canned Chickpeas"
            ]
        }

        # Generate 100 products
        all_products = []
        for cat_name, items in food_pool.items():
            category = categories[cat_name]
            for item_base in items:
                variations = ["Large", "Small", "Regular", "Family Pack", "Artisanal", "Hand-crafted", "Original"]
                num_variations = 10 if len(items) >= 10 else 12
                
                for i in range(num_variations // len(items) + 1):
                    if len(all_products) >= 100:
                        break
                        
                    name = f"{random.choice(variations)} {item_base}" if i > 0 else item_base
                    if any(p.name == name for p in all_products):
                        name = f"{name} ({random.randint(1, 100)})"

                    desc = f"Premium {name.lower()} sourced from our curated selection of local farm partners. Fresh, organic, and delivered with care."
                    price = round(random.uniform(3.50, 45.00), 2)
                    stock = random.randint(10, 50)
                    
                    # Image Mapping Logic
                    # If we have a specific image for the base item, use it. 
                    # Otherwise, use a category placeholder or the first available image in that category.
                    image_file = image_map.get(item_base, "product.jpg")
                    
                    product = Product(
                        name=name,
                        description=desc,
                        price=price,
                        stock=stock,
                        image_file=image_file,
                        category_id=category.id
                    )
                    all_products.append(product)
                    db.session.add(product)

        # Create a test user
        user = User(
            username='tonde',
            email='tonde@freshnest.com',
            password=bcrypt.generate_password_hash('password123').decode('utf-8')
        )
        db.session.add(user)
        
        db.session.commit()
        print(f"Success! Seeded {len(all_products)} products with {len(image_map)} unique images.")

if __name__ == "__main__":
    seed_food_market()
