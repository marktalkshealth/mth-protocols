# Nutrition per 100 g (protein g, fiber g, kcal). USDA-style typical values.
DB = {
 'oats': (13.2, 10.1, 379), 'oat flour': (13.2, 10.1, 379),
 'whey protein': (80, 1, 400),
 'greek yogurt': (10.3, 0, 59), 'cottage cheese': (11.8, 0, 84),
 'egg': (12.6, 0, 143), 'egg white': (10.9, 0, 52),
 'black beans': (8.9, 8.7, 132), 'chickpeas': (8.9, 7.6, 164), 'lentils': (9, 7.9, 116),
 'peanut butter': (25, 6, 588), 'almond butter': (21, 10, 614),
 'cocoa': (19.6, 33.2, 228), 'dark chocolate': (6, 8, 550),
 'chia': (16.5, 34.4, 486), 'flax': (18.3, 27.3, 534), 'pumpkin seeds': (30, 6, 559),
 'walnuts': (15.2, 6.7, 654), 'almond flour': (21.4, 10.7, 571),
 'banana': (1.1, 2.6, 89), 'dates': (1.8, 6.7, 277), 'apple': (0.3, 2.4, 52),
 'maple syrup': (0, 0, 260), 'honey': (0.3, 0.2, 304),
 'raspberries': (1.2, 6.5, 52), 'blueberries': (0.7, 2.4, 57), 'strawberries': (0.7, 2, 32), 'mixed berries': (0.9, 4, 48),
 'pumpkin': (1.1, 2.9, 34), 'sweet potato': (1.6, 3, 86), 'potato': (2, 2.2, 77),
 'milk': (3.3, 0, 50), 'almond milk': (0.4, 0.2, 15),
 'neufchatel': (9.2, 0, 253), 'mozzarella': (24, 0, 254), 'cheddar': (25, 0, 403), 'parmesan': (35.8, 0, 392),
 'lean beef': (20.9, 0, 152), 'lean turkey': (19.7, 0, 150), 'chicken': (22.5, 0, 120), 'cooked chicken': (31, 0, 165),
 'deli turkey': (17, 0, 104),
 'ww tortilla': (9.6, 6.3, 306), 'corn tortilla': (5.7, 6.3, 218), 'ww bread': (12.3, 6, 254), 'chickpea pasta': (23, 9, 339),
 'avocado': (2, 6.7, 160), 'olive oil': (0, 0, 884), 'coconut oil': (0, 0, 892), 'butter': (0.9, 0, 717),
 'tomato sauce': (1.3, 1.5, 29), 'salsa': (1.5, 1.9, 36), 'tomato': (0.9, 1.2, 18),
 'lettuce': (1.2, 2.1, 15), 'spinach': (2.9, 2.2, 23), 'onion': (1.1, 1.7, 40), 'bell pepper': (1, 2.1, 26),
 'mushrooms': (3.1, 1, 22), 'broccoli': (2.8, 2.6, 34), 'pickles': (0.3, 1, 12), 'ketchup': (1, 0.3, 100),
 'coffee': (0, 0, 1), 'free': (0, 0, 0),
}

def calc(ings, serves):
    p = f = k = 0
    for line, food, g in ings:
        if food is None: continue
        a = DB[food]
        p += a[0] * g / 100; f += a[1] * g / 100; k += a[2] * g / 100
    return round(p / serves), round(f / serves), round(k / serves / 10) * 10
