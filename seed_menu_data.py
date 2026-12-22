import os
import sys
import django
from decimal import Decimal

# Setup django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.dining.models import MenuCategory, MenuItem

# Verified category icon and order mappings
# Age-restricted categories like cigarettes and hookah are excluded per requirements
CATEGORY_METADATA = [
    {"name": "Hot Drinks", "slug": "hot-drinks", "icon": "local_cafe", "order": 1, "desc": "Freshly brewed teas, artisan coffees, and warm herbal infusions."},
    {"name": "Cold Drinks", "slug": "cold-drinks", "icon": "local_bar", "order": 2, "desc": "Chilled sodas, fresh juices, thick shakes, and mocktails."},
    {"name": "Salad", "slug": "salad", "icon": "nutrition", "order": 3, "desc": "Crisp green garden salads and seasoned fruit selections."},
    {"name": "Veg Items", "slug": "veg-items", "icon": "eco", "order": 4, "desc": "Appetizing vegetarian starters, pakodas, and spicy chili bites."},
    {"name": "Soup", "slug": "soup", "icon": "soup_kitchen", "order": 5, "desc": "Hearty and comforting broths simmered with fresh herbs."},
    {"name": "Chicken", "slug": "chicken", "icon": "skillet", "order": 6, "desc": "Signature chicken wings, slow-roasted sekuwa, and crispy dry fries."},
    {"name": "Momo", "slug": "momo", "icon": "bakery_dining", "order": 7, "desc": "Handcrafted steamed, fried, kothey, jhol, and chilly momos."},
    {"name": "Noodles", "slug": "noodles", "icon": "ramen_dining", "order": 8, "desc": "Wok-tossed noodles with fresh market vegetables and savory meats."},
    {"name": "Fried Rice", "slug": "fried-rice", "icon": "rice_bowl", "order": 9, "desc": "Fragrant wok-fried rice prepared with aromatic seasonings."},
    {"name": "Mutton", "slug": "mutton", "icon": "kebab_dining", "order": 10, "desc": "Tender mutton sekuwa, authentic tass, and rich spicy choila."},
    {"name": "Pork", "slug": "pork", "icon": "dinner_dining", "order": 11, "desc": "Smoky pork sekuwa, tawa fry, and traditional sandheko."},
    {"name": "Pizza", "slug": "pizza", "icon": "local_pizza", "order": 12, "desc": "Freshly baked thin-crust pizzas topped with rich mozzarella."},
    {"name": "Sausage", "slug": "sausage", "icon": "lunch_dining", "order": 13, "desc": "Crispy fried sausages, skewered sticks, and spicy chilly stir-fry."},
    {"name": "Biryani", "slug": "biryani", "icon": "room_service", "order": 14, "desc": "Slow-cooked authentic Handi Biryani served with aromatic spices."},
    {"name": "Gravy", "slug": "gravy", "icon": "soup_kitchen", "order": 15, "desc": "Authentic Gharelu style rich home-cooked curries."},
    {"name": "Indian Main Course", "slug": "indian-main-course", "icon": "flatware", "order": 16, "desc": "Rich Indian curries, butter chicken, kadhai paneer, and tawa rotis."},
    {"name": "Thakali Khana", "slug": "thakali-khana", "icon": "restaurant", "order": 17, "desc": "Traditional Nepali Thakali thali set with lentils, greens, and curries."},
    {"name": "Kharka Special", "slug": "kharka-special", "icon": "star", "order": 18, "desc": "House special Palkera Sandheko prepared in authentic Terai herbs."},
    {"name": "Per Kg Sekuwa & Gravy", "slug": "per-kg", "icon": "outdoor_grill", "order": 19, "desc": "Slow-grilled BBQ sekuwa and rich gharelu gravies served by the kilogram."},
    {"name": "Combo Set & Platters", "slug": "combos", "icon": "celebration", "order": 20, "desc": "Grand party platters and feast assortments made for sharing."}
]

MENU_DATA = {
    "hot-drinks": [
        {"name": "Black Coffee", "price": 50, "veg": True},
        {"name": "Milk Coffee", "price": 120, "veg": True},
        {"name": "Black Tea", "price": 40, "veg": True},
        {"name": "Milk Tea", "price": 60, "veg": True},
        {"name": "Hot Lemon with Honey", "price": 120, "veg": True},
        {"name": "Lemon Tea", "price": 50, "veg": True},
    ],
    "cold-drinks": [
        {"name": "Lemonade Soda", "price": 120, "veg": True},
        {"name": "Masala Lemon", "price": 80, "veg": True},
        {"name": "Slice", "price": 90, "veg": True},
        {"name": "Coke, Dew, Fanta, Sprite", "price": 80, "veg": True},
        {"name": "Coke, Dew, Fanta (Jumbo)", "price": 380, "veg": True},
        {"name": "Real Juice (Glass)", "price": 140, "veg": True},
        {"name": "Real Juice (Full)", "price": 400, "veg": True},
        {"name": "Badam Shake", "price": 120, "veg": True},
        {"name": "Red Bull", "price": 160, "veg": True},
        {"name": "Fruity", "price": 40, "veg": True},
        {"name": "Shake (Banana, Oreo)", "price": 150, "veg": True},
        {"name": "Masala Dew, Pepsi, Sprite", "price": 120, "veg": True},
        {"name": "Mojito", "price": 160, "veg": True},
    ],
    "salad": [
        {"name": "Green Salad", "price": 160, "veg": True},
        {"name": "Fruit Salad", "price": 280, "veg": True},
        {"name": "Mix Veg Salad", "price": 200, "veg": True},
    ],
    "veg-items": [
        {"name": "Popcorn Bucket", "price": 60, "veg": True},
        {"name": "Veg Pakoda", "price": 220, "veg": True},
        {"name": "Mushroom Chilly", "price": 300, "veg": True, "spicy": True},
        {"name": "Paneer Chilly", "price": 320, "veg": True, "spicy": True},
        {"name": "French Fry", "price": 200, "veg": True},
        {"name": "Paneer Pakoda", "price": 300, "veg": True},
        {"name": "Aloo Sandheko", "price": 200, "veg": True, "spicy": True},
        {"name": "Aloo Stick", "price": 200, "veg": True},
        {"name": "Peanut Sandheko", "price": 200, "veg": True, "spicy": True},
        {"name": "Bhatmas Sandheko", "price": 180, "veg": True, "spicy": True},
        {"name": "Sweet Corn Fried/Boiled", "price": 250, "veg": True},
        {"name": "Kaju Fry", "price": 200, "veg": True},
        {"name": "Mix Veg Boiled", "price": 250, "veg": True},
        {"name": "Mustang Aloo", "price": 250, "veg": True, "special": True},
    ],
    "soup": [
        {"name": "Veg Soup", "price": 150, "veg": True},
        {"name": "Chicken Soup", "price": 250, "veg": False},
        {"name": "Mushroom Soup", "price": 200, "veg": True},
        {"name": "Hot & Sour Soup", "price": 280, "veg": False, "spicy": True},
        {"name": "Mutton Soup", "price": 300, "veg": False},
        {"name": "Mix Veg Soup", "price": 220, "veg": True},
    ],
    "chicken": [
        {"name": "Chicken Wings Polaku", "price": 400, "veg": False, "special": True},
        {"name": "Chicken Wings Masala", "price": 400, "veg": False, "spicy": True},
        {"name": "Chicken Sekuwa", "price": 380, "veg": False, "special": True},
        {"name": "Chicken Polaku Sandheko", "price": 390, "veg": False, "spicy": True},
        {"name": "Chicken Roast", "price": 380, "veg": False},
        {"name": "Chicken Timbur", "price": 380, "veg": False, "special": True},
        {"name": "Garlic Chicken", "price": 380, "veg": False},
        {"name": "Chicken Lollypop", "price": 400, "veg": False},
        {"name": "Chicken Chilly", "price": 390, "veg": False, "spicy": True},
        {"name": "Chicken 65", "price": 380, "veg": False, "spicy": True},
        {"name": "Chicken Crispy", "price": 380, "veg": False},
        {"name": "Pangra Chilly Dry", "price": 400, "veg": False, "spicy": True},
        {"name": "Chicken Chhoila", "price": 390, "veg": False, "spicy": True},
        {"name": "Local Chicken Chhoila", "price": 400, "veg": False, "special": True, "spicy": True},
        {"name": "Pangra Fry", "price": 400, "veg": False},
    ],
    "momo": [
        {"name": "Chicken Steam Momo", "price": 200, "veg": False},
        {"name": "Chicken Fry Momo", "price": 220, "veg": False},
        {"name": "Chicken Jhol Momo", "price": 250, "veg": False, "special": True},
        {"name": "Chicken C Momo", "price": 250, "veg": False, "spicy": True},
        {"name": "Chicken Momo Sandheko", "price": 250, "veg": False, "spicy": True},
        {"name": "Chicken Kothe Momo", "price": 260, "veg": False},
        {"name": "Veg Steam Momo", "price": 180, "veg": True},
    ],
    "noodles": [
        {"name": "Veg Noodle", "price": 150, "veg": True},
        {"name": "Mix Veg Noodle", "price": 200, "veg": True},
        {"name": "Chicken Noodle", "price": 200, "veg": False},
        {"name": "Egg Noodle", "price": 180, "veg": False},
        {"name": "Mix Non-Veg Noodle", "price": 260, "veg": False},
    ],
    "fried-rice": [
        {"name": "Veg Fried Rice", "price": 180, "veg": True},
        {"name": "Mix Veg Fried Rice", "price": 220, "veg": True},
        {"name": "Chicken Rice", "price": 220, "veg": False},
        {"name": "Mix Non-Veg Fried Rice", "price": 260, "veg": False},
        {"name": "Egg Fried Rice", "price": 190, "veg": False},
    ],
    "mutton": [
        {"name": "Mutton Sekuwa", "price": 440, "veg": False, "special": True},
        {"name": "Mutton Tass", "price": 440, "veg": False, "special": True},
        {"name": "Mutton Boiled", "price": 420, "veg": False},
        {"name": "Mutton Choila", "price": 450, "veg": False, "spicy": True},
    ],
    "pork": [
        {"name": "Pork Sekuwa", "price": 380, "veg": False, "special": True},
        {"name": "Pork Polaku Sandheko", "price": 390, "veg": False, "spicy": True},
        {"name": "Pork Tawa", "price": 380, "veg": False},
        {"name": "Pork Fry", "price": 370, "veg": False},
        {"name": "Pork Choila", "price": 390, "veg": False, "spicy": True},
    ],
    "pizza": [
        {"name": "Chicken Pizza", "price": 550, "veg": False, "special": True},
        {"name": "Mushroom Pizza", "price": 480, "veg": True},
        {"name": "Veg Pizza", "price": 450, "veg": True},
        {"name": "Cheese Pizza", "price": 425, "veg": True},
        {"name": "Paneer Pizza", "price": 500, "veg": True},
        {"name": "Extra Cheese", "price": 100, "veg": True, "desc": "Add on topping for pizza"},
    ],
    "sausage": [
        {"name": "Sausage Fry", "price": 300, "veg": False},
        {"name": "Sausage Stick", "price": 300, "veg": False},
        {"name": "Crunchy Sausage", "price": 320, "veg": False},
        {"name": "Sausage Chilly", "price": 300, "veg": False, "spicy": True},
    ],
    "biryani": [
        {"name": "Small Handi Biryani", "price": 600, "veg": False, "desc": "Authentic clay handi slow cooked aromatic biryani", "special": True},
        {"name": "Big Handi Biryani", "price": 1000, "veg": False, "desc": "Family size authentic clay handi biryani feast", "special": True},
    ],
    "gravy": [
        {"name": "Boiler Chicken Gravy Gharelu Style", "price": 400, "veg": False, "desc": "Traditional Nepali village home style spicy gravy"},
        {"name": "Local Chicken Gravy Gharelu Style", "price": 500, "veg": False, "desc": "Organic local village chicken simmered in rich spices", "special": True},
        {"name": "Mutton Gravy Gharelu Style", "price": 580, "veg": False, "desc": "Tender goat meat slow cooked in authentic spice broth", "special": True},
        {"name": "Pork Gravy Gharelu Style", "price": 380, "veg": False, "desc": "Rich flavorful pork curry prepared gharelu style"},
    ],
    "indian-main-course": [
        {"name": "Chicken Curry", "price": 400, "veg": False},
        {"name": "Butter Chicken", "price": 700, "veg": False, "special": True, "desc": "Classic rich creamy tomato & butter gravy with tender chicken"},
        {"name": "Kadhai Chicken", "price": 500, "veg": False, "spicy": True},
        {"name": "Kadhai Paneer", "price": 450, "veg": True, "spicy": True},
        {"name": "Dal Tadka", "price": 200, "veg": True, "desc": "Yellow lentils tempered with ghee, cumin & garlic"},
        {"name": "Dal Fry", "price": 220, "veg": True, "desc": "Spiced homestyle slow-cooked lentils"},
        {"name": "Mutton Curry", "price": 750, "veg": False, "special": True},
        {"name": "Tawa Roti", "price": 25, "veg": True, "desc": "Fresh hot whole wheat flatbread"},
        {"name": "Zera Rice", "price": 150, "veg": True, "desc": "Fragrant basmati rice tossed with roasted cumin seeds"},
        {"name": "Plain Rice", "price": 130, "veg": True, "desc": "Steamed premium Himalayan basmati rice"},
    ],
    "thakali-khana": [
        {"name": "Chicken Thali", "price": 400, "veg": False, "desc": "Rice, chicken curry, black dal, gundruk, seasonal veg, pickles & papad"},
        {"name": "Mutton Thali", "price": 550, "veg": False, "special": True, "desc": "Rice, tender mutton curry, black dal, seasonal veg, authentic achar & papad"},
        {"name": "Pork Thali", "price": 380, "veg": False, "desc": "Traditional Nepali thali set served with spiced pork curry"},
        {"name": "Local Chicken Thali", "price": 450, "veg": False, "special": True, "desc": "Authentic organic local chicken thakali set meal"},
        {"name": "Veg Thali", "price": 350, "veg": True, "desc": "Steamed basmati, paneer/mushroom tarkari, dal, gundruk, saag, achar & papad"},
    ],
    "kharka-special": [
        {"name": "Chicken Palkera Sandheko", "price": 380, "veg": False, "special": True, "spicy": True, "desc": "Kharka signature slow-smoked chicken tossed in fiery mountain herbs and mustard oil"},
        {"name": "Pork Palkera Sandheko", "price": 380, "veg": False, "special": True, "spicy": True, "desc": "House special marinated pork grilled and seasoned with timur and green chili"},
        {"name": "Mutton Palkera Sandheko", "price": 450, "veg": False, "special": True, "spicy": True, "desc": "Tender roasted mutton tossed in house secret spice blend"},
        {"name": "Local Chicken Palkera Sandheko", "price": 430, "veg": False, "special": True, "spicy": True, "desc": "Free-range country chicken sandheko prepared with timur and Himalayan garlic"},
    ],
    "per-kg": [
        {"name": "Pork Sekuwa (1 Kg)", "price": 1100, "veg": False, "special": True, "desc": "1 Kg slow charcoal-grilled marinated pork sekuwa"},
        {"name": "Chicken Sekuwa (1 Kg)", "price": 1000, "veg": False, "special": True, "desc": "1 Kg signature juicy char-grilled chicken sekuwa"},
        {"name": "Mutton Sekuwa (1 Kg)", "price": 2100, "veg": False, "special": True, "desc": "1 Kg tender goat meat skewered and roasted over coal"},
        {"name": "Local Chicken Sekuwa (1 Kg)", "price": 1900, "veg": False, "special": True, "desc": "1 Kg country chicken marinated in traditional Terai herbs"},
        {"name": "Local Chicken Gravy (1 Kg)", "price": 1600, "veg": False, "desc": "1 Kg organic local chicken gharelu spicy curry for groups"},
        {"name": "Mutton Gravy (1 Kg)", "price": 2000, "veg": False, "desc": "1 Kg rich home-style mutton curry cooked in iron kadhai"},
        {"name": "Chicken Gravy (1 Kg)", "price": 1000, "veg": False, "desc": "1 Kg home-style chicken curry cooked for group gatherings"},
        {"name": "Pork Gravy (1 Kg)", "price": 1150, "veg": False, "desc": "1 Kg rich pork gravy cooked with traditional mountain spices"},
    ],
    "combos": [
        {
            "name": "Chicken Platter",
            "price": 1100,
            "veg": False,
            "special": True,
            "desc": "Includes Sausage Fry, Chicken Lollypop, Chicken Chilly Masala Wings, Chicken Momo & Chicken Sekuwa."
        },
        {
            "name": "Chicken Momo Platter",
            "price": 800,
            "veg": False,
            "special": True,
            "desc": "Grand momo tasting: Steam Momo, Fry Momo, Kothe Momo, Sandheko Momo, C Momo + 1 bottle Mini Cold Drink."
        },
        {
            "name": "Veg Platter",
            "price": 900,
            "veg": True,
            "special": True,
            "desc": "Includes French Fry, Veg Momo, Veg Pakoda, Paneer Chilly, Mushroom Chilly, Veg Noodle + 1 bottle Mini Cold Drink."
        },
        {
            "name": "Local Combo Kharka Special",
            "price": 1650,
            "veg": False,
            "special": True,
            "desc": "Feast set: Chicken Sekuwa, Wings Polaku, Pork Sekuwa, Local Chicken Chhoila, Mutton Tass, Masala Wings + Jumbo Cold Drink."
        },
        {
            "name": "Supreme Combo Feast",
            "price": 2100,
            "veg": False,
            "special": True,
            "desc": "Ultimate group feast: Small Handi Biryani, Small Pizza, Bhatmas Sandheko, Chowmein, Momo, Mustang Aloo, Veg Polaku + Jumbo Cold Drink."
        }
    ]
}

# Sync with Database
print("Clearing old menu items...")
MenuItem.objects.all().delete()
MenuCategory.objects.all().delete()

total_items = 0
for cat_meta in CATEGORY_METADATA:
    category = MenuCategory.objects.create(
        name=cat_meta["name"],
        slug=cat_meta["slug"],
        icon=cat_meta["icon"],
        display_order=cat_meta["order"],
        description=cat_meta["desc"],
        is_active=True
    )
    
    items_list = MENU_DATA.get(cat_meta["slug"], [])
    for idx, it in enumerate(items_list, start=1):
        MenuItem.objects.create(
            category=category,
            name=it["name"],
            description=it.get("desc", ""),
            price=Decimal(str(it["price"])),
            is_vegetarian=it.get("veg", False),
            is_spicy=it.get("spicy", False),
            is_chef_special=it.get("special", False),
            is_available=True,
            display_order=idx
        )
        total_items += 1
    print(f"Created category '{category.name}' with {len(items_list)} items.")

print(f"\nSUCCESS: Successfully populated {len(CATEGORY_METADATA)} categories with {total_items} genuine menu items from Kharka Resort source!")
