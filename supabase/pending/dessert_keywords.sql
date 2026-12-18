-- Dec 18 2026: one free recipe pack per dessert cookbook. NOT applied.
-- Mark switches keywords on himself (admin -> Social -> Auto-post & DMs), or says the word and Claude runs this.
-- PROTEIN -> guide/protein-desserts -> The High-Protein Dessert Book
-- FIBER   -> guide/gut-desserts     -> Gut-Friendly Desserts
insert into mth_dm_keywords (keyword, platforms, dm_text, public_reply, active, aliases)
values ('PROTEIN', array['instagram','facebook','youtube'],
 'hey here''s your free recipe pack 5 High-Protein Desserts https://marktalkshealth.com/guide/protein-desserts?utm_source=dm&utm_medium=social&utm_campaign=protein-desserts

just pop your email in and the recipes open right there (I''ll email you a copy too)',
 'just sent it to your DMs', false,
 array['protien','protein pls','protein please','protein dessert','protein desserts']),
('FIBER', array['instagram','facebook','youtube'],
 'hey here''s your free recipe pack 5 Desserts Your Gut Will Love https://marktalkshealth.com/guide/gut-desserts?utm_source=dm&utm_medium=social&utm_campaign=gut-desserts

just pop your email in and the recipes open right there (I''ll email you a copy too)',
 'just sent it to your DMs', false,
 array['fibre','fiber pls','fiber please','gut dessert','gut desserts','gluten free']);
