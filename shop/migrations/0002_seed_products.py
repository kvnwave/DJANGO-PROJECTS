from django.db import migrations

PRODUCTS = [
    {
        "name": "SKULLPANDA Image of Reality Series Figures",
        "slug": "skullpanda-image-of-reality-series-figures",
        "subtitle": "SKULLPANDA \u00b7 Blind Box Figures",
        "description": (
            "A surreal twelve-design series where SKULLPANDA explores dreams, "
            "memory, and the shapes in between. Each blind box holds one figure."
        ),
        "price": "1095.00",
        "rating": "4.9",
        "review_count": 1284,
        "badge": "best-seller",
        "image": "img/products/skullpanda-image-of-reality-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/953",
        "stock": 24,
        "is_featured": True,
    },
    {
        "name": "HIRONO Little Mischief Series Figures",
        "slug": "hirono-little-mischief-series-figures",
        "subtitle": "HIRONO \u00b7 Blind Box Figures",
        "description": (
            "Hirono gets into quiet trouble in this playful series of small, "
            "expressive figures."
        ),
        "price": "995.00",
        "rating": "4.8",
        "review_count": 986,
        "badge": "best-seller",
        "image": "img/products/hirono-little-mischief-series.webp",
        "source_url": "https://www.popmart.com/us/products/13",
        "stock": 18,
        "is_featured": True,
    },
    {
        "name": "THE MONSTERS Exciting Macaron Vinyl Face Blind Box",
        "slug": "the-monsters-exciting-macaron-vinyl-face-blind-box",
        "subtitle": "THE MONSTERS \u00b7 Vinyl Face Blind Box",
        "description": (
            "Labubu and friends dressed as pastel macarons. A fan-favorite "
            "The Monsters series."
        ),
        "price": "1295.00",
        "rating": "4.9",
        "review_count": 2140,
        "badge": "best-seller",
        "image": "img/products/the-monsters-exciting-macaron-vinyl-face-blind-box.webp",
        "source_url": "https://www.popmart.com/us/products/675",
        "stock": 12,
        "is_featured": True,
    },
    {
        "name": "MOLLY \u00d7 Zootopia Co-branded Series Figures",
        "slug": "molly-zootopia-co-branded-series-figures",
        "subtitle": "MOLLY \u00b7 Co-branded Figures",
        "description": (
            "Molly meets the animals of Zootopia in a colorful co-branded "
            "collection."
        ),
        "price": "1150.00",
        "rating": "4.7",
        "review_count": 642,
        "badge": "new",
        "image": "img/products/molly-zootopia-co-branded-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/3947",
        "stock": 30,
        "is_featured": False,
    },
    {
        "name": "HIRONO \u00d7 Le Petit Prince Series Figures",
        "slug": "hirono-le-petit-prince-series-figures",
        "subtitle": "HIRONO \u00b7 Literary Collaboration",
        "description": (
            "A tender collaboration that reimagines The Little Prince through "
            "Hirono's quiet world."
        ),
        "price": "1095.00",
        "rating": "4.9",
        "review_count": 1510,
        "badge": "best-seller",
        "image": "img/products/hirono-le-petit-prince-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/1604",
        "stock": 20,
        "is_featured": True,
    },
    {
        "name": "HIRONO \u00d7 Harry Potter Series Figures",
        "slug": "hirono-harry-potter-series-figures",
        "subtitle": "HIRONO \u00b7 Wizarding Collaboration",
        "description": (
            "Hirono steps into the Wizarding World with a series of Harry "
            "Potter-inspired figures."
        ),
        "price": "1195.00",
        "rating": "4.8",
        "review_count": 874,
        "badge": "new",
        "image": "img/products/hirono-harry-potter-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9119",
        "stock": 16,
        "is_featured": False,
    },
    {
        "name": "HIRONO Tamed Wildgrass Series Figures",
        "slug": "hirono-tamed-wildgrass-series-figures",
        "subtitle": "HIRONO \u00b7 Blind Box Figures",
        "description": (
            "A nature-themed series with Hirono wandering through tall grass "
            "and quiet fields."
        ),
        "price": "995.00",
        "rating": "4.7",
        "review_count": 523,
        "badge": "",
        "image": "img/products/hirono-tamed-wildgrass-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/6071",
        "stock": 22,
        "is_featured": False,
    },
    {
        "name": "SKULLPANDA WHERE TIME DWELLS Series Figures",
        "slug": "skullpanda-where-time-dwells-series-figures",
        "subtitle": "SKULLPANDA \u00b7 Blind Box Figures",
        "description": (
            "A poetic series about time, memory, and the places where moments "
            "linger."
        ),
        "price": "1195.00",
        "rating": "4.8",
        "review_count": 731,
        "badge": "new",
        "image": "img/products/skullpanda-where-time-dwells-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/8890",
        "stock": 14,
        "is_featured": False,
    },
    {
        "name": "SKULLPANDA CONNECTING NOW Series Figures",
        "slug": "skullpanda-connecting-now-series-figures",
        "subtitle": "SKULLPANDA \u00b7 Blind Box Figures",
        "description": (
            "SKULLPANDA explores connection in a digital age through sculpted, "
            "otherworldly figures."
        ),
        "price": "1095.00",
        "rating": "4.8",
        "review_count": 468,
        "badge": "new",
        "image": "img/products/skullpanda-connecting-now-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9863",
        "stock": 26,
        "is_featured": False,
    },
    {
        "name": "MEGA SPACE MOLLY 100% Series 5",
        "slug": "mega-space-molly-100-series-5",
        "subtitle": "MEGA \u00b7 100% Collectible Figure",
        "description": (
            "A 100% scale MEGA Space Molly from Series 5, ready for display."
        ),
        "price": "1495.00",
        "rating": "4.9",
        "review_count": 1102,
        "badge": "limited",
        "image": "img/products/mega-space-molly-100-series-5.webp",
        "source_url": "https://www.popmart.com/us/products/9774",
        "stock": 8,
        "is_featured": True,
    },
    {
        "name": "Peach Riot Sugar Mode Series Figures",
        "slug": "peach-riot-sugar-mode-series-figures",
        "subtitle": "PEACH RIOT \u00b7 Blind Box Figures",
        "description": (
            "The Peach Riot crew switches into Sugar Mode with sweet, pastel "
            "looks."
        ),
        "price": "995.00",
        "rating": "4.6",
        "review_count": 312,
        "badge": "",
        "image": "img/products/peach-riot-sugar-mode-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9413",
        "stock": 28,
        "is_featured": False,
    },
    {
        "name": "THE MONSTERS Secret Gallery Series Figures",
        "slug": "the-monsters-secret-gallery-series-figures",
        "subtitle": "THE MONSTERS \u00b7 Blind Box Figures",
        "description": (
            "The Monsters curate their own secret gallery in this collectible "
            "figure series."
        ),
        "price": "1295.00",
        "rating": "4.9",
        "review_count": 1876,
        "badge": "best-seller",
        "image": "img/products/the-monsters-secret-gallery-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9776",
        "stock": 10,
        "is_featured": True,
    },
    {
        "name": "DIMOO's Flying Fantasia Series Figures",
        "slug": "dimoo-flying-fantasia-series-figures",
        "subtitle": "DIMOO \u00b7 Blind Box Figures",
        "description": (
            "DIMOO drifts through a dreamy flying fantasia of clouds, stars, "
            "and soft color."
        ),
        "price": "1095.00",
        "rating": "4.7",
        "review_count": 589,
        "badge": "",
        "image": "img/products/dimoo-flying-fantasia-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9562",
        "stock": 19,
        "is_featured": False,
    },
    {
        "name": "Nyota I Am the Seasons Series Figures",
        "slug": "nyota-i-am-the-seasons-series-figures",
        "subtitle": "NYOTA \u00b7 Blind Box Figures",
        "description": (
            "Nyota captures the mood of every season in a gentle, expressive "
            "series."
        ),
        "price": "995.00",
        "rating": "4.6",
        "review_count": 274,
        "badge": "",
        "image": "img/products/nyota-i-am-the-seasons-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/3080",
        "stock": 33,
        "is_featured": False,
    },
    {
        "name": "HIRONO Echo Series Figures",
        "slug": "hirono-echo-series-figures",
        "subtitle": "HIRONO \u00b7 Blind Box Figures",
        "description": (
            "Hirono Echo explores emotion through quiet poses and muted, moody "
            "color."
        ),
        "price": "995.00",
        "rating": "4.8",
        "review_count": 647,
        "badge": "",
        "image": "img/products/hirono-echo-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/2165",
        "stock": 21,
        "is_featured": False,
    },
    {
        "name": "Twinkle Twinkle Live the Ordinary Series Figures",
        "slug": "twinkle-twinkle-live-the-ordinary-series-figures",
        "subtitle": "TWINKLE TWINKLE \u00b7 Blind Box Figures",
        "description": (
            "A celebration of ordinary days, made special by Twinkle Twinkle's "
            "warm characters."
        ),
        "price": "1095.00",
        "rating": "4.7",
        "review_count": 358,
        "badge": "",
        "image": "img/products/twinkle-twinkle-live-the-ordinary-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/9061",
        "stock": 25,
        "is_featured": False,
    },
    {
        "name": "mini DUCKOO Citywalk Series Figures",
        "slug": "mini-duckoo-citywalk-series-figures",
        "subtitle": "mini DUCKOO \u00b7 Blind Box Figures",
        "description": (
            "mini DUCKOO takes a city walk in a compact, playful series."
        ),
        "price": "795.00",
        "rating": "4.5",
        "review_count": 198,
        "badge": "",
        "image": "img/products/mini-duckoo-citywalk-series-figures.webp",
        "source_url": "https://www.popmart.com/us/products/7996",
        "stock": 40,
        "is_featured": False,
    },
    {
        "name": "LABUBU Original Ver.3 Figure",
        "slug": "labubu-original-ver-3-figure",
        "subtitle": "LABUBU \u00b7 18 cm Figure",
        "description": (
            "The original LABUBU figure returns in a larger 18 cm display size."
        ),
        "price": "2995.00",
        "rating": "4.9",
        "review_count": 3204,
        "badge": "limited",
        "image": "img/products/labubu-original-ver-3-figure.webp",
        "source_url": "https://www.popmart.com/us/products/8990",
        "stock": 5,
        "is_featured": True,
    },
    {
        "name": "MOLLY \u00d7 TOM & JERRY Figurine",
        "slug": "molly-tom-and-jerry-figurine",
        "subtitle": "MOLLY \u00b7 Co-branded Figurine",
        "description": (
            "Molly and the classic Tom & Jerry duo meet in a detailed "
            "co-branded figurine."
        ),
        "price": "2495.00",
        "rating": "4.8",
        "review_count": 912,
        "badge": "limited",
        "image": "img/products/molly-tom-and-jerry-figurine.webp",
        "source_url": "https://www.popmart.com/us/products/2773",
        "stock": 7,
        "is_featured": False,
    },
    {
        "name": "SKULLPANDA Chapter VIII Figure",
        "slug": "skullpanda-chapter-viii-figure",
        "subtitle": "SKULLPANDA \u00b7 Limited Figure",
        "description": (
            "A limited SKULLPANDA Chapter VIII figure with an electronic light "
            "detail."
        ),
        "price": "3495.00",
        "rating": "4.9",
        "review_count": 1034,
        "badge": "limited",
        "image": "img/products/skullpanda-chapter-viii-figure.webp",
        "source_url": "https://www.popmart.com/us/products/8271",
        "stock": 4,
        "is_featured": True,
    },
]


def seed_products(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    if Product.objects.exists():
        return
    Product.objects.bulk_create(Product(**row) for row in PRODUCTS)


def remove_seed(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Product.objects.filter(slug__in=[row["slug"] for row in PRODUCTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("shop", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_products, remove_seed),
    ]
