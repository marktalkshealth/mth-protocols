-- Dec 17 2026: comment keyword RECIPE -> free "5 Viral Treats, Made Healthy" pack (guide/treats).
-- NOT applied. Mark switches keywords on himself (admin -> Social -> Auto-post & DMs), or says the word and Claude runs this.
insert into mth_dm_keywords (keyword, platforms, dm_text, public_reply, active, aliases)
values ('RECIPE', array['instagram','facebook','youtube'],
 'hey here''s your free recipe pack 5 Viral Treats Made Healthy https://marktalkshealth.com/guide/treats?utm_source=dm&utm_medium=social&utm_campaign=treats

just pop your email in and the recipes open right there (I''ll email you a copy too)',
 'just sent it to your DMs', false,
 array['recipes','recipe pls','recipe please','recipie','reciepe','cookbook','treats','the recipe']);
