import json
import random

# --- 1. BUILDING BLOCKS ---
COLORS = ["red", "blue", "green", "black", "white", "navy", "cream", "charcoal", "burgundy", "olive", "teal"]
PATTERNS = ["solid", "striped", "floral", "polka dot", "geometric", "plaid", "abstract", "herringbone"]
WIDTHS_CM = [90, 110, 140, 150] # Standard metric fabric widths

# Description Templates
DESC_TEMPLATES = [
    "A {weight} {material} perfect for {use_case}. Features a {pattern} design in {color}.",
    "High-quality {color} {material} with a {weight} feel. Ideal for {season} {use_case} projects.",
    "Elegant {pattern} {material} suitable for {use_case}. Best used in {season}.",
    "Versatile {weight} {material} in a stunning {color} shade. Great for {use_case}."
]

# --- 2. MATERIAL RULES & PRICING ---
# Maps material -> valid attributes AND price range (min, max) per meter
MATERIAL_RULES = {
    "cotton": {
        "weights": ["lightweight", "medium", "heavy"],
        "seasons": ["summer", "spring", "all-season"],
        "use_cases": ["casual", "dress", "home-decor", "curtains"],
        "price_range": (5.00, 15.00)
    },
    "silk": {
        "weights": ["lightweight", "medium"],
        "seasons": ["summer", "spring", "all-season"],
        "use_cases": ["formal", "wedding", "dress", "home-decor"],
        "price_range": (25.00, 60.00)
    },
    "linen": {
        "weights": ["lightweight", "medium"],
        "seasons": ["summer", "spring"],
        "use_cases": ["casual", "dress", "suit", "curtains"],
        "price_range": (12.00, 28.00)
    },
    "wool": {
        "weights": ["medium", "heavy"],
        "seasons": ["winter", "autumn"],
        "use_cases": ["suit", "formal", "upholstery", "casual"],
        "price_range": (18.00, 45.00)
    },
    "polyester": {
        "weights": ["lightweight", "medium", "heavy"],
        "seasons": ["all-season"],
        "use_cases": ["casual", "home-decor", "curtains", "upholstery"],
        "price_range": (4.00, 12.00)
    },
    "velvet": {
        "weights": ["medium", "heavy"],
        "seasons": ["winter", "autumn"],
        "use_cases": ["formal", "home-decor", "upholstery", "dress"],
        "price_range": (15.00, 35.00)
    },
    "satin": {
        "weights": ["lightweight", "medium"],
        "seasons": ["all-season"],
        "use_cases": ["formal", "wedding", "dress"],
        "price_range": (10.00, 25.00)
    },
    "chiffon": {
        "weights": ["lightweight"],
        "seasons": ["summer", "spring"],
        "use_cases": ["dress", "wedding", "formal"],
        "price_range": (8.00, 20.00)
    },
    "denim": {
        "weights": ["medium", "heavy"],
        "seasons": ["all-season"],
        "use_cases": ["casual", "upholstery"],
        "price_range": (10.00, 22.00)
    },
    "tweed": {
        "weights": ["heavy"],
        "seasons": ["winter", "autumn"],
        "use_cases": ["suit", "formal", "upholstery"],
        "price_range": (20.00, 50.00)
    }
}

# --- 3. GENERATION LOGIC ---
def generate_catalog(num_products=100):
    catalog = []
    materials_list = list(MATERIAL_RULES.keys())

    for i in range(1, num_products + 1):
        # 1. Basic Selection
        mat_name = random.choice(materials_list)
        rules = MATERIAL_RULES[mat_name]
        
        # 2. Apply Rules (Pick valid attributes for this specific material)
        weight = random.choice(rules["weights"])
        
        # Select single items, then wrap in list as requested
        selected_season = random.choice(rules["seasons"])
        selected_use_case = random.choice(rules["use_cases"])
        
        # 3. Random Attributes (Independent of material rules)
        color = random.choice(COLORS)
        pattern = random.choice(PATTERNS)
        width = random.choice(WIDTHS_CM)
        stock = random.randint(0, 500)
        
        # 4. Price Logic (Random float within the material's price range)
        min_p, max_p = rules["price_range"]
        price = round(random.uniform(min_p, max_p), 2)

        # 5. Smart Name & Description Generation
        # Title Case for name display only, but data fields remain lowercase
        display_name = f"Premium {color.title()} {mat_name.title()}"
        if pattern != "solid":
            display_name = f"{pattern.title()} {display_name}"

        desc_text = random.choice(DESC_TEMPLATES).format(
            weight=weight,
            material=mat_name,
            use_case=selected_use_case,
            pattern=pattern,
            color=color,
            season=selected_season
        )

        # 6. Build Object
        item = {
            "name": display_name,
            "material": mat_name,
            "price": price,
            "weight": weight,
            "season": [selected_season],       # Now an array
            "use_case": [selected_use_case],   # Now an array
            "pattern": pattern,                # Lowercase
            "color": color,                    # Lowercase
            "width_cm": width,                 # Renamed
            "stock_meters": stock,             # Renamed
            "image_path": f"data/images/{i:03d}.png",
            "description": desc_text
        }
        
        catalog.append(item)

    return catalog

# --- 4. EXECUTION ---
if __name__ == "__main__":
    print("Generating catalog...")
    final_data = generate_catalog(100)
    
    filename = "catalog.json"
    with open(filename, "w") as f:
        json.dump(final_data, f, indent=2)
        
    print(f"Success! Generated {len(final_data)} items in '{filename}'.")
    
    # Preview the first item to verify structure
    print("\nSample Item:")
    print(json.dumps(final_data[0], indent=2))
