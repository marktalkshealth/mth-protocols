// Mark Talks Health: email a cookbook buyer their download (once per checkout).
// Used by mth-confirm and mth-stripe-webhook right after the purchase is granted.
// Sends through Resend (RESEND_API_KEY; RESEND_FROM optional). The link is a 7-day signed URL to the
// private course-files bucket, plus a permanent link to "My cookbooks" on the site.
const SB_URL = Deno.env.get("SUPABASE_URL")!;
const SB_SERVICE = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const env = (k: string) => (Deno.env.get(k) || "").trim();
const SITE = env("SITE_URL") || "https://marktalkshealth.com";

export const BOOKS: Record<string, { name: string; file: string; cover: string }> = {
  "book-cancer": { name: "The Anti-Cancer Diet", file: "book-cancer/The-Anti-Cancer-Diet.pdf", cover: "/media/cookbooks/anti-cancer/cover.jpg" },
  "book-glp1": { name: "The GLP-1 High-Protein Diet", file: "book-glp1/The-GLP-1-High-Protein-Diet.pdf", cover: "/media/cookbooks/glp1/cover.jpg" },
  "book-gut": { name: "The Gut Healing Diet", file: "book-gut/The-Gut-Healing-Diet.pdf", cover: "/media/cookbooks/gut/cover.jpg" },
  "book-heart": { name: "The Heart Healing Diet", file: "book-heart/The-Heart-Healing-Diet.pdf", cover: "/media/cookbooks/heart/cover.jpg" },
  "book-sugar": { name: "The Blood Sugar Diet", file: "book-sugar/The-Blood-Sugar-Diet.pdf", cover: "/media/cookbooks/sugar/cover.jpg" },
  "book-protein": { name: "The High-Protein Dessert Book", file: "book-protein/The-High-Protein-Dessert-Book.pdf", cover: "/media/cookbooks/protein/cover.jpg" },
  "book-fiber": { name: "Gut-Friendly Desserts", file: "book-fiber/Gut-Friendly-Desserts.pdf", cover: "/media/cookbooks/fiber/cover.jpg" },
  "book-comfort": { name: "Weight Loss Comfort Food", file: "book-comfort/Weight-Loss-Comfort-Food.pdf", cover: "/media/cookbooks/comfort/cover.jpg" },
  "book-desserts": { name: "Over-the-Top Desserts", file: "book-desserts/Over-the-Top-Desserts.pdf", cover: "/media/cookbooks/over-desserts/cover.jpg" },
  "book-savory": { name: "Over-the-Top Comfort Food", file: "book-savory/Over-the-Top-Comfort-Food.pdf", cover: "/media/cookbooks/over-comfort/cover.jpg" },
};
const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));

export async function deliverBook(product: string, email: string, session: string, name?: string | null) {
  const B = BOOKS[product];
  if (!B || !email || !env("RESEND_API_KEY")) return { sent: false, why: "skip" };
  // claim the delivery for this checkout, so mth-confirm and the webhook never both send it
  const svc = { apikey: SB_SERVICE, Authorization: `Bearer ${SB_SERVICE}`, "Content-Type": "application/json", Prefer: "return=representation" };
  const c = await fetch(`${SB_URL}/rest/v1/mth_enrollments?stripe_session=eq.${encodeURIComponent(session)}&delivered_at=is.null&select=id`,
    { method: "PATCH", headers: svc, body: JSON.stringify({ delivered_at: new Date().toISOString() }) });
  const rows = c.ok ? await c.json() : [];
  if (!rows.length) return { sent: false, why: "already" };
  let link = SITE + "/cookbooks/#mine";
  try {
    const s = await fetch(`${SB_URL}/storage/v1/object/sign/course-files/${B.file}`, { method: "POST", headers: { apikey: SB_SERVICE, Authorization: `Bearer ${SB_SERVICE}`, "Content-Type": "application/json" }, body: JSON.stringify({ expiresIn: 7 * 24 * 3600 }) });
    const j = await s.json();
    const p = j.signedURL || j.signedUrl;
    if (s.ok && p) link = SB_URL + "/storage/v1" + p + "&download=" + encodeURIComponent(B.name + " - Mark Talks Health.pdf");
  } catch (_) { /* fall back to the account link */ }
  const first = (name || "").trim().split(/\s+/)[0];
  const html = `<!doctype html><html><body style="margin:0;background:#f6f3ec;font-family:Helvetica,Arial,sans-serif;color:#1c1c1a">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f3ec;padding:32px 12px"><tr><td align="center">
<table role="presentation" width="560" cellpadding="0" cellspacing="0" style="max-width:560px;background:#ffffff;border-radius:16px;padding:36px 32px">
<tr><td align="center"><img src="${SITE}${B.cover}" width="150" alt="${esc(B.name)}" style="display:block;width:150px;border-radius:3px;margin:0 auto 24px"></td></tr>
<tr><td style="font-size:12px;letter-spacing:3px;text-transform:uppercase;color:#4f7a45;font-weight:bold;text-align:center">Your cookbook is ready</td></tr>
<tr><td style="font-family:Georgia,serif;font-size:28px;line-height:1.2;text-align:center;padding:10px 0 16px">${esc(B.name)}</td></tr>
<tr><td style="font-size:16px;line-height:1.6;color:#3a3a36">${first ? "Hi " + esc(first) + "," : "Hi there,"}<br><br>Thank you for getting ${esc(B.name)}. Your PDF is ready to download below. Save it to your phone, tablet or computer, or print your favorite recipes.</td></tr>
<tr><td align="center" style="padding:26px 0"><a href="${link}" style="display:inline-block;background:#4f7a45;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:15px 30px;border-radius:999px">Download my cookbook</a></td></tr>
<tr><td style="font-size:14px;line-height:1.6;color:#6b6a64">This download link works for 7 days. Your cookbook is also saved to your Mark Talks Health account, so you can download it again any time at <a href="${SITE}/cookbooks/" style="color:#4f7a45">marktalkshealth.com/cookbooks</a> (sign in with this email).<br><br>Happy cooking,<br>Mark</td></tr>
<tr><td style="font-size:12px;line-height:1.5;color:#9c9a92;padding-top:26px;border-top:1px solid #e8e5dd">For education only, not medical advice. Questions or a refund within 30 days? Just reply to this email.</td></tr>
</table></td></tr></table></body></html>`;
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: "Bearer " + env("RESEND_API_KEY"), "Content-Type": "application/json", "Idempotency-Key": "book-" + session },
    body: JSON.stringify({ from: env("RESEND_FROM") || "Mark Talks Health <mark@marktalkshealth.com>", to: [email], reply_to: env("REPLY_TO") || "marktalkshealth@gmail.com",
      subject: "Your cookbook: " + B.name, html }),
  });
  if (!r.ok) {   // let a later call try again
    await fetch(`${SB_URL}/rest/v1/mth_enrollments?stripe_session=eq.${encodeURIComponent(session)}`, { method: "PATCH", headers: svc, body: JSON.stringify({ delivered_at: null }) });
    return { sent: false, why: "resend " + r.status + " " + (await r.text()).slice(0, 120) };
  }
  return { sent: true };
}
