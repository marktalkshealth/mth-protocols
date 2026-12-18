import build
B=build.BOOKS
def find(t):
    for k,b in B.items():
        for c in b['chapters']:
            for r in c['recipes']:
                if r['title']==t: return r
    raise SystemExit('missing '+t)
def emit(r):
    return '\n'.join(['T: '+r['title'],'M: %s | %s'%(r['yield'],r['time']),'W: '+r['why'],'I: '+'; '.join(r['ings']),'S: '+'||'.join(r['steps']),'P: '+r['tip'],'F: '+r['photo']])
def write(fn,head,chs):
    out=[head.strip(),'']
    for name,intro,ph,titles in chs:
        out+=['## %s | %s'%(name,intro),'CH: '+ph,'']
        for t in titles: out+=[emit(find(t)),'']
    open(fn,'w').write('\n'.join(out))
DES=[
('Giant Stuffed Cookies','Thick bakery cookies with something melted hiding in the middle.',B['cookies']['chapters'][0]['photo'],
 ['Brown-Butter Chocolate Chip Cookies','Oreo-Stuffed Chocolate Chip Cookies','Peanut Butter Cup Stuffed Fudge Cookies','Biscoff Cookie Butter Lava Cookies','Nutella-Stuffed Double Fudge Cookies','Caramel-Stuffed Oatmeal Chocolate Chip Cookies','Red Velvet Cheesecake Cookies','Campfire S\'mores Stuffed Cookies','Brown-Butter Oatmeal Cream Pies','Salted Caramel Pretzel Kitchen Sink Cookies']),
('Brownies & Bars','One pan, a few layers and a filling that shows when you cut it.',B['cookies']['chapters'][1]['photo'],
 ['3-Layer Cookie, Oreo and Brownie Bars','Peanut Butter Cup Fudge Brownies','Biscoff Swirl Cheesecake Brownies','S\'mores Brownies','Salted Caramel Pretzel Brownies','Nutella-Stuffed Fudge Bars','Loaded Rice Krispies Treats']),
('Pancakes, Waffles & French Toast','Tall stacks, stuffed centers and sauce running down the sides.',B['pancakes']['chapters'][0]['photo'],
 ['Oreo Cookies and Cream Stuffed Pancakes','Peanut Butter Cup Pancake Tower','Cinnamon Roll Swirl Pancakes','Biscoff Lava Pancakes','Birthday Cake Funfetti Stack','Chocolate Chip Cookie Dough Pancakes','Nutella-Stuffed Brioche French Toast','Churro French Toast Bites','Cookies and Cream Stuffed Waffles']),
('Cinnamon Rolls & Banana Bread','Gooey rolls and loaded loaves. Homemade dough or the grocery store shortcut.',B['rolls']['chapters'][0]['photo'],
 ['Classic Heavy-Cream Cinnamon Rolls','Oreo Cookies and Cream Cinnamon Rolls','Biscoff Cookie Butter Cinnamon Rolls','Caramel Pecan Sticky Buns','Brownie-Bottom Cinnamon Rolls','Nutella Swirl Banana Bread','Peanut Butter Cup Banana Bread','Cinnamon Roll Banana Bread']),
('Easy Treats & Showstoppers','Air fryer, mug and no-bake treats, plus the big ones for birthdays.',B['easy']['chapters'][0]['photo'],
 ['Air Fryer Fried Oreos','S\'mores Dip Skillet','Cinnamon Sugar Donut Holes','2-Ingredient Oreo Mug Cake','Edible Cookie Dough Jars','No-Bake Oreo Cheesecake Jars','Dubai Chocolate Pistachio Cups','Oreo Cookies and Cream Freakshake','Hot Fudge Brownie Sundae Skillet','Giant Cookie Dessert Pizza']),
]
SAV=[
('Wraps, Tortillas & Burgers','Fold it, press it and crisp it in a pan.',B['cheesy']['chapters'][0]['photo'],
 ['Folded Smash Burger Tortilla Wrap','Crispy Smashed Cheeseburger Tacos','Crispy Crunch Wrap','Crispy Cheesy Chicken Quesadilla','Cheesy Garlic Butter Tortilla','Pepperoni Pizza Quesadilla','Chicken Bacon Ranch Wrap','Classic Patty Melt']),
('Grilled Cheese & Panini','Good bread, three cheeses and a patient pan. No panini press needed.',B['stuffed']['chapters'][1]['photo'],
 ['The Ultimate Three-Cheese Grilled Cheese','Parmesan Crusted Grilled Cheese','Jalapeno Popper Grilled Cheese','Garlic Bread Grilled Cheese','Mozzarella Stick Grilled Cheese','French Onion Grilled Cheese','Philly Cheesesteak Melt','Three-Cheese Pizza Panini','Chicken Bacon Ranch Melt','Cuban Panini','Meatball Sub Panini']),
('Waffle Iron Hacks','Press it in the waffle iron: crisp outside, melted inside.',B['stuffed']['chapters'][0]['photo'],
 ['Three-Cheese Waffled Grilled Cheese','Loaded Hash Brown Waffle','Crispy Chicken and Waffle Sandwich','Pepperoni Pizza Waffles','Breakfast Stuffed Waffle','Crispy Mac and Cheese Waffles']),
('Crispy & Fried','Golden, crunchy and worth the napkins.',B['cheesy']['chapters'][2]['photo'],
 ['Extra-Crispy Chicken Tenders','Hot Honey Fried Chicken Sandwich','Loaded Bacon Cheese Fries','Crispy Mac and Cheese Bites','Fried Mozzarella Sandwich','Fried Monte Cristo Sandwich']),
]
write('desserts.txt','''KEY: desserts
SLUG: over-the-top-desserts
TITLE: Over-the-Top Desserts
COVERTITLE: Over-the-Top<br>Desserts
SUB: 44 Stuffed Cookies, Fudgy Brownies, Pancake Towers, Cinnamon Rolls and Easy Viral Treats
COLOR: #A65A2E
COVER: '''+B['cookies']['cover']+'''
WELCOME: '''+'||'.join(['These are the desserts people stop scrolling for: cookies broken open with something melted inside, pancakes with sauce running down the sides, cinnamon rolls pulled out of the pan.','Every one is a real, normal recipe. Real butter, real sugar, real chocolate. They are treats for birthdays, holidays and weekends, made to share.','Nothing here needs special equipment. A bowl, a pan and an oven or air fryer will get you through the whole book.'])+'''
TIPS: '''+'||'.join('|'.join(t) for t in B['cookies']['tips'][:3]+[B['rolls']['tips'][0],B['easy']['tips'][0]]),DES)
write('savory.txt','''KEY: savory
SLUG: over-the-top-comfort-food
TITLE: Over-the-Top Comfort Food
COVERTITLE: Over-the-Top<br>Comfort Food
SUB: 31 Crispy Wraps, Smash Burgers, Three-Cheese Melts, Waffle Iron Hacks and Fried Favorites
COLOR: #B8862B
COVER: '''+B['cheesy']['cover']+'''
WELCOME: '''+'||'.join(['This is the savory side of my kitchen: the wraps, burgers, melts and crispy bites everyone wants the second they see them.','Every recipe has one small trick that makes it better than the usual version: mayo on the outside of the bread, a cheese crust fried right in the pan, three cheeses instead of one.','These are the full, normal versions. If you want the lighter ones, gluten-free and made with a little cooking spray instead of butter, they are in Weight Loss Comfort Food.'])+'''
TIPS: '''+'||'.join('|'.join(t) for t in B['cheesy']['tips'][:4]+[B['stuffed']['tips'][0]]),SAV)
