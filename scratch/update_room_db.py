import sys, os
sys.path.insert(0, os.path.abspath('.'))

import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.accommodations.models import RoomCategory

rooms_data = [
    {
        'slug': 'deluxe-nature-cottage',
        'name': 'Deluxe Garden Cottage',
        'tagline': 'Authentic brick cottage immersed in quiet bamboo foliage and private lawn views.',
        'description': 'Our standalone Deluxe Garden Cottages feature classic whitewashed brick architecture, comfortable low seating, private porch access, and lush greenery surrounds. Wake up to natural birdsong and unwind under gentle festoon lights on the garden pathway.',
        'bed_type': 'King Bed',
        'max_guests': 2,
        'room_size_sqft': 360,
        'view_type': 'Lawn & Bamboo Grove',
        'price_per_night': 3800,
        'amenities': 'Attached Modern Bath, Hot Water Shower, Free High-Speed WiFi, Outdoor Porch Seating, Room Service, Tea/Coffee Station',
    },
    {
        'slug': 'executive-garden-suite',
        'name': 'Garden Canopy Lounge Suite',
        'tagline': 'High timber-framed pavilion suite with plush floor cushioning and panoramic tree canopies.',
        'description': 'An elevated open-air and sheltered pavilion retreat featuring rich wood railings, comfortable floor cushions, privacy draperies, and panoramic views of the resort canopy. Ideal for couples and relaxing afternoon reading in nature.',
        'bed_type': 'King Cushion Lounge',
        'max_guests': 3,
        'room_size_sqft': 480,
        'view_type': 'Panoramic Tree Canopies',
        'price_per_night': 4500,
        'amenities': 'Panoramic Canopy Views, Plush Floor Cushions, Ambient Evening Lanterns, Table Service, Ceiling Fan & Breezeway, Charging Stations',
    },
    {
        'slug': 'standard-family-room',
        'name': 'Private Gazebo Dining & Family Cottage',
        'tagline': 'Spacious brick cottage with dedicated sheltered dining booth and lawn veranda.',
        'description': 'Perfect for families and small groups, this cottage includes an adjacent covered gazebo booth with glass-top dining table, comfortable deep couches, lace curtains, and swift access to the central lawn and restaurant.',
        'bed_type': 'Twin Double Beds',
        'max_guests': 4,
        'room_size_sqft': 520,
        'view_type': 'Central Garden Courtyard',
        'price_per_night': 5500,
        'amenities': 'Private Gazebo Booth, Attached En-Suite Bath, High-Speed WiFi, Multi-Device Charging, Family Seating, Garden Courtyard Access',
    }
]

for item in rooms_data:
    room, created = RoomCategory.objects.get_or_create(slug=item['slug'])
    room.name = item['name']
    room.tagline = item['tagline']
    room.description = item['description']
    room.bed_type = item['bed_type']
    room.max_guests = item['max_guests']
    room.room_size_sqft = item['room_size_sqft']
    room.view_type = item['view_type']
    room.price_per_night = item['price_per_night']
    room.amenities = item['amenities']
    room.is_available = True
    room.save()
    print(f"Saved room category: {room.name} ({'Created' if created else 'Updated'})")

print("Accommodations database updated with authentic room categories!")
