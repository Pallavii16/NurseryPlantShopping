"""
Seed script to populate the database with sample data
Run with: python seed.py
"""
from app import create_app, db
from app.models.user import User
from app.models.category import Category
from app.models.product import Product
from app.models.coupon import Coupon
from app.utils.helpers import slugify
from datetime import datetime, timedelta
from decimal import Decimal

app = create_app()

def seed_categories():
    """Create sample categories"""
    # Remove Outdoor Plants category if it exists and has no products
    outdoor_category = Category.objects(slug='outdoor-plants').first()
    if outdoor_category:
        from app.models.product import Product
        if Product.objects(category=outdoor_category).count() == 0:
            outdoor_category.delete()
            print(f"Removed category: Outdoor Plants (no products)")
    
    categories = [
        {
            'name': 'Indoor Plants',
            'slug': 'indoor-plants',
            'description': 'Beautiful plants perfect for indoor spaces',
            'icon': 'home',
            'order': 1
        },
        {
            'name': 'Flowering Plants',
            'slug': 'flowering-plants',
            'description': 'Add color to your space with beautiful blooms',
            'icon': 'spa',
            'order': 2
        },
        {
            'name': 'Medicinal Plants',
            'slug': 'medicinal-plants',
            'description': 'Ayurvedic and herbal plants for health and wellness',
            'icon': 'leaf',
            'order': 3
        },
        {
            'name': 'Kitchen Garden Plants',
            'slug': 'kitchen-garden-plants',
            'description': 'Fresh vegetables and herbs for your kitchen garden',
            'icon': 'utensils',
            'order': 4
        },
        {
            'name': 'Trees & Sacred Plants',
            'slug': 'trees-sacred-plants',
            'description': 'Sacred trees and fruit-bearing plants',
            'icon': 'tree',
            'order': 5
        },
        {
            'name': 'Succulents',
            'slug': 'succulents',
            'description': 'Low maintenance, drought-tolerant plants',
            'icon': 'leaf',
            'order': 6
        },
        {
            'name': 'Air Purifying',
            'slug': 'air-purifying',
            'description': 'Plants that clean the air in your home',
            'icon': 'wind',
            'order': 8
        },
        {
            'name': 'Hanging Plants',
            'slug': 'hanging-plants',
            'description': 'Trailing and cascading plants for hanging pots',
            'icon': 'cloud',
            'order': 9
        }
    ]
    
    for cat_data in categories:
        if not Category.objects(slug=cat_data['slug']).first():
            category = Category(**cat_data)
            category.save()
            print(f"Created category: {cat_data['name']}")

def map_sunlight(sunlight_text):
    """Map sunlight text to model choices"""
    sunlight_lower = sunlight_text.lower()
    if 'low' in sunlight_lower and 'medium' in sunlight_lower:
        return 'low'
    elif 'low' in sunlight_lower:
        return 'low'
    elif 'bright indirect' in sunlight_lower or 'bright' in sunlight_lower:
        return 'bright'
    elif 'full sun' in sunlight_lower or 'direct' in sunlight_lower:
        return 'direct'
    elif 'medium' in sunlight_lower:
        return 'medium'
    return 'medium'

def map_water_needs(water_text):
    """Map water needs text to model choices"""
    water_lower = water_text.lower()
    if 'low' in water_lower:
        return 'low'
    elif 'high' in water_lower:
        return 'high'
    elif 'moderate' in water_lower:
        return 'moderate'
    return 'moderate'

def map_care_level(care_text):
    """Map care level text to model choices"""
    care_lower = care_text.lower()
    if 'easy' in care_lower:
        return 'easy'
    elif 'medium' in care_lower or 'moderate' in care_lower:
        return 'moderate'
    elif 'expert' in care_lower or 'difficult' in care_lower:
        return 'expert'
    return 'easy'

def seed_products():
    """Create all 50 products from plants.txt"""
    # Get categories
    indoor = Category.objects(slug='indoor-plants').first()
    flowering = Category.objects(slug='flowering-plants').first()
    medicinal = Category.objects(slug='medicinal-plants').first()
    kitchen_garden = Category.objects(slug='kitchen-garden-plants').first()
    trees_sacred = Category.objects(slug='trees-sacred-plants').first()
    
    products = [
        # INDOOR & DECORATIVE PLANTS (1-15)
        {
            'name': 'Money Plant (Pothos)',
            'slug': slugify('Money Plant Pothos'),
            'description': '<p>Money Plant is one of the most popular house plants in India. It grows easily in soil or water and is believed to bring prosperity and positive energy. Effective at improving indoor air quality and perfect for beginners.</p>',
            'short_description': 'Fast-growing indoor vine and natural air purifier.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 120,
            'sku': 'IND-IN-001',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '5 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Snake Plant (Sansevieria)',
            'slug': slugify('Snake Plant Sansevieria'),
            'description': '<p>Snake Plant is recommended by NASA for removing indoor toxins. It tolerates low light and irregular watering, making it ideal for offices, bedrooms, and low-maintenance spaces.</p>',
            'short_description': 'Extremely hardy indoor air-purifying plant.',
            'price': Decimal('299'),
            'sale_price': Decimal('259'),
            'stock': 80,
            'sku': 'IND-IN-002',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'low',
            'water_needs': 'low',
            'pet_friendly': False,
            'indoor': True,
            'height': '30–45 cm',
            'pot_size': '6 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Areca Palm',
            'slug': slugify('Areca Palm'),
            'description': '<p>Areca Palm is a popular decorative indoor palm that purifies air and enhances humidity indoors. Known for its graceful fronds, it adds a premium tropical look to interior spaces.</p>',
            'short_description': 'Elegant palm for living rooms & offices.',
            'price': Decimal('499'),
            'sale_price': Decimal('449'),
            'stock': 45,
            'sku': 'IND-IN-003',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '60–90 cm',
            'pot_size': '10 inch',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Jade Plant',
            'slug': slugify('Jade Plant'),
            'description': '<p>Jade Plant is a low-maintenance succulent believed to bring financial luck. Ideal for desks, shelves, and windowsills with bright indirect light.</p>',
            'short_description': 'Lucky succulent plant symbolizing wealth.',
            'price': Decimal('249'),
            'sale_price': Decimal('219'),
            'stock': 70,
            'sku': 'IND-IN-004',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'low',
            'pet_friendly': False,
            'indoor': True,
            'height': '15–25 cm',
            'pot_size': '4 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Spider Plant',
            'slug': slugify('Spider Plant'),
            'description': '<p>Spider Plant is one of the best indoor plants for beginners. It produces baby plantlets and looks attractive in hanging baskets. Safe for homes with pets.</p>',
            'short_description': 'Hanging decorative plant & air purifier.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 75,
            'sku': 'IND-IN-005',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '5 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Peace Lily',
            'slug': slugify('Peace Lily'),
            'description': '<p>Peace Lily produces delicate white flowers and removes toxins from indoor air. Great for bedrooms and shaded indoor spaces.</p>',
            'short_description': 'Elegant flowering indoor plant.',
            'price': Decimal('349'),
            'sale_price': Decimal('319'),
            'stock': 40,
            'sku': 'IND-IN-006',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '30–45 cm',
            'pot_size': '6 inch',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Rubber Plant',
            'slug': slugify('Rubber Plant'),
            'description': '<p>Rubber Plant features glossy dark leaves and enhances indoor décor. It thrives in bright filtered sunlight and purifies air.</p>',
            'short_description': 'Large-leaf decorative indoor plant.',
            'price': Decimal('399'),
            'sale_price': Decimal('369'),
            'stock': 35,
            'sku': 'IND-IN-007',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '40–60 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Lucky Bamboo',
            'slug': slugify('Lucky Bamboo'),
            'description': '<p>Lucky Bamboo symbolizes prosperity, luck, and positive energy. Grows well in water containers inside homes and offices.</p>',
            'short_description': 'Feng Shui lucky plant.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 90,
            'sku': 'IND-IN-008',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'low',
            'water_needs': 'low',
            'pet_friendly': False,
            'indoor': True,
            'height': '25–40 cm',
            'pot_size': '4–6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Aglaonema',
            'slug': slugify('Aglaonema'),
            'description': '<p>Aglaonema has patterned leaves and tolerates low-light conditions, making it ideal for bedrooms and low-sun rooms.</p>',
            'short_description': 'Colorful foliage indoor plant.',
            'price': Decimal('249'),
            'sale_price': Decimal('219'),
            'stock': 60,
            'sku': 'IND-IN-009',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'low',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '25–40 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'ZZ Plant',
            'slug': slugify('ZZ Plant'),
            'description': '<p>ZZ Plant features waxy thick leaves and survives well in low light with infrequent watering. Perfect for offices.</p>',
            'short_description': 'Ultra-low-care indoor plant.',
            'price': Decimal('299'),
            'sale_price': Decimal('269'),
            'stock': 45,
            'sku': 'IND-IN-010',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'low',
            'water_needs': 'low',
            'pet_friendly': False,
            'indoor': True,
            'height': '30–45 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Croton',
            'slug': slugify('Croton'),
            'description': '<p>Croton enhances indoor décor with its colorful leaves. Needs bright indirect sunlight for best color.</p>',
            'short_description': 'Bright multicolor foliage plant.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 65,
            'sku': 'IND-IN-011',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '30–45 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Anthurium',
            'slug': slugify('Anthurium'),
            'description': '<p>Anthurium produces heart-shaped glossy flowers and thrives in bright indoor light with medium humidity.</p>',
            'short_description': 'Red flowering indoor plant.',
            'price': Decimal('349'),
            'sale_price': Decimal('319'),
            'stock': 40,
            'sku': 'IND-IN-012',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '30–40 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Philodendron',
            'slug': slugify('Philodendron'),
            'description': '<p>Philodendron adds tropical greenery to homes and tolerates low to medium light environments.</p>',
            'short_description': 'Classic trailing indoor foliage plant.',
            'price': Decimal('259'),
            'sale_price': Decimal('239'),
            'stock': 70,
            'sku': 'IND-IN-013',
            'category': indoor,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '25–40 cm',
            'pot_size': '5 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Fiddle Leaf Fig',
            'slug': slugify('Fiddle Leaf Fig'),
            'description': '<p>Large violin-shaped leaves provide stylish interior decoration. Requires bright filtered sunlight to thrive.</p>',
            'short_description': 'Popular modern décor tree.',
            'price': Decimal('599'),
            'sale_price': Decimal('549'),
            'stock': 25,
            'sku': 'IND-IN-014',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': False,
            'indoor': True,
            'height': '70–90 cm',
            'pot_size': '10 inch',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Boston Fern',
            'slug': slugify('Boston Fern'),
            'description': '<p>Boston Fern thrives in humid indoor environments and is used for natural air humidification and décor.</p>',
            'short_description': 'Bushy fern hanging plant.',
            'price': Decimal('229'),
            'sale_price': Decimal('199'),
            'stock': 55,
            'sku': 'IND-IN-015',
            'category': indoor,
            'care_level': 'moderate',
            'sunlight': 'medium',
            'water_needs': 'high',
            'pet_friendly': True,
            'indoor': True,
            'height': '25–35 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        
        # FLOWERING PLANTS (16-25)
        {
            'name': 'Rose Plant',
            'slug': slugify('Rose Plant'),
            'description': '<p>Rose is the most loved flowering plant in Indian gardens. Produces colorful blooms with pleasant fragrance, perfect for home gardens, balconies, and gifting.</p>',
            'short_description': 'Classic fragrant garden flower.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 90,
            'sku': 'IND-FL-016',
            'category': flowering,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '30–45 cm',
            'pot_size': '8 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Jasmine (Mogra)',
            'slug': slugify('Jasmine Mogra'),
            'description': '<p>Jasmine produces sweet-scented flowers widely used for garlands, worship, and hair decorations across India. Grows well in pots and gardens.</p>',
            'short_description': 'Highly fragrant white blooms.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 85,
            'sku': 'IND-FL-017',
            'category': flowering,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–50 cm',
            'pot_size': '6 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Hibiscus (Red)',
            'slug': slugify('Hibiscus Red'),
            'description': '<p>Hibiscus is a traditional Indian flowering plant used in temples and gardens. Produces large colorful blooms throughout the summer season.</p>',
            'short_description': 'Large vibrant red flowers.',
            'price': Decimal('249'),
            'sale_price': Decimal('229'),
            'stock': 65,
            'sku': 'IND-FL-018',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '50–60 cm',
            'pot_size': '8 inch',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Bougainvillea',
            'slug': slugify('Bougainvillea'),
            'description': '<p>Bougainvillea is a hardy flowering climber producing vibrant pink, purple, or orange flowers, ideal for walls, balconies and terraces.</p>',
            'short_description': 'Bright fast-growing climber.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 50,
            'sku': 'IND-FL-019',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'low',
            'pet_friendly': True,
            'indoor': False,
            'height': '60–100 cm',
            'pot_size': '10 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Lotus',
            'slug': slugify('Lotus'),
            'description': '<p>Lotus is India\'s national flower grown in water tubs or ponds. Symbolizes purity and is widely used for religious offerings and décor.</p>',
            'short_description': 'Sacred aquatic flower.',
            'price': Decimal('249'),
            'sale_price': Decimal('229'),
            'stock': 40,
            'sku': 'IND-FL-020',
            'category': flowering,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'high',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': 'Water Tub / Pond Pot',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Sunflower',
            'slug': slugify('Sunflower'),
            'description': '<p>Sunflower produces large beautiful yellow flowers that turn towards sunlight. Great for gardens and terrace planters.</p>',
            'short_description': 'Tall bright yellow blooms.',
            'price': Decimal('99'),
            'sale_price': Decimal('89'),
            'stock': 80,
            'sku': 'IND-FL-021',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '50–120 cm',
            'pot_size': '10–12 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Marigold',
            'slug': slugify('Marigold'),
            'description': '<p>Marigold is one of India\'s most commonly grown flowering plants used for decorations, weddings, and worship.</p>',
            'short_description': 'Popular festive flower plant.',
            'price': Decimal('99'),
            'sale_price': Decimal('89'),
            'stock': 100,
            'sku': 'IND-FL-022',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '25–40 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Periwinkle (Sadabahar)',
            'slug': slugify('Periwinkle Sadabahar'),
            'description': '<p>Sadabahar blooms continuously through the year with pink, purple and white flowers, ideal for balcony pots.</p>',
            'short_description': 'Year-round flowering plant.',
            'price': Decimal('119'),
            'sale_price': Decimal('99'),
            'stock': 85,
            'sku': 'IND-FL-023',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '20–30 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Tuberose (Rajnigandha)',
            'slug': slugify('Tuberose Rajnigandha'),
            'description': '<p>Rajnigandha is famous for its strong fragrance used in garlands, perfumes, and decorations.</p>',
            'short_description': 'Night-blooming fragrant flowers.',
            'price': Decimal('129'),
            'sale_price': Decimal('119'),
            'stock': 70,
            'sku': 'IND-FL-024',
            'category': flowering,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Aparajita (Butterfly Pea)',
            'slug': slugify('Aparajita Butterfly Pea'),
            'description': '<p>Aparajita produces beautiful blue flowers used in Ayurveda and religious ceremonies. Excellent climbing plant for balconies and fences.</p>',
            'short_description': 'Ayurvedic blue flowering climber.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 75,
            'sku': 'IND-FL-025',
            'category': flowering,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–80 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        
        # MEDICINAL & HERBAL PLANTS (26-35)
        {
            'name': 'Tulsi Plant',
            'slug': slugify('Tulsi Plant'),
            'description': '<p>Tulsi is one of India\'s most valued sacred plants used in Ayurveda to boost immunity, relieve cough and improve respiratory health. Commonly worshipped and grown in Indian households.</p>',
            'short_description': 'Sacred medicinal herb for immunity.',
            'price': Decimal('99'),
            'sale_price': Decimal('89'),
            'stock': 120,
            'sku': 'IND-ME-026',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '25–40 cm',
            'pot_size': '5 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Aloe Vera',
            'slug': slugify('Aloe Vera'),
            'description': '<p>Aloe Vera is widely used for skin care, hair treatment and digestive health. Requires minimal watering and thrives on balconies or sunny windowsills.</p>',
            'short_description': 'Healing succulent plant.',
            'price': Decimal('179'),
            'sale_price': Decimal('159'),
            'stock': 95,
            'sku': 'IND-ME-027',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'low',
            'pet_friendly': False,
            'indoor': True,
            'height': '20–35 cm',
            'pot_size': '6 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Neem Plant',
            'slug': slugify('Neem Plant'),
            'description': '<p>Neem is famous in Ayurveda for antibacterial and antifungal uses. Leaves and oil are widely used for skin remedies and immunity.</p>',
            'short_description': 'Natural antiseptic and purifier tree sapling.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 70,
            'sku': 'IND-ME-028',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '30–45 cm',
            'pot_size': '10 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Ashwagandha Plant',
            'slug': slugify('Ashwagandha Plant'),
            'description': '<p>Ashwagandha is a powerful Ayurvedic herb that reduces stress, boosts stamina and enhances immunity. Requires sunny location to thrive.</p>',
            'short_description': 'Stress-relief herbal plant.',
            'price': Decimal('159'),
            'sale_price': Decimal('139'),
            'stock': 55,
            'sku': 'IND-ME-029',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'low',
            'pet_friendly': True,
            'indoor': False,
            'height': '25–40 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Giloy Plant',
            'slug': slugify('Giloy Plant'),
            'description': '<p>Giloy is a traditional immunity booster plant used for detoxification and fever control. It grows as a climber and needs support.</p>',
            'short_description': 'Immunity boosting climbing herb.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 60,
            'sku': 'IND-ME-030',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Lemongrass Plant',
            'slug': slugify('Lemongrass Plant'),
            'description': '<p>Lemongrass is used to prepare herbal tea and essential oil. Known for antibacterial and stress-relieving properties.</p>',
            'short_description': 'Aromatic herb for teas and oils.',
            'price': Decimal('129'),
            'sale_price': Decimal('109'),
            'stock': 90,
            'sku': 'IND-ME-031',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '40–60 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Brahmi Plant',
            'slug': slugify('Brahmi Plant'),
            'description': '<p>Brahmi improves memory and concentration. Used extensively in Ayurveda for mental health and relaxation.</p>',
            'short_description': 'Brain & memory booster herb.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 65,
            'sku': 'IND-ME-032',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'high',
            'pet_friendly': True,
            'indoor': True,
            'height': '15–25 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Mint Plant',
            'slug': slugify('Mint Plant'),
            'description': '<p>Mint leaves are used in chutneys, teas and Ayurvedic remedies. Grows quickly in pots and requires regular watering.</p>',
            'short_description': 'Cooling aromatic herb.',
            'price': Decimal('99'),
            'sale_price': Decimal('89'),
            'stock': 100,
            'sku': 'IND-ME-033',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'high',
            'pet_friendly': True,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '5 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Fenugreek (Methi)',
            'slug': slugify('Fenugreek Methi'),
            'description': '<p>Fenugreek leaves are widely consumed in Indian kitchens and recommended in Ayurveda for digestion and sugar control.</p>',
            'short_description': 'Nutritious herbal green plant.',
            'price': Decimal('89'),
            'sale_price': Decimal('79'),
            'stock': 80,
            'sku': 'IND-ME-034',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '5 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Curry Leaf Plant',
            'slug': slugify('Curry Leaf Plant'),
            'description': '<p>Curry leaves are used daily in Indian cooking for flavor and medicinal benefits such as digestion and cholesterol control.</p>',
            'short_description': 'Essential Indian cooking herb.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 95,
            'sku': 'IND-ME-035',
            'category': medicinal,
            'care_level': 'easy',
            'sunlight': 'bright',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '30–50 cm',
            'pot_size': '6–8 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        
        # KITCHEN GARDEN PLANTS (36-42)
        {
            'name': 'Tomato Plant',
            'slug': slugify('Tomato Plant'),
            'description': '<p>Tomato plants are easy to grow at home and produce nutritious fruits used in daily Indian cooking. Suitable for terrace gardens and grow bags.</p>',
            'short_description': 'High-yield vegetable plant.',
            'price': Decimal('119'),
            'sale_price': Decimal('99'),
            'stock': 70,
            'sku': 'IND-KG-036',
            'category': kitchen_garden,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '10 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Brinjal Plant',
            'slug': slugify('Brinjal Plant'),
            'description': '<p>Brinjal is a common Indian vegetable that grows well in containers. Requires sunny spots and regular watering.</p>',
            'short_description': 'Homegrown purple eggplant.',
            'price': Decimal('129'),
            'sale_price': Decimal('109'),
            'stock': 60,
            'sku': 'IND-KG-037',
            'category': kitchen_garden,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '45–65 cm',
            'pot_size': '10 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Chili Plant',
            'slug': slugify('Chili Plant'),
            'description': '<p>Chili plants are compact growers producing numerous green and red chilies. Commonly grown on balconies and terraces.</p>',
            'short_description': 'Fresh spicy green chilies.',
            'price': Decimal('119'),
            'sale_price': Decimal('99'),
            'stock': 65,
            'sku': 'IND-KG-038',
            'category': kitchen_garden,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '30–45 cm',
            'pot_size': '8 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Coriander Plant',
            'slug': slugify('Coriander Plant'),
            'description': '<p>Coriander is widely used in Indian cuisine. Grows quickly from seeds in pots and requires mild sunlight.</p>',
            'short_description': 'Fresh aromatic herb leaves.',
            'price': Decimal('89'),
            'sale_price': Decimal('79'),
            'stock': 90,
            'sku': 'IND-KG-039',
            'category': kitchen_garden,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Spinach Plant',
            'slug': slugify('Spinach Plant'),
            'description': '<p>Spinach grows rapidly in cooler weather and is an excellent source of iron and vitamins. Ideal for pot gardening.</p>',
            'short_description': 'Nutritious leafy green vegetable.',
            'price': Decimal('89'),
            'sale_price': Decimal('79'),
            'stock': 80,
            'sku': 'IND-KG-040',
            'category': kitchen_garden,
            'care_level': 'easy',
            'sunlight': 'medium',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': True,
            'height': '20–30 cm',
            'pot_size': '6 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Okra (Lady Finger)',
            'slug': slugify('Okra Lady Finger'),
            'description': '<p>Okra is a staple Indian vegetable that grows tall and fruits continuously with adequate sunlight and watering.</p>',
            'short_description': 'Fast-growing green vegetable.',
            'price': Decimal('119'),
            'sale_price': Decimal('99'),
            'stock': 75,
            'sku': 'IND-KG-041',
            'category': kitchen_garden,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '45–80 cm',
            'pot_size': '10–12 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Bottle Gourd (Lauki)',
            'slug': slugify('Bottle Gourd Lauki'),
            'description': '<p>Bottle gourd is an Indian summer vegetable climber requiring vertical support and wide growing space for healthy fruits.</p>',
            'short_description': 'Nutritious green climber vegetable.',
            'price': Decimal('129'),
            'sale_price': Decimal('109'),
            'stock': 55,
            'sku': 'IND-KG-042',
            'category': kitchen_garden,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '80–120 cm',
            'pot_size': '12 inch + Support',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        
        # TREES & SACRED PLANTS (43-50)
        {
            'name': 'Peepal Plant',
            'slug': slugify('Peepal Plant'),
            'description': '<p>Peepal is one of the most sacred trees in India, associated with Lord Vishnu and Lord Buddha. Widely planted near temples and courtyards.</p>',
            'short_description': 'Sacred religious tree sapling.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 60,
            'sku': 'IND-TS-043',
            'category': trees_sacred,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '10 inch',
            'is_featured': True,
            'is_bestseller': False,
            'is_new': False
        },
        {
            'name': 'Banyan Plant',
            'slug': slugify('Banyan Plant'),
            'description': '<p>Banyan tree is India\'s national tree symbolizing longevity and stability. A perfect choice for outdoor plantation or temple gardens.</p>',
            'short_description': 'Long-living sacred tree sapling.',
            'price': Decimal('169'),
            'sale_price': Decimal('149'),
            'stock': 55,
            'sku': 'IND-TS-044',
            'category': trees_sacred,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '10 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        },
        {
            'name': 'Mango Plant',
            'slug': slugify('Mango Plant'),
            'description': '<p>Mango is known as the "King of Fruits" and is beloved across India. This grafted sapling bears fruit after maturity when planted outdoors.</p>',
            'short_description': 'Sweet fruit-bearing tree sapling.',
            'price': Decimal('249'),
            'sale_price': Decimal('229'),
            'stock': 65,
            'sku': 'IND-TS-045',
            'category': trees_sacred,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '12 inch',
            'is_featured': True,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Guava Plant',
            'slug': slugify('Guava Plant'),
            'description': '<p>Guava is one of the healthiest fruits grown easily at home terraces or gardens. Low maintenance and fast-fruiting variety.</p>',
            'short_description': 'Nutritious fruit tree sapling.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 60,
            'sku': 'IND-TS-046',
            'category': trees_sacred,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '35–55 cm',
            'pot_size': '12 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Lemon Plant',
            'slug': slugify('Lemon Plant'),
            'description': '<p>Lemon plants produce fragrant flowers and juicy fruits perfect for home gardening and terrace pots.</p>',
            'short_description': 'Citrus fruit-bearing plant.',
            'price': Decimal('179'),
            'sale_price': Decimal('159'),
            'stock': 70,
            'sku': 'IND-TS-047',
            'category': trees_sacred,
            'care_level': 'moderate',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '30–50 cm',
            'pot_size': '10–12 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Papaya Plant',
            'slug': slugify('Papaya Plant'),
            'description': '<p>Papaya grows quickly and produces fruits within 8–12 months. Widely grown on terraces and home gardens due to fast yield.</p>',
            'short_description': 'Quick-growing fruit-bearing tree.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 75,
            'sku': 'IND-TS-048',
            'category': trees_sacred,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–70 cm',
            'pot_size': '12 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Drumstick (Moringa) Plant',
            'slug': slugify('Drumstick Moringa Plant'),
            'description': '<p>Moringa is known for its health benefits. Leaves, flowers and pods are highly nutritious and widely used in Indian cooking.</p>',
            'short_description': 'Highly nutritious pod-producing tree.',
            'price': Decimal('149'),
            'sale_price': Decimal('129'),
            'stock': 80,
            'sku': 'IND-TS-049',
            'category': trees_sacred,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–70 cm',
            'pot_size': '10–12 inch',
            'is_featured': False,
            'is_bestseller': True,
            'is_new': False
        },
        {
            'name': 'Bael (Bel) Plant',
            'slug': slugify('Bael Bel Plant'),
            'description': '<p>Bael tree is sacred to Lord Shiva and valued for digestive health benefits. Fruits are used in traditional cooling summer drinks.</p>',
            'short_description': 'Sacred medicinal fruit tree.',
            'price': Decimal('199'),
            'sale_price': Decimal('179'),
            'stock': 50,
            'sku': 'IND-TS-050',
            'category': trees_sacred,
            'care_level': 'easy',
            'sunlight': 'direct',
            'water_needs': 'moderate',
            'pet_friendly': True,
            'indoor': False,
            'height': '40–60 cm',
            'pot_size': '10 inch',
            'is_featured': False,
            'is_bestseller': False,
            'is_new': True
        }
    ]
    
    for prod_data in products:
        if not Product.objects(slug=prod_data['slug']).first():
            product = Product(**prod_data)
            product.save()
            print(f"Created product: {prod_data['name']}")

def seed_coupons():
    """Create sample coupons"""
    coupons = [
        {
            'code': 'WELCOME10',
            'description': '10% off on your first order',
            'discount_type': 'percentage',
            'discount_value': Decimal('10'),
            'min_order_amount': Decimal('499'),
            'is_active': True,
            'valid_until': datetime.utcnow() + timedelta(days=365)
        },
        {
            'code': 'PLANT20',
            'description': '₹200 off on orders above ₹999',
            'discount_type': 'fixed',
            'discount_value': Decimal('200'),
            'min_order_amount': Decimal('999'),
            'is_active': True,
            'valid_until': datetime.utcnow() + timedelta(days=30)
        },
        {
            'code': 'MONSOON15',
            'description': '15% off monsoon special',
            'discount_type': 'percentage',
            'discount_value': Decimal('15'),
            'max_discount': Decimal('300'),
            'min_order_amount': Decimal('599'),
            'is_active': True,
            'valid_until': datetime.utcnow() + timedelta(days=60)
        }
    ]
    
    for coupon_data in coupons:
        if not Coupon.objects(code=coupon_data['code']).first():
            coupon = Coupon(**coupon_data)
            coupon.save()
            print(f"Created coupon: {coupon_data['code']}")

def run_seed():
    with app.app_context():
        print("🌱 Starting database seed...")
        print("\n📁 Seeding categories...")
        seed_categories()
        print("\n🌿 Seeding products...")
        seed_products()
        print("\n🎫 Seeding coupons...")
        seed_coupons()
        print("\n✅ Seed completed successfully!")
        print("\n📊 Summary:")
        print(f"   Categories: {Category.objects.count()}")
        print(f"   Products: {Product.objects.count()}")
        print(f"   Coupons: {Coupon.objects.count()}")
        print(f"   Users: {User.objects.count()}")

if __name__ == '__main__':
    run_seed()
