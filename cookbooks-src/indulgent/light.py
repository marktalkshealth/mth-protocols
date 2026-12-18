import sys, re, copy
sys.path.insert(0,'/home/claude/mth-protocols/cookbooks-src')
import nut
from books import COMFORT
# gluten-free swaps and cooking spray instead of butter / oil
nut.DB.update({'gf tortilla':(6,6,300),'gf bread':(5,5,250),'gf bun':(5,4,260),'turkey bacon':(30,0,226),'lean steak':(22,0,150),'spray':(0,0,0),'neufchatel':(9.2,0,253),'pepper jack':(24,0,370),'jalapeno':(0.9,2.8,29),'hash browns':(2,2.2,80),'swiss':(27,0,393),'ham':(17,0,110),'provolone':(26,0,350),'hot sauce':(0,0,10)})
SUB=[(r'high-fiber tortillas?',lambda m:'gluten-free high-fiber tortilla'+('s' if m.group(0).endswith('s') else '')),(r'whole grain bread','gluten-free bread'),(r'whole grain buns','gluten-free buns'),(r'rolled oats','certified gluten-free rolled oats')]
def gf(r):
    r=copy.deepcopy(r); out=[]
    for t,k,g in r['ings']:
        if not t: continue
        if k=='butter': t,k,g='A light coat of cooking spray','spray',0
        if k=='olive oil': t,k,g='A light coat of olive oil cooking spray','spray',0
        for a,b in SUB: t=re.sub(a,b,t)
        if k=='ww tortilla': k='gf tortilla'
        if k=='ww bread': k='gf bread' if 'bun' not in t else 'gf bun'
        out.append((t,k,g))
    r['ings']=out
    r['steps']=[re.sub(r'Spread the butter thinly on the outside\.','Mist the outside of the bread with cooking spray.',re.sub(r'(with|in) (the )?(2 tsp )?olive oil',r'\1 a light coat of cooking spray',s)) for s in r['steps']]
    return r
def R(name,serves,time,why,ings,steps,tip,photo): return dict(name=name,serves=serves,time=time,why=why,ings=ings,steps=steps,tip=tip,photo=photo)
NEW=[
R('Lighter Crunch Wrap',2,'20 min','The fast-food favorite with lean beef, a crispy corn tostada and a yogurt sour cream.',
 [('8 oz 93% lean ground beef (225 g)','lean beef',225),('1 tbsp taco seasoning','free',0),('2 large gluten-free high-fiber tortillas','gf tortilla',120),('2 corn tostada shells','corn tortilla',28),('1/3 cup shredded cheddar (40 g)','cheddar',40),('1/4 cup plain Greek yogurt','greek yogurt',60),('Shredded lettuce and diced tomato','lettuce',60),('Cooking spray','spray',0)],
 ['Brown the beef in a dry pan, then stir in the taco seasoning and a splash of water.','Lay out a tortilla. Layer beef, cheese, a tostada, yogurt, lettuce and tomato in the middle.','Fold the edges up and over the filling, pleating as you go, to seal it.','Mist a hot pan with spray and cook seam-side down 2 to 3 minutes a side until golden.'],
 'Warm the tortillas for 10 seconds first so they fold without cracking.','A hexagonal folded toasted tortilla wrap cut in half on a plate showing lean seasoned beef, melted cheese, a crispy tostada and lettuce, a hand lifting one half'),
R('Chicken Bacon Ranch Wrap',2,'15 min','Chicken, crispy turkey bacon and a Greek yogurt ranch, pressed in a hot pan.',
 [('1 1/2 cups cooked chicken, chopped (170 g)','cooked chicken',170),('4 slices turkey bacon, cooked crisp','turkey bacon',56),('1/3 cup shredded cheddar (40 g)','cheddar',40),('Ranch: 1/3 cup Greek yogurt, dill, garlic powder, lemon','greek yogurt',80),('2 large gluten-free high-fiber tortillas','gf tortilla',120),('Shredded lettuce','lettuce',40),('Cooking spray','spray',0)],
 ['Stir the ranch together and toss with the chicken.','Lay cheese down the middle of each tortilla, then chicken, bacon and lettuce.','Fold in the sides and roll up tightly.','Mist a pan with spray and cook seam-side down, turning, until golden on every side.'],
 'Cheese goes next to the tortilla so it melts and glues the wrap shut.','A golden toasted wrap cut in half on an angle on a plate showing chicken, crispy turkey bacon, melted cheddar and creamy ranch, a hand holding one half'),
R('Lighter Philly Cheesesteak Melt',2,'20 min','Thin lean steak, peppers and onions under melted provolone on gluten-free bread.',
 [('8 oz sirloin, sliced paper thin (225 g)','lean steak',225),('1 bell pepper, sliced','bell pepper',120),('1 small onion, sliced','onion',80),('2 slices provolone (40 g)','provolone',40),('4 slices gluten-free bread','gf bread',128),('Cooking spray','spray',0)],
 ['Mist a hot pan with spray and cook the pepper and onion 5 minutes.','Add the steak, season and cook 2 minutes until just browned.','Split into 2 piles and lay provolone over each to melt.','Mist the bread with spray, toast it in a second pan and pile on the steak and cheese.'],
 'Freeze the steak for 20 minutes and it slices paper thin.','A toasted sandwich cut in half on a plate filled with thin shaved steak, peppers and onions under melted provolone, a hand lifting one half'),
R('Loaded Hash Brown Waffle',2,'20 min','Crispy shredded potatoes pressed in the waffle iron with turkey bacon and cheddar inside.',
 [('3 cups frozen shredded hash browns, thawed and squeezed dry','hash browns',300),('2 eggs','egg',100),('3 slices turkey bacon, cooked and chopped','turkey bacon',42),('1/3 cup shredded cheddar (40 g)','cheddar',40),('Salt and garlic powder','free',0),('Cooking spray','spray',0),('Greek yogurt and chives to serve','greek yogurt',60)],
 ['Mix the potatoes, eggs, salt and garlic powder.','Mist the waffle iron with spray. Spread in half the potatoes, add half the bacon and cheese, and cover with a thin layer of potato.','Cook 10 to 12 minutes until deep golden. Repeat.','Top with Greek yogurt and chives.'],
 'Squeeze the potatoes dry in a towel. Wet potatoes steam instead of crisping.','A crispy golden hash brown waffle on a plate with a fork lifting one piece showing melted cheddar and bacon inside, Greek yogurt and chives on top'),
R('Hot Honey Chicken Sandwich',2,'25 min','An oat-crusted chicken breast from the air fryer with a little hot honey and crunchy pickles.',
 [('2 small chicken breasts, pounded thin (300 g)','chicken',300),('1 egg, beaten','egg',50),('1/2 cup certified gluten-free rolled oats, blitzed','oats',40),('Paprika, garlic powder, salt','free',0),('1 tbsp honey + 1 tsp hot sauce','honey',21),('2 gluten-free buns','gf bun',120),('Pickles and shredded lettuce','pickles',40),('Cooking spray','spray',0)],
 ['Dip the chicken in egg, then press into the oats and spices.','Mist with spray and air fry at 400 F for 12 to 14 minutes, flipping halfway.','Warm the honey and hot sauce and brush it over the hot chicken.','Build on the toasted buns with pickles and lettuce.'],
 'Pound the chicken thin so it cooks fast and stays juicy.','A tall crispy chicken sandwich on a toasted bun on a plate with a glossy hot honey glaze, pickles and lettuce, a hand pressing down on the bun'),
R('Jalapeno Popper Melt',1,'15 min','Light cream cheese, jalapeno, turkey bacon and pepper jack on crisp gluten-free bread.',
 [('2 slices gluten-free bread','gf bread',64),('2 tbsp light cream cheese','neufchatel',30),('1 jalapeno, seeded and diced','jalapeno',20),('2 slices turkey bacon, cooked and crumbled','turkey bacon',28),('1 slice pepper jack (20 g)','pepper jack',20),('2 oz sliced turkey breast (60 g)','deli turkey',60),('Cooking spray','spray',0)],
 ['Mix the cream cheese, jalapeno and bacon and spread on one slice.','Add the turkey and pepper jack and close the sandwich.','Mist the outside with cooking spray.','Cook with a lid on over medium-low heat, 3 to 4 minutes a side.'],
 'Leave a few jalapeno seeds in if you like it hot.','A golden grilled sandwich cut in half on a plate showing creamy jalapeno cream cheese, turkey and melted pepper jack, two hands pulling it apart'),
]
def emit(r):
    p,f,k=nut.calc(r['ings'],r['serves'])
    return '\n'.join(['T: '+r['name'],'M: Serves %d | %s'%(r['serves'],r['time']),'N: %d g protein | %d g fiber | %d cal'%(p,f,k),'W: '+r['why'],'I: '+'; '.join(t for t,_,_ in r['ings']),'S: '+'||'.join(r['steps']),'P: '+r['tip'],'F: '+r.get('photo') or ''])
PH={'Folded Smash Burger Tortilla Wrap':'A folded golden tortilla wrap cut in half and stacked on a plate showing a crispy thin beef patty, melted cheese, lettuce and pickles, a hand lifting one half','Crispy Cheesy Chicken Quesadilla':'Golden quesadilla wedges on a plate, one lifted by a hand with strings of melted cheese, black beans and chicken inside, a small bowl of salsa','Crispy Tortilla Pizza':'A thin crispy tortilla pizza cut into slices on a board with melted mozzarella, chicken, mushrooms and spinach, a hand lifting one slice','Chicken Caesar Wrap':'A chicken Caesar wrap cut in half on a plate showing sliced chicken, romaine and parmesan, a hand holding one half','Loaded Breakfast Burrito':'A breakfast burrito cut in half on a plate showing fluffy eggs, black beans, spinach and melted cheddar, a hand holding one half','Smash Burger Tacos':'Three small corn tortilla tacos on a plate with crispy smashed beef, melted cheddar, lettuce and pickles, a hand lifting one','Protein Grilled Cheese':'A golden grilled cheese cut in half on a plate, two hands pulling it apart with melted cheese and turkey inside','Cheeseburger Bowl':'A bowl of crisp lettuce, seasoned lean beef, tomato, pickles, cheddar and creamy burger sauce, a fork lifting one bite','Lean Beef and Lentil Sloppy Joes':'A saucy sloppy joe on a bun on a plate, a hand lifting it with the filling spilling a little','Chili-Loaded Sweet Potatoes':'A baked sweet potato split open on a plate loaded with turkey chili, black beans, Greek yogurt and cheddar, a spoon digging in','Crispy Oat-Crusted Chicken Tenders':'Golden crunchy chicken tenders on a plate, a hand dipping one into a small bowl of creamy burger sauce','High-Protein Mac and Cheese':'A bowl of creamy mac and cheese with broccoli, a fork lifting a cheesy bite with a cheese pull','Air Fryer Fries with Burger Sauce':'A pile of crispy golden air fryer fries on a plate, a hand dipping one fry into a small bowl of pink burger sauce','Sheet Pan Chicken Fajitas':'Sheet pan chicken fajitas with peppers and onions, a hand filling a corn tortilla with chicken and salsa'}
hdr='''KEY: light
SLUG: weight-loss-comfort-food
TITLE: Weight Loss Comfort Food
COVERTITLE: Weight Loss<br>Comfort Food
SUB: 20 Gluten-Free Burgers, Wraps, Melts and Fries Everyone Craves, Made High-Protein with No Butter
COLOR: #4F7A45
COVER: A golden folded smash burger tortilla wrap cut in half and stacked on a plate showing a crispy thin beef patty, melted cheese, lettuce and pickles, a hand lifting the top half
WELCOME: Most weight loss plans fail for one reason: people miss the food they love. So this book doesn't take it away.||These are the meals all over your feed right now: smash burger wraps, crunch wraps, quesadillas, grilled cheese, chicken sandwiches and fries. Each one is rebuilt with lean protein and more fiber.||Every recipe is gluten-free, and there is no butter anywhere. A light coat of cooking spray does the same job for a fraction of the calories.||Protein and fiber are what keep you full. Hit both at every meal and the cravings get quieter on their own.
TIPS: Pick a good gluten-free tortilla|Gluten-free tortillas vary a lot. Look for one with at least 4 g of fiber that folds without cracking, and warm it for 10 seconds first.||Spray, don't pour|A light coat of cooking spray gives you a golden, crispy outside with almost no calories. Butter and oil add up fast.||Check your oats|Oats are naturally gluten-free but are often processed next to wheat. Buy oats labelled certified gluten-free.||Greek yogurt is your secret sauce|Mix it with mustard, pickles, hot sauce or herbs for creamy sauces at a fraction of the calories.||The numbers are per serving|Protein, fiber and calories are worked out from standard values for each ingredient. Your brands will change them a little.
'''
chs=[]
names={'Wraps & Tortillas':'Wraps & Tortillas','Burgers, Bowls & Sandwiches':'Burgers, Melts & Sandwiches','Crispy & Cheesy':'Crispy & Cheesy'}
intro={'Wraps & Tortillas':'Fold it, press it and crisp it in a hot pan.','Burgers, Bowls & Sandwiches':'All the melt and crunch, on gluten-free bread with no butter.','Crispy & Cheesy':'Golden and crunchy from the air fryer, not the deep fryer.'}
chp={'Wraps & Tortillas':'Golden crispy gluten-free tortilla wraps and quesadillas cut in half on a butcher block counter showing melted cheese','Burgers, Bowls & Sandwiches':'Golden grilled sandwiches and melts cut in half on a butcher block counter','Crispy & Cheesy':'Crispy golden air fryer chicken tenders and fries on a butcher block counter with small bowls of dipping sauce'}
add={'Wraps & Tortillas':NEW[0:2],'Burgers, Bowls & Sandwiches':[NEW[2],NEW[5],NEW[4]],'Crispy & Cheesy':[NEW[3]]}
out=[hdr]
for ch,rs in COMFORT['chapters']:
    out.append('## %s | %s\nCH: %s\n'%(names[ch],intro[ch],chp[ch]))
    for r in rs:
        r=gf(r); r['photo']=PH[r['name']]; out.append(emit(r)+'\n')
    for r in add[ch]: out.append(emit(r)+'\n')
open('/home/claude/books/light.txt','w').write('\n'.join(out))
