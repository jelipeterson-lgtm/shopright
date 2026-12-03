# ShopRight — Project Documentation

Read this file at the start of every session. This is the comprehensive reference for the entire project.

*Last updated: October 4, 2026*

---

## Git Rules

1. **Claude Code owns ALL git operations** — never ask Eli to open a second Terminal or run git manually.
2. **Always run `rm -f .git/index.lock`** before any git operation.
3. **Always `git pull --rebase origin main`** before `git push`.
4. **Never run git commands in the background** — run them synchronously and wait for completion.
5. **If push fails, fix it inside Claude Code only** — do not ask Eli to intervene.

---

## Project Overview

**ShopRight** is a web app for secret shoppers contracted to Smart Circle International. It runs in Chrome on any device (iPhone, Android, Chromebook, Windows, Mac). It replaces a manual workflow of Google Forms and spreadsheets with structured vendor assessment entry, AI-powered review, automatic weekly Shop File generation, and automatic monthly Invoice generation.

**Business**: Eli Peterson Consulting LLC
**Product Owner**: Eli Peterson (j.eli.peterson@gmail.com)
**Primary User**: Kelsey Peterson — Portland Metro / Pacific NW region
**Client Company**: Smart Circle International, LLC — Newport Beach, CA

---

## Live URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **App (Frontend)** | https://shopright-jet.vercel.app | Main app — login, assessments, reports |
| **Landing Page** | https://shopright-jet.vercel.app/ | Eli Peterson Consulting LLC landing page |
| **API (Backend)** | https://shopright-api.onrender.com | FastAPI backend |
| **API Health Check** | https://shopright-api.onrender.com/health | Verify backend is running |
| **API Memory Check** | https://shopright-api.onrender.com/debug/memory | Live RSS, peak, headroom — no Render login needed |
| **GitHub Repo** | https://github.com/jelipeterson-lgtm/shopright | Source code (monorepo) |

---

## External Accounts & Dashboards

| Service | Dashboard URL | Account | Purpose |
|---------|--------------|---------|---------|
| **Vercel** | vercel.com/dashboard | jelipeterson-7076s-projects | Frontend hosting, auto-deploys from GitHub |
| **Render** | dashboard.render.com | Eli's account | Backend hosting, auto-deploys from GitHub |
| **Supabase** | supabase.com/dashboard | Project: shopright | PostgreSQL database + Auth |
| **Stripe** | dashboard.stripe.com | Eli Peterson Consulting LLC | Payments, subscriptions |
| **Stripe Test Mode** | dashboard.stripe.com/test | Same account | Test payments (use `4242 4242 4242 4242`) |
| **Resend** | resend.com/emails | Eli's account | Email delivery (weekly Shop Files only — invoice email removed) |
| **Dropbox** | dropbox.com | ShopRight-Config folder | Store directory + Excel templates |
| **GitHub** | github.com/jelipeterson-lgtm | jelipeterson-lgtm | Version control |
| **Anthropic** | console.anthropic.com | Per-user | AI review API keys (user's own account) |
| **HERE Maps** | developer.here.com | Eli's account | Route optimization Matrix Routing v8 — primary (traffic-aware) |
| **OpenRouteService** | openrouteservice.org | Eli's account | Route optimization Distance Matrix API — fallback if HERE fails |

---

## Tech Stack

| Layer | Technology | Where It Runs | Cost |
|---|---|---|---|
| Frontend | React 19 + Tailwind CSS v4 + Vite | Vercel (free tier) | $0 |
| Backend | Python FastAPI + Uvicorn | Render (free tier) | $0 |
| Database | PostgreSQL | Supabase (free tier, 500MB) | $0 |
| Auth | Supabase Auth (email + password) | Supabase | $0 |
| Excel output | openpyxl (Python) | Render backend | $0 |
| Email | Resend | External | Free (3k/mo) |
| Voice input | Web Speech API | Chrome browser | $0 |
| AI review | Anthropic Claude API (Haiku) via direct httpx — no SDK | Render backend | User's own key |
| AI help chat | Anthropic Claude API (Haiku) via direct httpx — no SDK | Render backend | User's own key |
| Route optimization | HERE Maps Matrix Routing v8 (primary) + OpenRouteService (fallback) | Render backend | Central keys (HERE_API_KEY, OPENROUTESERVICE_API_KEY) |
| Payments | Stripe (hosted checkout) | External | 2.9% + 30¢/txn |
| GPS | Browser Geolocation API + Haversine | Chrome browser | $0 |
| Store directory | Book1.xlsx on Dropbox | Dropbox | $0 |
| Templates | Dropbox folder | Dropbox | $0 |

**Total fixed monthly cost: $0.** All services on free tiers. Stripe fees only on transactions.

---

## Environment Variables

### Local (.env in project root)

```
SUPABASE_URL=https://eghvaqontbtnthgfrfod.supabase.co
SUPABASE_ANON_KEY=<public anon key>
SUPABASE_SERVICE_ROLE_KEY=<secret service role key>
RESEND_API_KEY=<resend api key>
DROPBOX_STORES_URL=<dropbox direct link to Book1.xlsx>
DROPBOX_SHOPFILE_TEMPLATE_URL=<dropbox direct link to shop file template>
DROPBOX_INVOICE_TEMPLATE_URL=<dropbox direct link to invoice template>
FRONTEND_URL=https://shopright-jet.vercel.app
STRIPE_SECRET_KEY=<stripe live secret key>
STRIPE_PUBLISHABLE_KEY=<stripe live publishable key>
```

### Render Environment Variables (backend)

All of the above plus:

```
STRIPE_TEST_SECRET_KEY=<stripe test secret key>
STRIPE_TEST_WEBHOOK_SECRET=<stripe test webhook signing secret>
STRIPE_WEBHOOK_SECRET=<stripe live webhook signing secret>
STRIPE_MONTHLY_PRICE_ID=<stripe live monthly price id>
STRIPE_ANNUAL_PRICE_ID=<stripe live annual price id>
PROMO_CODES=<comma-separated promo codes for free access>
HERE_API_KEY=<here maps api key — primary route optimizer>
OPENROUTESERVICE_API_KEY=<openrouteservice api key — fallback route optimizer>
```

### Frontend (.env.production)

```
VITE_API_URL=https://shopright-api.onrender.com
VITE_SUPABASE_URL=https://eghvaqontbtnthgfrfod.supabase.co
VITE_SUPABASE_ANON_KEY=<public anon key>
```

---

## File Structure

```
shopright/
├── CLAUDE.md                          ← THIS FILE — project documentation
├── SHOPRIGHT_PROGRESS.md              ← build progress tracker
├── ShopRight-PRD-v3.docx              ← original product requirements
├── ShopRight-Setup-Guide.docx         ← original setup guide
├── .env                               ← secret keys (NEVER commit)
├── .gitignore
├── README.md
│
├── backend/
│   ├── main.py                        ← FastAPI app, CORS, contact form, help chat, keep-alive, /debug/memory, RSS memory logging
│   ├── db.py                          ← Supabase service-role client + claude() API helper (anon client removed — never used)
│   ├── excel.py                       ← Shop File + Invoice generation (template-copy); columns match Smart Circle 6/12/26 template (39 data cols)
│   ├── ingest_stores.py               ← Download + geocode Book1.xlsx into database
│   ├── repeat_rule.py                 ← "Same vendor, same store, two weeks in a row" rule (pure logic)
│   ├── route_order.py                 ← Route Planner stop order: shortest total drive (pure logic)
│   ├── pricing.py                     ← Pay per vendor ($65 first / $15 additional; $50 before 2026-11-01)
│   ├── geocode.py                     ← Address → lat/lon: HERE first, Nominatim fallback, cached
│   ├── requirements.txt               ← Python dependencies
│   ├── tests/                         ← pytest suite + live_repeat_rule_check.py (real-API check, run by hand)
│   ├── .env → ../.env                 ← symlink to root .env
│   └── routers/
│       ├── __init__.py
│       ├── auth.py                    ← JWT verification, profile CRUD, API key test
│       ├── stores.py                  ← GPS nearby, search, programs
│       ├── visits.py                  ← CRUD, complete/unlock, close stop, gates
│       ├── review.py                  ← AI review via user's Anthropic key
│       ├── reports.py                 ← Shop File + Invoice generate/send via Resend
│       ├── payments.py                ← Stripe checkout, webhook, portal, promo codes
│       └── route.py                   ← Route Planner: email/check-in parsing, AI parsing, route optimization
│
├── frontend/
│   ├── index.html                     ← PWA meta tags, viewport, theme color
│   ├── vercel.json                    ← SPA rewrites for client-side routing
│   ├── vite.config.js                 ← Vite + React + Tailwind plugins
│   ├── playwright.config.js           ← Browser tests (mocked API + fake session — never touches real data)
│   ├── tests/                         ← Playwright browser tests
│   ├── package.json
│   ├── .env.production                ← Production API URL + Supabase keys
│   ├── .env.development               ← Local dev API URL + Supabase keys
│   │
│   ├── public/
│   │   ├── Logo.png                   ← ShopRight app logo
│   │   ├── favicon.svg
│   │   ├── manifest.json              ← PWA manifest for Add to Home Screen
│   │   └── sw.js                      ← Service worker (basic, enables PWA)
│   │
│   └── src/
│       ├── App.jsx                    ← Routes, auth guards, bottom nav, help chat
│       ├── main.jsx                   ← React root + service worker registration
│       ├── index.css                  ← Tailwind import + iOS zoom fix
│       │
│       ├── components/
│       │   ├── BottomNav.jsx          ← Blue bottom navigation bar
│       │   ├── EvaluationField.jsx    ← Reusable Pass/Fail/N/A field component
│       │   ├── HelpChat.jsx           ← AI help chatbot (floating ? button)
│       │   ├── PageHeader.jsx         ← Standardized page header with logo
│       │   ├── RepeatConfirmModal.jsx ← "Same vendor two weeks in a row — add anyway?" confirmation
│       │   ├── RepeatIcon.jsx         ← Small amber ↻ marker; tap to see last week's date
│       │   └── VoiceInput.jsx         ← Web Speech API mic button
│       │
│       ├── pages/
│       │   ├── Landing.jsx            ← Eli Peterson Consulting LLC landing page
│       │   ├── Login.jsx              ← Sign in + Getting Started link
│       │   ├── Signup.jsx             ← 3-step: credentials, profile, AI setup
│       │   ├── Paywall.jsx            ← Subscription required screen
│       │   ├── Home.jsx               ← Dashboard: welcome, stats, quick actions
│       │   ├── Session.jsx            ← Today's stores + vendors
│       │   ├── NewStore.jsx           ← Add store via GPS or search
│       │   ├── Visit.jsx              ← Full assessment form (40 fields)
│       │   ├── ManualVisit.jsx        ← Add store + vendor manually (past dates)
│       │   ├── Profile.jsx            ← Personal info (name, email, phone, etc.)
│       │   ├── Settings.jsx           ← AI review, password, subscription, sign out
│       │   ├── Reports.jsx            ← Reports hub (weekly + monthly)
│       │   ├── WeeklyReport.jsx       ← Generate/send weekly Shop File
│       │   ├── MonthlyInvoice.jsx     ← Generate/download monthly invoice (download only — no email)
│       │   ├── RoutePlanner.jsx        ← Route optimization from event emails/check-ins
│       │   ├── HelpGuide.jsx          ← Expandable FAQ sections
│       │   └── Tutorial.jsx           ← Step-by-step Getting Started guide
│       │
│       ├── utils/
│       │   └── repeatRule.js          ← Hold-back matching for the repeat-vendor rule (+ .test.js)
│       │
│       └── services/
│           ├── api.js                 ← All API calls (centralized, auth headers)
│           ├── supabase.js            ← Supabase client initialization
│           └── AuthContext.jsx         ← React auth state + token management
```

---

## Database Schema (Supabase)

### profiles
| Column | Type | Notes |
|--------|------|-------|
| id | uuid (PK) | References auth.users |
| full_name | text | |
| report_email | text | Email for sending reports |
| phone | text | |
| home_address | text | |
| mileage_rate | numeric(4,3) | Legacy — mileage is no longer paid (Nov 2026); not shown or used |
| invoice_number_start | integer | Default 1 |
| next_invoice_number | integer | Default 1 |
| invoice_start_day | integer | Default 1 — day of month invoice period starts |
| invoice_end_day | integer | Default 31 — day of month invoice period ends (inclusive, within selected month) |
| anthropic_api_key | text | User's own key for AI review |
| default_start_address | text | Default start address for Route Planner |
| default_end_address | text | Default end address for Route Planner |
| ai_review_enabled | boolean | Default false |
| is_free_account | boolean | Default false — bypasses paywall |
| stripe_customer_id | text | Stripe customer ID |
| subscription_status | text | none / active / expired |
| trial_ends_at | timestamptz | Set to created_at + 14 days on signup |
| created_at | timestamptz | |
| updated_at | timestamptz | |

RLS: Users can only read/update their own profile. Auto-created on signup via database trigger (`handle_new_user`) which also sets `trial_ends_at` to 14 days from creation.

**Note**: `next_invoice_number` is legacy — invoice IDs are now derived from YYMM format, not sequential. `anthropic_api_key` is stored in plaintext — acceptable because each user stores only their own key.

### stores
| Column | Type | Notes |
|--------|------|-------|
| id | serial (PK) | |
| retailer_name | text | Costco, Costco BC, Kroger - Fred Meyer, Lowe's, Sam's Club, Target |
| store_number | text | |
| account | text | Legacy — no longer used |
| program | text | Legacy — nullable, programs now in separate table |
| address, city, state, zip_code | text | |
| latitude, longitude | double precision | Geocoded via Nominatim |
| created_at | timestamptz | |

Unique constraint on (retailer_name, store_number). RLS: authenticated users can read. 236 stores loaded.

### programs
| Column | Type | Notes |
|--------|------|-------|
| code | text (PK) | e.g., RTL-ATT-EDM, RS-CKE |
| created_at | timestamptz | |

RLS: authenticated users can read. 11 programs currently in table. Users can also enter custom program codes not in this list. To add programs: insert into the `programs` table directly in Supabase (no deployment needed — dropdown updates immediately).

### vendor_visits (50 columns)
| Column | Type | Notes |
|--------|------|-------|
| id | uuid (PK) | |
| user_id | uuid (FK → profiles) | |
| store_id | integer (FK → stores) | |
| retailer_name, store_number, program | text | Denormalized for report generation |
| address, city, state | text | |
| status | text | Draft or Complete (displayed as Open/Completed in UI) |
| visit_date | date | |
| visit_time | time | Nullable. Null when Accept Route creates the row; set from the shopper's local clock when the assessment is first opened |
| session_date | date | |
| stop_open | boolean | True until store is closed |
| reps_present | text | Pass or Fail |
| rep_names, rep_description | text | Optional |
| rep_count | integer | Required when reps present |
| rep_count_reason | text | Required when count > 4 |
| eval_engaging | text | Pass/Fail/N/A |
| eval_engaging_comment | text | Required when Fail |
| eval_greeting, eval_greeting_comment | text | Same pattern for all eval fields |
| eval_one_no, eval_one_no_comment | text | |
| eval_pushy, eval_pushy_comment | text | |
| eval_clogging, eval_clogging_comment | text | |
| eval_leaning, eval_leaning_comment | text | |
| eval_food_drink, eval_food_drink_comment | text | |
| eval_dress_code, eval_dress_code_comment | text | |
| eval_name_badge, eval_name_badge_comment | text | |
| eval_badge_location_pass | text | Pass/Fail/N/A for badge at shoulder height |
| eval_badge_location_comment | text | Required when badge location Fail |
| eval_badge_where | text | Free text — where was badge located |
| eval_other_area, eval_other_area_comment | text | |
| eval_other_store_areas, eval_other_store_areas_comment | text | |
| eval_soft_selling | text | N/A for non-Water programs |
| eval_soft_selling_comment | text | Required when Fail |
| eval_resource_guide | text | Yes/No/N/A — Costco only |
| visit_recap | text | Main narrative field |
| created_at, updated_at | timestamptz | |

RLS: Users can read/insert/update/delete their own visits.

---

## API Endpoints

| Method | Path | Auth | Purpose |
|--------|------|------|---------|
| GET | /health | No | Health check; `version` = the commit Render is running (RENDER_GIT_COMMIT) |
| GET | /debug/memory | No | Live memory stats: rss_mb, peak_rss_mb (VmHWM), headroom_mb, vm_size_mb |
| POST | /contact | No | Landing page contact form |
| POST | /help/chat | Yes | AI help chatbot |
| GET | /auth/profile | Yes | Get user profile |
| PUT | /auth/profile | Yes | Update profile |
| POST | /auth/test-api-key | Yes | Test Anthropic API key |
| GET | /stores/nearby | Yes | GPS nearby stores (Haversine) |
| GET | /stores/search | Yes | Search stores by name/number |
| GET | /stores/programs | Yes | Get all available vendor program codes |
| POST | /visits | Yes | Create vendor visit |
| GET | /visits | Yes | List visits (filter by date/status) |
| GET | /visits/repeat-check?week_of=YYYY-MM-DD | Yes | Store+vendor pairs the user submitted in the Mon–Sun week before `week_of` (excluding Reps Present = Fail) — drives the repeat-vendor hold-back |
| GET | /visits/{id} | Yes | Get single visit |
| PUT | /visits/{id} | Yes | Update visit fields |
| POST | /visits/{id}/complete | Yes | Mark visit complete |
| POST | /visits/{id}/unlock | Yes | Unlock completed visit |
| DELETE | /visits/{id} | Yes | Delete visit |
| POST | /visits/close-stop | Yes | Close a store (gate check) |
| GET | /visits/check/open-stops | Yes | Check for open stores |
| POST | /review | Yes | AI review via user's key |
| GET | /reports/weekly | Yes | Get visits for ISO week |
| GET | /reports/generate/shopfile | Yes | Download Shop File .xlsx |
| POST | /reports/send/shopfile | Yes | Email Shop File |
| POST | /reports/generate/invoice | Yes | Generate Invoice .xlsx (download only — email removed) |
| GET | /payments/status | Yes | Subscription status check |
| POST | /payments/checkout | Yes | Create Stripe checkout session |
| POST | /payments/portal | Yes | Stripe customer portal |
| POST | /payments/redeem | Yes | Redeem promo code |
| POST | /payments/webhook | No | Stripe webhook handler |
| POST | /visits/batch | Yes | Batch create visits from accepted route |
| DELETE | /visits/by-store | Yes | Delete Draft visits by store/date (route skip/remove) |
| POST | /route/parse-email | Yes | Parse event email into store/vendor entries (AI + fallback) |
| POST | /route/parse-checkin | Yes | Parse check-in text into store/vendor entries (AI + fallback) |
| POST | /route/optimize | Yes | Optimize route via OpenRouteService Distance Matrix API |
| GET | /route/geocode | Yes | Geocode address to lat/lng via Nominatim |
| GET | /route/plan/{date} | Yes | Get saved route plan for date |
| POST | /route/plan | Yes | Save route plan |
| POST | /route/plan/{date}/complete-stop | Yes | Record store visit in history |
| POST | /admin/ingest | Yes | Force re-ingest of store directory from Dropbox (free accounts only) |
| GET | /admin/ingest/status | Yes | Poll status of in-progress ingest (running, result, error) |

---

## Key Business Rules

1. **Pricing** (`backend/pricing.py`, mirrored in `frontend/src/utils/pricing.js`): $65 first vendor per store per day, $15 each additional vendor at the same store the same day. **Mileage is no longer paid** (no mileage line on the invoice, no mileage inputs). Shops dated before `PRICE_CHANGE_DATE` (2026-11-01) keep the old $50 first-vendor price. Route Planner earnings use the current price.

2. **Fail Count**: Count of "Fail" values across evaluation fields per row. Blank if 0. Calculated server-side at Shop File generation. Never shown to user.

3. **Shop File filename**: `Shop File [First Name] mm.dd.yy` — date = last shopping day of the ISO week.

4. **Invoice filename**: `Invoice [Month Name] [YYYY].xlsx`

5. **Invoice number**: `INVOICE #YYMM` (e.g., INVOICE #2604 for April 2026).

6. **Assessment defaults**: All evaluation fields default to Pass. Fail opens a required comment. N/A always available.

7. **Reps Present gate**: If Fail, all evaluation fields hidden. Only Visit Recap shown. Output col 9 (Reps Present) + col 39 (Visit Recap); cols 10–38 blank.

8. **Store flow gates**: Cannot add a new store if current store is still open. Cannot close a store if it has unsubmitted vendors.

9. **Excel output**: Template-copy only. Downloads master .xlsx from Dropbox, writes values into cells. Never recreates formatting.

10. **AI review**: Server-side using user's stored Anthropic API key. Returns questions only. Flags highlighted in yellow. Re-review loop available. If no key, skip review entirely.

11. **Free accounts**: `is_free_account = true` in profiles table. Bypasses all payment gates. Set by Eli directly in database.

12. **Trial**: 14 days from signup. Set automatically by database trigger.

13. **Dates**: All dates displayed as MM/DD/YY on the website and in Excel. Times as hh:mm AM/PM.

14. **Phone numbers**: Always formatted as (555) 555-5555 in invoice output regardless of input format.

15. **Route Planner (Primary Page)**: The main workflow page. Parses event emails and SMS check-ins (AI-first, pattern-match fallback). Optimizes route using HERE Maps Matrix Routing v8 (traffic-aware, uses departure time for historical patterns), sent in batches of 15 origins (HERE's per-request limit; before Dec 3, 2026 a 15+ store day failed over to ORS). ORS is the fallback; its old `api.openrouteservice.org` address returned 410 "Deprecated HeiGIT API URL" as of Dec 3, 2026 and has not been updated. If both fail, the plan uses straight-line distance ×1.3 at 35 mph instead of erroring. **Stop order**: every stop pays the same whatever the order, so the best hourly rate is the order with the least total drive from start, through every stop, to end (`route_order.py`: exact for ≤12 stores, nearest-neighbour + 2-opt above). With a time window, the stops that pay least per minute they cost are dropped to overflow first. (Before Oct 8, 2026 a one-step-ahead "best $/minute next" pick pulled multi-vendor stores to the front and caused backtracking when starting from home.) Shows estimated arrival/departure per stop. "Accept Route" batch-creates Draft vendor visits. Individual vendor assessment status shown per store — tap to assess. Add stores manually via search (name, number, city, address). Add vendors to any store. "Skip"/"Remove" deletes Draft visits. Re-optimize mid-route uses current GPS location as start (falls back to saved start address if GPS unavailable); end address always preserved. Drag reorder auto-scrolls page near viewport edges. Stores tab removed from nav — all workflow through Route page. Close-store gate removed. **Stop completion**: A stop moves to the Completed section only when every planned vendor (from `s.vendors`) has a matching Complete visit by program name — extra/unplanned vendors that are Complete do NOT count toward planned vendor completion. Open vendors in the Completed section are tappable: tap creates a new visit and navigates to the assessment.

16. **Dates**: All dates use local timezone (not UTC). Previous bug caused dates to flip to next day after 5 PM Pacific. Fix: use local date construction instead of toISOString().

17. **Visit time**: Set from the user's local browser clock (`new Date().toTimeString()`) when the assessment form is first opened, not at route-acceptance time. Batch-created visits store null visit_time; Visit.jsx auto-initializes it on first open. This ensures the time reflects when the shopper actually did the assessment, not when they accepted the route. The column is nullable (Oct 4, 2026). It was `time NOT NULL` with no default, so the batch insert — which does not send a clock time — failed until the constraint was dropped.

18. **Repeat vendor rule (Smart Circle, Oct 2026)**: A shopper may not assess the same vendor (exact program code) at the same store in two consecutive Monday–Sunday weeks. Same store + different vendor is fine; same vendor + different store is fine; a skipped week resets it. Program codes already encode location within a store (e.g. `RTL-GDI-LeafGuard` vs `RTL-GDI-LG Exit Fence` are different vendors). Only **submitted** (Complete) visits from last week count, and a visit with **Reps Present = Fail** does not count (the vendor wasn't there) — any other Fail still counts. Checked per shopper, never across shoppers. "Last week" is relative to the week being planned (the Route Planner's date, or the date chosen on the manual entry page). Behavior: repeats are held back from the optimizer and listed in a collapsed "Held back — shopped last week" section; only the repeat vendor is held back, not the whole store. "Add anyway" (and adding a repeat by hand on the Route Planner, Add Store or manual entry pages) shows one confirmation naming the vendor, store and last week's date; it is asked once and never again for that vendor (re-optimizing or reloading the saved route doesn't re-ask). Overridden vendors show a small amber ↻ icon in the app for the rest of the week. No settings toggle, overrides are not recorded, and nothing appears in the Shop File or invoice. If the check fails to load, planning continues with nothing held back.

---

## Terminology (User-Facing)

| Term | Meaning |
|------|---------|
| **Store** | A physical retail location (e.g., Costco #1287) |
| **Vendor** | A program/brand being assessed at a store (e.g., RTL-ATT-EDM) |
| **Assessment** | The evaluation form filled out for each vendor |
| **Open** | Store or vendor not yet completed (green badge) |
| **Completed** | Store or vendor assessment submitted (blue badge) |

Never use "visit," "session," "draft," or "assessed" in user-facing text. Internal route stop status `completed` surfaces to the user as "Completed" — never "Assessed."

**Known variance**: The Stores page URL path is `/session` (not `/stores`). This is internal only — visible in the browser address bar but not in any UI text. Not renamed to avoid breaking user bookmarks. Zero user impact.

---

## Dropbox Files (ShopRight-Config folder)

| File | Purpose | Updated By |
|------|---------|------------|
| Book1.xlsx | Two worksheets: **Retail** (store directory — retailer, store #, address, city, state, zip) and **Program** (list of vendor program codes) | Eli, when stores or programs change |
| ShopFile_Template.xlsx | Master Shop File format — headers, colors, widths. Current: Smart Circle 6/12/26 template (39 data columns; col 12=rep count, col 39=Visit Recap). Old col 12 "Less than 4 reps present?" removed by Smart Circle; all cols 13–40 shifted left by 1 in new template. | Eli, when Smart Circle changes format |
| Invoice_Template.xlsx | Master Invoice format — headers, formulas | Eli, when format changes |

Backend downloads Book1.xlsx on startup if the Dropbox Last-Modified header has changed. To sync immediately after updating Book1.xlsx: **Settings → Sync Store Directory** (visible to free accounts only). This downloads the file, geocodes any new addresses via Nominatim (with city+state fallback if full address fails), and upserts all stores into the database. Results are shown when complete.

---

## Stripe Configuration

| Item | Live | Test |
|------|------|------|
| Monthly price | price_1TJIMBRsPFnm3irYLta8jhrl ($10/mo) | price_1TJJFLRsPFnm3irYAcJCEFOO |
| Annual price | price_1TJIMBRsPFnm3irY4NJddmvd ($100/yr) | price_1TJJG2RsPFnm3irYWWUYfogX |
| Webhook URL | https://shopright-api.onrender.com/payments/webhook | Same |
| Webhook events | checkout.session.completed, customer.subscription.updated, customer.subscription.deleted | Same |
| Test card | — | 4242 4242 4242 4242, any future date, any CVC |

Code prioritizes live keys (`STRIPE_SECRET_KEY`) over test keys (`STRIPE_TEST_SECRET_KEY`).

---

## User Accounts

| Name | Email | Type | Notes |
|------|-------|------|-------|
| Eli Peterson | j.eli.peterson@gmail.com | Free (owner) | Product owner, admin |
| Kelsey Peterson | kelseympeterson@gmail.com | Free | Primary user |
| Stacy Taggart | stacytaggart66@gmail.com | Free | |
| R Taggart | rtag0824@gmail.com | Free | |
| James (test) | eli@cedarandiron.net | Test account | Used for Stripe/payment testing |

To create a free account: sign up through the app, then run:
```sql
UPDATE public.profiles SET is_free_account = true WHERE report_email = 'email@example.com';
```

---

## Common Operations

### Deploy
Push to `main` branch → Vercel auto-deploys frontend, Render auto-deploys backend.
If Render doesn't auto-deploy, go to Render dashboard → Manual Deploy → Deploy latest commit.

### Add a new store to the directory
1. Update Book1.xlsx in Dropbox (Retail worksheet — retailer name, store number, address, city, state, zip)
2. Open ShopRight → Settings → tap **Sync Store Directory**
3. Wait ~30–60 seconds — new store will appear in search with full coordinates

### Create a free account
1. User signs up through the app
2. In Supabase SQL Editor: `UPDATE public.profiles SET is_free_account = true WHERE report_email = 'their@email.com';`

### Verify what's live (no Render dashboard needed)
- **Backend version**: GET https://shopright-api.onrender.com/health → `version` is the running commit. Render only redeploys when `backend/` changes.
- **Frontend version**: the live page's `<meta name="app-version">` is the commit Vercel is serving (every push redeploys).
- **GitHub Actions → "Production check"** runs after every push to main: waits for Render to run the latest backend commit, then confirms the required endpoints are served. Read-only.
- **GitHub Actions → "Production end-to-end"** (manual "Run workflow", or automatic when its test files change): waits for both deploys, creates a throwaway account `j.eli.peterson+shopright-e2e-<run id>@gmail.com` with a random password, runs the live API check and a full walkthrough of the repeat-vendor rule on shopright-jet.vercel.app as both Android Chrome and iPhone Safari, and deletes its assessments. The empty login is left behind — delete it in Supabase afterwards: `delete from public.profiles where id in (select id from auth.users where email like 'j.eli.peterson+shopright-e2e-%'); delete from auth.users where email like 'j.eli.peterson+shopright-e2e-%';`

### Run the tests
Shoppers use Android and iPhone, so browser tests run as **Android Chrome (Pixel 7), iPhone Safari (iPhone 15, WebKit) and small iPhone Safari (iPhone SE, 320px)**. The GitHub **Tests** workflow runs backend, logic and all phone tests on every push/PR. Phone tests also assert popups/tooltips stay fully on screen. Note: these are emulated devices (real WebKit/Chromium engines, touch, phone screens and user agents) — not physical phones; Claude Code's sandbox can only run Chrome locally (WebKit downloads are blocked), so Safari runs on GitHub.
- **Backend**: `cd backend && pip install -r requirements.txt pytest && python -m pytest tests`
- **Frontend logic**: `cd frontend && npm test`
- **Browser (Route Planner, Add Store, manual entry)**: `cd frontend && npx playwright install chromium` (once), then `npm run test:ui`. Uses a mocked API and fake login — never touches real data.
- **Live check against the real API + database**: `cd backend && E2E_EMAIL=... E2E_PASSWORD=... python tests/live_repeat_rule_check.py --create-account`. Use a dedicated test account (not a shopper's): it creates throwaway assessments at a fake "ShopRight E2E Test" store and deletes them, and sweeps leftovers from interrupted runs (`--cleanup-only`). Can't run from Claude Code's cloud sandbox (network blocks Supabase/Render) — run it from a Mac/PC.

### Change Stripe from test to live mode
1. On Render, ensure `STRIPE_SECRET_KEY` has the live key (`sk_live_...`)
2. Ensure `STRIPE_MONTHLY_PRICE_ID` and `STRIPE_ANNUAL_PRICE_ID` have live price IDs
3. Ensure `STRIPE_WEBHOOK_SECRET` has the live webhook signing secret

---

## Technical Details

| Item | Value |
|------|-------|
| Python version | 3.9+ (system Python on macOS) |
| Node.js version | v24 LTS |
| Render service ID | srv-d76lou8ule4c73f1m9og |
| Render service name | shopright-api |
| Git user.name | Eli Peterson |
| Git user.email | j.eli.peterson@gmail.com |
| Geocoding service | OpenStreetMap Nominatim (free, 1 request/sec rate limit) |
| Backend .env | Symlinked to root .env (`ln -sf ../../.env backend/.env`) |
| Anthropic API | Called via direct httpx (no SDK) — `claude()` helper in db.py |
| TLS trust (Oct 26, 2026) | eMudhra/emSign CA compromise: `certifi>=2026.10.19` pinned in requirements.txt; Stripe is pointed at certifi's bundle (`_stripe()` in payments.py) because stripe-python ships its own CA file that still trusts the compromised roots. No Node or PHP runs on Render, so the Node and PHP2Shell parts of Render's advisory don't apply. |
| Memory logging | Render logs: `[startup] RSS`, `[keep-alive] RSS` every 14 min (now also logs active thread count), `[route/optimize] start/done RSS+delta`, `[threads] N active — METHOD /path` on any request where concurrent thread count exceeds 15 (added Aug 26, 2026 to diagnose OOM recurrence). Uses VmRSS from /proc/self/status (current physical RAM, not peak). |
| Memory check URL | GET https://shopright-api.onrender.com/debug/memory — returns rss_mb (current), peak_rss_mb (VmHWM = peak physical), headroom_mb, vm_size_mb, cgroup_limit_mb (actual Render-enforced ceiling, ~512 MB on Free tier). |
| Render memory | Idle baseline drifted from 157 MB (confirmed June 11) to ~189 MB (observed Aug 25) — a slow ~0.1 MB/14-min drip even with zero real traffic, cause unconfirmed, small enough on its own to not explain an OOM. Real driver: OOM recurred Aug 20, 2026 (hard kill, exceeded 512 MB) and Aug 21, 2026 (proactive self-restart — the keep-alive loop's 430 MB threshold fired as designed, logged by Render as "Instance failed" but was a controlled restart). Both incidents show bursty RSS growth (100+ MB within 12–17 minutes) tied to concurrent shopper autosave traffic (`PUT /visits/{id}`), not a steady leak. Leading hypothesis: FastAPI dispatches sync Supabase calls to anyio's worker thread pool, and thread-pool growth under bursty concurrent load drives it — unconfirmed, thread-count instrumentation deployed Aug 26 to test it. Ruled out: Supabase client created per-call/per-thread (it's a single shared module-level instance). Resolved in code Oct 3, 2026 (not deployed with that change): postgrest-py hardcodes `http2=True`, and a connection reset leaves that HTTP/2 connection in the pool while the next request opens another. Concurrent `PUT /visits/{id}` stacked those dead connections; the retained h2/TLS buffers are what crossed 430 MB (keep-alive self-kill, Render status 143) or 512 MB (hard OOM). `db.py` forces every sync httpx client to HTTP/1 with a small pool. Shop File generation no longer creates a cell for every empty coordinate out to `max_row`. The keep-alive no longer kills the process. Instance size was not changed. |

### CORS Configuration
Backend allows requests from:
- `http://localhost:5173` (local dev)
- `FRONTEND_URL` env var value
- Any `https://shopright*.vercel.app` (regex match for Vercel preview deploys)

### Supabase Auth Configuration
- Email confirmation: **disabled** (for ease of testing — re-enable for production)
- Password minimum: 6 characters

---

## Working Preferences (Eli)

- Always proceed without asking — never ask "want to proceed?" or "should I continue?"
- Only pause at phase gates where Chrome validation is needed
- Store = location, Vendor = program within store — consistent terminology everywhere
- AI review flags should be read-only with "Re-Review with AI" / "Submit Anyway" — no inline editing
- All user-facing dates: MM/DD/YY. Times: hh:mm AM/PM
- Buttons should look like buttons, not text links
- Render env vars must be managed by Eli through the dashboard — Claude Code cannot access Render

---

## What's Left

- [ ] Kelsey real-world test on an actual shopping day
- [ ] Generated Shop File submitted to and accepted by Smart Circle
- [ ] Second new program code to add to programs table (Eli to identify)
- [ ] Confirm the Oct 3, 2026 memory fix holds for a week — **merged (PR #4) and verified live Oct 3** (Render reported running `e82c6a7`'s successor `a5d8e20` via /health). A daily Routine checks Eli's Gmail for Render "status 143" / "exceeded its memory limit" alerts through Oct 10 (baseline: a 143 about weekly since Sep 10). shopright-api was retaining dead HTTP/2 connections on the shared Supabase client and allocating a dense cell grid on every Shop File. The keep-alive no longer sends SIGTERM at 430 MB. After deploy, check https://shopright-api.onrender.com/debug/memory on a shopping day — RSS should stay well under the limit without the process restarting itself.
- [x] Fix `visit_time` NOT NULL constraint violation on `POST /visits/batch` — verified Oct 4, 2026. The column was `time NOT NULL` with no default; omitting `visit_time` failed with a not-null violation (it succeeded only when every vendor was already on that date, which is why it looked intermittent). The value on batch create is null. A server clock is UTC, and the Accept Route clock would stick because Visit.jsx only fills an empty time. Migration `vendor_visits_visit_time_nullable` is applied. The API change that sets `visit_time` to null is in the open PR and is not deployed; the live handler still omits the column, which now stores null.
- [ ] Custom domain (optional, ~$12/year)
- [ ] Resend verified domain for professional email sender address
- [ ] Error monitoring (Sentry or equivalent)
- [ ] Email confirmation re-enabled for production signups
