// Mark Talks Health: the short free-guide pages (/guide/heart, /guide/gut ...) that the comment-keyword DMs link to.
// POST { action: "send", guide, email, source?, anon?, utm? }  -> adds them to the list, tags them, emails the PDF link
// POST { action: "quiz", guide, email, score, band, answers? } -> tags + notes their short-quiz result (no email sent)
// Anyone can call it (anon key). The email is built here from fixed text, so nobody can use it to send their own words.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });
const SB_URL = Deno.env.get("SUPABASE_URL")!, SB_SERVICE = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const svc = { apikey: SB_SERVICE, Authorization: `Bearer ${SB_SERVICE}`, "Content-Type": "application/json" };
const env = (k: string) => (Deno.env.get(k) || "").trim();

const GUIDES: Record<string, { title: string; pdf: string; topic: string; quiz: string }> = {
  heart: { title: "What Really Drives Heart Disease", pdf: "/guides/heart-disease.pdf", topic: "heart", quiz: "heart health" },
  gut: { title: "The Gut Reset", pdf: "/guides/gut-health.pdf", topic: "gut", quiz: "gut health" },
  diabetes: { title: "Type 2 Diabetes Can Go Into Remission", pdf: "/guides/diabetes.pdf", topic: "blood sugar", quiz: "blood sugar" },
  "weight-loss": { title: "Why the Weight Keeps Coming Back", pdf: "/guides/weight-loss.pdf", topic: "weight loss", quiz: "weight" },
  cancer: { title: "4 in 10 Cancers Are Linked to Things We Can Change", pdf: "/guides/cancer.pdf", topic: "cancer prevention", quiz: "cancer risk" },
  kidney: { title: "The Silent Kidney Crisis", pdf: "/guides/kidney.pdf", topic: "kidney", quiz: "kidney health" },
  treats: { title: "5 Viral Treats, Made Healthy", pdf: "/guides/treats.pdf", topic: "treats", quiz: "cravings" },
  "protein-desserts": { title: "5 High-Protein Desserts", pdf: "/guides/protein-desserts.pdf", topic: "protein desserts", quiz: "protein" },
  "gut-desserts": { title: "5 Desserts Your Gut Will Love", pdf: "/guides/gut-desserts.pdf", topic: "gut-friendly desserts", quiz: "gut and fiber" },
};

const PACKS = new Set(["treats", "protein-desserts", "gut-desserts"]); // recipe packs, not one-page guides

function emailHtml(g: typeof GUIDES[string], slug: string, site: string, unsub: string) {
  const T = "#c0623f", INK = "#2b2724", MUT = "#6e6259", BG = "#f7f1e7", LINE = "#e7dccb";
  const pdf = `${site}${g.pdf}`;
  const quiz = `${site}/guide/${slug}?utm_source=email&utm_medium=guide&utm_campaign=${slug}#quiz`;
  return `<!doctype html><html><body style="margin:0;background:${BG};font-family:Helvetica,Arial,sans-serif;color:${INK}">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${BG}"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#fffcf7;border:1px solid ${LINE};border-radius:18px"><tr><td style="padding:28px 26px">
<div style="font-family:Georgia,serif;font-size:20px">Mark Talks <span style="color:${T}">Health</span></div>
<div style="font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:${T};margin-top:24px">Your free guide</div>
<h1 style="font-family:Georgia,serif;font-weight:normal;font-size:32px;line-height:1.15;margin:8px 0 14px">${g.title}</h1>
<p style="font-size:16px;line-height:1.55;margin:0 0 20px">${PACKS.has(slug) ? "Here they are. 5 recipes with the protein, fiber and calories worked out for every one." : "Here it is. One page, the studies that matter most, and what to actually do about it."}</p>
<p style="margin:0 0 26px"><a href="${pdf}" style="display:inline-block;background:${T};color:#fff;text-decoration:none;font-weight:bold;font-size:16px;padding:15px 28px;border-radius:999px">Open your free PDF</a></p>
<div style="padding:20px;background:#efe5d6;border-radius:14px">
<p style="margin:0 0 6px;font-weight:bold;font-size:16px">Haven't done the quiz yet?</p>
<p style="margin:0 0 12px;color:${MUT};font-size:15px;line-height:1.5">6 quick questions show where your ${g.quiz} stands and the 3 changes to start with.</p>
<a href="${quiz}" style="color:${T};font-weight:bold;font-size:15px">Take the 60 second quiz &rarr;</a></div>
<p style="color:${MUT};font-size:15px;line-height:1.5;margin:24px 0 0">Questions? Just reply to this email.<br>Mark</p>
<p style="color:#a8998b;font-size:11px;line-height:1.5;margin:24px 0 0">For education only, not medical advice. Talk to your doctor before changing your diet, exercise or medication. You're getting this because you asked for this guide on marktalkshealth.com.${unsub ? ` <a href="${unsub}" style="color:#a8998b">Unsubscribe</a>` : ""}</p>
</td></tr></table></td></tr></table></body></html>`;
}

async function addTags(email: string, tags: string[]) {
  const cur = await fetch(`${SB_URL}/rest/v1/mth_contacts?select=tags&email=eq.${encodeURIComponent(email)}`, { headers: svc });
  const old = cur.ok ? ((await cur.json())[0]?.tags || []) : [];
  await fetch(`${SB_URL}/rest/v1/mth_contacts?email=eq.${encodeURIComponent(email)}`, { method: "PATCH", headers: svc, body: JSON.stringify({ tags: [...new Set([...old, ...tags])] }) });
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  try {
    const b = await req.json().catch(() => ({}));
    const slug = String(b.guide || "");
    const g = GUIDES[slug];
    if (!g) return json({ error: "bad_guide" }, 400);
    const email = String(b.email || "").trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 254) return json({ error: "bad_email" }, 400);
    const anon = String(b.anon || "").slice(0, 64) || null;

    if (b.action === "quiz") {
      const band = ["low", "moderate", "high"].includes(String(b.band)) ? String(b.band) : "moderate";
      const score = Math.max(0, Math.min(100, Math.round(Number(b.score) || 0)));
      const ex = await fetch(`${SB_URL}/rest/v1/mth_contacts?select=email&email=eq.${encodeURIComponent(email)}`, { headers: svc });
      if (!ex.ok || !(await ex.json()).length) return json({ error: "unknown" }, 400);
      await addTags(email, [`guide-quiz-${slug}`, `${slug}-${band}`]);
      const lines = Array.isArray(b.answers) ? b.answers.slice(0, 10).map((x: unknown) => String(x).replace(/[<>]/g, "").slice(0, 160)).join("\n") : "";
      await fetch(`${SB_URL}/rest/v1/mth_notes`, { method: "POST", headers: svc, body: JSON.stringify({ email, body: `Guide quiz (${slug}): ${score}/100, ${band} concern.\n${lines}` }) });
      await fetch(`${SB_URL}/rest/v1/mth_events`, { method: "POST", headers: svc, body: JSON.stringify({ email, anon_id: anon, event: "quiz", page: `guide-${slug}` }) });
      return json({ ok: true });
    }

    // at most 3 guide emails per address per day
    const since = new Date(Date.now() - 864e5).toISOString();
    const c = await fetch(`${SB_URL}/rest/v1/mth_events?select=id&email=eq.${encodeURIComponent(email)}&event=eq.guide&created_at=gte.${since}`, { headers: svc });
    const recent = c.ok ? await c.json() : [];
    const utm = b.utm && typeof b.utm === "object" ? b.utm : null;
    await fetch(`${SB_URL}/rest/v1/rpc/mth_join`, { method: "POST", headers: svc, body: JSON.stringify({ p_email: email, p_name: null, p_source: `guide-${slug}`.slice(0, 40), p_anon: anon, p_utm: utm }) });
    await addTags(email, ["guide", `guide-${slug}`]);
    if (recent.length >= 3) return json({ ok: true, emailed: false, error: "rate_limited" });
    await fetch(`${SB_URL}/rest/v1/mth_events`, { method: "POST", headers: svc, body: JSON.stringify({ email, anon_id: anon, event: "guide", page: `guide-${slug}` }) });

    let emailed = false;
    const key = env("RESEND_API_KEY");
    if (key) {
      const site = (env("SITE_URL") || "https://marktalkshealth.com").replace(/\/$/, "");
      const t = await fetch(`${SB_URL}/rest/v1/mth_contacts?select=unsub_token,unsubscribed_at&email=eq.${encodeURIComponent(email)}`, { headers: svc });
      const row = t.ok ? (await t.json())[0] : null;
      const unsub = row?.unsub_token ? `${site}/unsubscribe?t=${row.unsub_token}` : "";
      const s = await fetch("https://api.resend.com/emails", {
        method: "POST", headers: { Authorization: "Bearer " + key, "Content-Type": "application/json" },
        body: JSON.stringify({
          from: env("RESEND_FROM") || "Mark Talks Health <mark@marktalkshealth.com>", to: [email], reply_to: "marktalkshealth@gmail.com",
          subject: `Your free guide: ${g.title}`, html: emailHtml(g, slug, site, unsub),
          ...(unsub ? { headers: { "List-Unsubscribe": `<${unsub}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" } } : {}),
        }),
      });
      emailed = s.ok;
      if (!s.ok) console.error("resend", s.status, await s.text());
    }
    return json({ ok: true, emailed });
  } catch (e) {
    console.error(e);
    return json({ error: "server" }, 500);
  }
});

