# Setup guide: exam-prep demand test (about 1 hour of your time)

You must open the accounts yourself, because each one needs your identity, email and payment method. Do them in this order. Everything else is ready.

## 1. Choose the name (10 min)
Options, unchecked. Check each one before choosing:
- **LicenciaLista**
- **ContratistaPro CA**
- **Examen Contratista en Español**
- **Ruta a tu Licencia**

Avoid anything with "CSLB", "oficial", "estado" or "garantizado".

For each option:
1. Search the name on Google.
2. Search it in the USPTO trademark search at tmsearch.uspto.gov.
3. Confirm a `.com` domain is available.

## 2. Domain (10 min, about $12/year)
Buy the domain at a registrar such as Cloudflare Registrar, Porkbun or Namecheap. Decline the extras: privacy is usually free, and you don't need hosting or email bundles.

## 3. Stripe (20 min, free)
1. Sign up at stripe.com as a business based in Puerto Rico. Stripe supports PR as a US region.
2. Create a **Product**: "Curso de preparación – Ley y Negocios (español)", one-time price **$149**.
3. Create a **Payment Link** for it.
4. Under **After payment**, redirect the customer to `https://YOURDOMAIN/gracias.html`.
5. Turn on email receipts.
6. Send me the payment link and I'll put it in the page.

**Refund policy:** refund any request in full, with no questions. Refund everyone automatically if the course doesn't launch by the stated date.

## 4. Hosting the page (15 min, free)
Use **Cloudflare Pages** or **Netlify** (free tier): upload the folder with `index.html` and `gracias.html`. I prepare the final files once you send the name, domain, Stripe link and contact email.

## 5. Google Ads (20 min; the ad money is spent only when the campaign goes live)
1. Create the account at ads.google.com. Choose **Expert mode** and **create an account without a campaign**, so you aren't pushed into a default campaign.
2. Set billing and a **campaign budget cap**. See `ADS_PLAN.md`.
3. **Optional, $0 and useful right away:** use **Keyword Planner** (Tools → Keyword Planner) with the keywords in `ADS_PLAN.md`, location California, language Spanish and English. Send me the monthly searches and bid ranges. This shows the market size before any money is spent.

## 6. Final step: you approve the launch
I give you the final page and the campaign settings. You click "publish" and "enable".

**Spend ceiling: $400 on ads plus about $12–50 on the domain.**
