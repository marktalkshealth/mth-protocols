// Mark Talks Health: start a Stripe Checkout for a protocol.
// POST { product: "gut", return_base: "https://…/", embedded?: true }  (signed in or not: guests buy first, the account is made after payment)
// Returns { url } (full-page Stripe), { client_secret } (pop-up Stripe on our page), or { already: true } if they own it.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const PRODUCTS: Record<string, { name: string; cents: number; desc: string; sales: string; back?: string; image?: string }> = {
  gut: { name: "The Gut Health Protocol", cents: 9700, desc: "Personalised healing app, 7-part course and ebooks. Lifetime access.", sales: "gut.html" },
  sugar: { name: "The Diabetes Protocol", cents: 9700, desc: "Personalised healing app, 7-part course and ebooks. Lifetime access.", sales: "diabetes.html" },
  glp1: { name: "The GLP-1 Weight Loss Protocol", cents: 9700, desc: "Personalised app, 7-part course and ebooks. Lifetime access.", sales: "glp1.html" },
  total: { name: "The Total Body Healing System", cents: 19700, desc: "Mark's signature 7-step healing system: personalised whole-body healing app, full video course and ebooks. Lifetime access.", sales: "total.html" },
  // Cookbooks (PDF). return_base is https://marktalkshealth.com/cookbooks/ ; they come back to thanks.html there.
  "book-cancer": { name: "The Anti-Cancer Diet (PDF cookbook)", cents: 1900, desc: "44 high-protein recipes, a photo for every recipe, the study behind every chapter and a 7-day meal plan. Instant PDF download.", sales: "anti-cancer-diet", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/anti-cancer/cover.jpg" },
  "book-heart": { name: "The Heart Disease Diet (PDF cookbook)", cents: 1900, desc: "44 high-protein recipes built on the foods heart research keeps pointing to, a photo for every recipe and a 7-day meal plan. Instant PDF download.", sales: "heart-disease-diet", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/heart/cover.jpg" },
  "book-sugar": { name: "The Diabetes Diet (PDF cookbook)", cents: 1900, desc: "44 high-protein, low-spike recipes for steady blood sugar, a photo for every recipe and a 7-day meal plan. Instant PDF download.", sales: "diabetes-diet", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/sugar/cover.jpg" },
  "book-gut": { name: "The Gut Healing Diet (PDF cookbook)", cents: 1900, desc: "44 high-protein recipes to feed your good bacteria, a photo for every recipe and a 7-day meal plan. Instant PDF download.", sales: "gut-healing-diet", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/gut/cover.jpg" },
  "book-glp1": { name: "The GLP-1 High-Protein Diet (PDF cookbook)", cents: 1900, desc: "44 small, protein-packed recipes to protect your muscle, a photo for every recipe and a 7-day meal plan. Instant PDF download.", sales: "glp1-high-protein-diet", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/glp1/cover.jpg" },
  "book-protein": { name: "The High-Protein Dessert Book (PDF cookbook)", cents: 1200, desc: "17 indulgent desserts with at least 15 g of protein per serving, with protein, fiber and calories on every recipe. Instant PDF download.", sales: "high-protein-desserts", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/protein/cover.jpg" },
  "book-fiber": { name: "Gut-Friendly Desserts (PDF cookbook)", cents: 1200, desc: "16 gluten-free desserts with at least 5 g of fiber per serving, made with oats, beans, seeds and fruit. Instant PDF download.", sales: "gut-friendly-desserts", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/fiber/cover.jpg" },
  "book-comfort": { name: "Weight Loss Comfort Food (PDF cookbook)", cents: 1200, desc: "20 gluten-free burgers, wraps, melts and fries made high-protein with cooking spray instead of butter, a photo for every recipe, with protein, fiber and calories on every one. Instant PDF download.", sales: "weight-loss-comfort-food", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/comfort/cover.jpg" },
  "book-desserts": { name: "Over-the-Top Desserts (PDF cookbook)", cents: 1900, desc: "44 stuffed cookies, fudgy brownies, pancake towers, cinnamon rolls and easy viral treats, with a photo for every recipe. Instant PDF download.", sales: "over-the-top-desserts", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/over-desserts/cover.jpg" },
  "book-savory": { name: "Over-the-Top Comfort Food (PDF cookbook)", cents: 1900, desc: "31 crispy wraps, smash burgers, three-cheese melts, waffle iron hacks and fried favorites, with a photo for every recipe. Instant PDF download.", sales: "over-the-top-comfort-food", back: "thanks.html", image: "https://marktalkshealth.com/media/cookbooks/over-comfort/cover.jpg" },
};
const OK_HOSTS = ["raw.githack.com", "marktalkshealth.github.io", "marktalkshealth.com", "www.marktalkshealth.com", "mth-site.pages.dev", "localhost", "127.0.0.1"];
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

const SB_URL = Deno.env.get("SUPABASE_URL")!;
const SB_ANON = Deno.env.get("SUPABASE_ANON_KEY")!;
const SB_SERVICE = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;

async function member(req: Request) {
  const auth = req.headers.get("Authorization") || "";
  const r = await fetch(`${SB_URL}/auth/v1/user`, { headers: { apikey: SB_ANON, Authorization: auth } });
  if (!r.ok) return null;
  const u = await r.json();
  return u && u.id ? { id: u.id as string, email: (u.email || "") as string } : null;
}
function stripeKey(): { key?: string; err?: string } {
  const key = (Deno.env.get("STRIPE_SECRET_KEY") || "").trim();
  if (!key) return { err: "stripe_not_configured" };
  // Safety: live payments stay off until ALLOW_LIVE=true is added on purpose.
  if (/^(sk|rk)_live_/.test(key) && Deno.env.get("ALLOW_LIVE") !== "true") return { err: "live_key_blocked" };
  return { key };
}
async function owns(uid: string, product: string) {
  const r = await fetch(`${SB_URL}/rest/v1/mth_enrollments?select=id&user_id=eq.${uid}&product=eq.${product}&active=eq.true`,
    { headers: { apikey: SB_SERVICE, Authorization: `Bearer ${SB_SERVICE}` } });
  const rows = r.ok ? await r.json() : [];
  return rows.length > 0;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  try {
    const me = await member(req);   // null for a guest
    const body = await req.json().catch(() => ({}));
    const product = String(body.product || "gut");
    const P = PRODUCTS[product];
    if (!P) return json({ error: "unknown_product" }, 400);
    let base: URL;
    try { base = new URL(String(body.return_base || "")); } catch { return json({ error: "bad_return" }, 400); }
    if (!OK_HOSTS.includes(base.hostname) || (base.protocol !== "https:" && base.hostname !== "localhost" && base.hostname !== "127.0.0.1")) return json({ error: "bad_return" }, 400);
    if (!base.pathname.endsWith("/")) base.pathname = base.pathname.replace(/[^/]*$/, "");
    if (me && (await owns(me.id, product))) return json({ already: true });
    const sk = stripeKey();
    if (sk.err) return json({ error: sk.err }, 503);

    const f = new URLSearchParams();
    f.set("mode", "payment");
    f.set("line_items[0][quantity]", "1");
    f.set("line_items[0][price_data][currency]", "usd");
    f.set("line_items[0][price_data][unit_amount]", String(P.cents));
    f.set("line_items[0][price_data][product_data][name]", P.name);
    f.set("line_items[0][price_data][product_data][description]", P.desc);
    if (P.image) f.set("line_items[0][price_data][product_data][images][0]", P.image);
    f.set("metadata[product]", product);
    if (me) {
      f.set("client_reference_id", me.id);
      if (me.email) f.set("customer_email", me.email);
      f.set("metadata[user_id]", me.id);
    } else {
      f.set("metadata[guest]", "1");   // Stripe asks for the email; the account is created from it after payment
    }
    f.set("allow_promotion_codes", "true");
    const back = new URL(P.back || "welcome.html", base).href + "?p=" + product + "&session_id={CHECKOUT_SESSION_ID}";
    const embedded = body.embedded === true;   // Stripe's form in a popup on our page instead of a redirect
    if (embedded) { f.set("ui_mode", "embedded"); f.set("return_url", back); }
    else { f.set("success_url", back); f.set("cancel_url", new URL(P.sales, base).href + "?checkout=cancelled#checkout"); }
    const r = await fetch("https://api.stripe.com/v1/checkout/sessions", {
      method: "POST", body: f,
      headers: { Authorization: `Bearer ${sk.key}`, "Content-Type": "application/x-www-form-urlencoded" },
    });
    const s = await r.json();
    if (!r.ok) { console.error("stripe", s); return json({ error: "stripe_error", message: s?.error?.message || "" }, 502); }
    if (embedded) return json({ client_secret: s.client_secret, test: !s.livemode });
    return json({ url: s.url, test: !s.livemode });
  } catch (e) {
    console.error(e);
    return json({ error: "server" }, 500);
  }
});

