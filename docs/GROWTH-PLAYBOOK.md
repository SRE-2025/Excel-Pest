# Excel Pest: qualified-traffic growth plan

Updated 2026-12-27. Owner: Spencer / Excel office. Implementation: Codex.

## Scope and success criteria

Work on Excel Pest only, not the separate lawn-care website. Advertise only
services on the current website. Wildlife means raccoons, squirrels and
opossums; rodent work means rats and mice. Do not add other animals from the
legacy Hibu site. Termite content may explain a concern but must not sell a
termite inspection, treatment or letter. Never fabricate jobs, reviews, prices,
guarantees or location-specific experience.

Primary outcome: qualified inquiries and booked work, not raw visits. Analytics
clicks are not completed phone calls. A successful form-backend response is not
proof an email was read or a job booked. Search Console access and an initial
search baseline were established on December 1. Keep account reports outside
this public repository. Booking outcomes and conversion growth remain unknown.

## Six workstreams

| Workstream | First pass | Next evidence / owner action |
| --- | --- | --- |
| Google Business Profile and reviews | Office checklist and unbiased request templates below | Office provides profile access, exact Google review URL, verified hours and categories |
| Pest library | `/pest-library.html`: 10 pest groups, linked services and guides; new fire-ant and cockroach guides | Improve based on actual Search Console queries, not guessed volumes |
| Service conversion | All 12 service pages explain estimate factors, what to tell the office and scope questions; service-selection links; smaller right-hand image layout | Owner confirms any actual warranty or response-time promise before adding it |
| Seasonal content | `/insights/central-texas-pest-calendar.html`: 12-month prevention checklist | Review seasonally; weather-dependent, not a guaranteed infestation forecast |
| Local authority | Four researched outreach opportunities and draft below | Owner approves contacts/membership costs; nothing sent or purchased |
| Measurement | Production-only contact and form events; Search Console verified and stable sitemap submitted | Compare Search Console periods; verify GA4 event receipt and key-event settings |

## 1. Office review and Google profile workflow

First verify the existing profile: business name, address/service-area display,
phone, hours, primary category and current services. Do not create a duplicate
profile or add fake offices to target cities. Use current, owner-approved photos
of people, trucks and real jobs; do not pass generated stock imagery off as work.

Get the review link from the business's own Google profile, not a search-result
guess. Save it in the office's approved template. Ask genuine serviced customers
consistently, without screening for satisfaction, requesting five stars, offering
incentives or diverting unhappy customers to a private-only channel. Use only a
channel the customer has agreed to use. The office handles sending and replies.

Short request (replace the link before use):

> Thank you for choosing Excel Pest. Would you share an honest review of your
> experience? Your feedback helps other local homeowners: [VERIFIED GOOGLE REVIEW
> LINK]. If you need help with your service, please call us at (512) 291-5900.

Optional follow-up, once, only where appropriate:

> Thanks again for working with Excel Pest. If you would like to leave feedback,
> here is our review link: [VERIFIED GOOGLE REVIEW LINK]. We appreciate your time.

Do not publish either placeholder. Use Google's own review QR option once the
correct profile is verified. Ask the office to record request date and response
status in its existing customer system; do not add customer names to this repo.

Profile website link to consider after owner verification:
`https://www.excelpest-lawncontrol.com/?utm_source=google&utm_medium=organic&utm_campaign=business_profile`

Sources: [Google local ranking guidance](https://support.google.com/business/answer/7091),
[Google's review-request guidance](https://support.google.com/business/answer/3474122).
Profile completeness and reviews can help discovery and trust; no position is promised.

## 2–4. Content and conversion next steps

The library routes symptoms to actual services. New articles target useful
questions, not unverified search-volume estimates. The calendar is a practical
maintenance checklist. Existing guides and new service sections link together.

Check the publishing routines before drafting another article: Claude's existing
schedule is documented in CONTENT-AUTOMATION.md, but its execution was not
verified in this pass. Do not duplicate topics or publish for volume alone.

Next topics to assess against Search Console: cricket entry points, flea/tick
visit preparation, and rodent removal versus exclusion. Prefer improving a
relevant existing page over making overlapping pages. Service-by-city pages
require distinct local evidence and demand; do not generate all city/service
combinations. Do not label fictional neighborhood jobs as real examples.

## 5. Local-link and referral preparation

These are researched opportunities, not claimed memberships or acquired links.
Check the directory first so an existing listing is corrected rather than duplicated.

| Opportunity | Verified destination | Proposed action |
| --- | --- | --- |
| Greater Buda Chamber | https://www.budachambertx.com/member-directory | Check for an existing listing; ask about correct category and eligibility |
| Kyle Area Chamber | https://www.kylechamber.org/ | Check directory/membership and genuine local networking opportunities |
| San Marcos Area Chamber, Texas | https://sanmarcostexas.com/ | Check local directory and business-resource opportunities; not the California chamber |
| Research Turf Management | https://researchturfmgmt.com | Confirm a helpful sister-company pest-service referral link with its owner; no automated link swap |

Draft for an approved contact (not sent):

> Hello, I help Austin Excel Pest & Lawn Control in Buda keep its local business
> information accurate. Could you let us know whether we already have a listing
> and the requirements for updating or being included in your directory? Our
> website is https://www.excelpest-lawncontrol.com/ and our phone is
> (512) 291-5900. We would also welcome information about relevant local business
> events. Thank you.

Use the normal business name and accurate destination, not keyword-stuffed anchor
text. Do not buy SEO links. Memberships/sponsorships require owner approval and
should have real business value, not a promised ranking benefit. Outreach log:
organization, existing-listing URL, owner-approved contact date, reply, next step.

## 6. Measurement and weekly scorecard

GA4 measurement ID in the site: `G-LDWMBCL4D9`. The implementation adds no new
analytics vendor. No names, emails, phone numbers, ZIPs or message text are sent
as custom event parameters.

| Event | What it actually means |
| --- | --- |
| `phone_click` / `sms_click` / `email_click` | A contact link was selected, not a completed contact |
| `estimate_cta_click` | A visitor selected a link to the estimate page |
| `estimate_form_start` | First form input on this page visit |
| `generate_lead` | The email service accepted a valid form submission; excludes honeypot fills |
| `estimate_form_fallback` | AJAX did not confirm success; normal POST or email-app fallback attempted |

Parameters are limited to page path, link placement, allowlisted service category,
and method. Service-specific links preserve the requested service if the visitor
keeps its matching form option; otherwise the selected broad group is used.
Both the current `.mobile-actionbar` and legacy `.mobile-bar` use the existing
`mobile_bar` placement value. Desktop header/footer and content placements are
unchanged. Mobile clicks remain clicks, not completed calls or booked work.
Never count a fallback as confirmed
delivery. The Google Sheet backup is best effort and is not independently verified.

With account access: test in GA4 Realtime/DebugView, mark the appropriate events
as key events, disable duplicate automatic form events if needed, and confirm
privacy/consent settings with the owner. Do not import click events into Ads as
booked jobs. No ad campaign or budget is authorized by this plan.

| Weekly metric | Baseline | Source |
| --- | --- | --- |
| Organic clicks and impressions by page/query | Initial November 2–29 baseline saved privately December 1 | Search Console; compare with preceding and subsequent equal periods |
| Indexed canonical URLs / sitemap errors | Initial report reviewed; stable sitemap accepted | Search Console Page indexing; distinguish old redirects/exclusions from failures |
| Organic sessions and landing pages | Unknown | GA4 |
| Phone clicks and accepted forms | Unknown | GA4, separate channels |
| Qualified inquiries / jobs booked | Unknown | Office log, aggregate counts only |
| Review requests / new honest reviews | Unknown | Office log / verified Google profile |

Weekly: check deployment and service accuracy, inspect account data if available,
select the highest-evidence improvement, test it, and log the change. Avoid daily
ranking conclusions. Request reindexing only for meaningful changes, not every
page on every run. Without accounts, report only observable site changes.

## Claude review: second pass

Read-only consultation completed in the existing Excel Pest Claude conversation
on 2026-10-23. Claude could inspect the repo but its live-site requests were blocked.
Its conclusions are leads to verify, not independent evidence of live indexation.

- Done: added links to five existing city pages from all 12 services.
- Verification correction: Claude described rating schema as site-wide, but it
  was only in an unused reviews renderer. Removed that dormant capability and
  the unverified numeric rating/count badges actually visible on the website.
  Google does not award review snippets for self-serving LocalBusiness reviews;
  this pass does not claim the site had a manual action.
  [Google policy](https://developers.google.com/search/docs/appearance/structured-data/review-snippet).
- Done: analytics loading and custom events restricted to the production domain.
- Done: sitemap uses known article revision dates, not a new date for every page
  on every build; other pages omit lastmod until a reliable date is available.
- Done: removed the separate lawn brand from the pest business's sameAs identity
  links. The normal sister-company referral links remain intact.
- Do not copy old Hibu photos: Jason explicitly rejected old-site imagery. Real
  team/truck/job photography requires owner assets; generated images must not
  masquerade as those assets. Image-slot work remains separately tracked.
- Guarantees, financing, same-day response and free return visits remain pending
  owner confirmation, not copywriting opportunities to invent promises.
- Verify live redirects and Search Console indexation; console configuration is
  not proven by a file in the repo.

## Change log

- December 27. Updated the Buda guide to explain rat and mouse removal and
  exclusion and link directly to the estimate form with Rodents & Wildlife
  selected. The December 20–26 search report showed an early signal for
  rodent control in Buda. At the next review, check which page appears for
  that query and compare clicks over complete weeks. Check the ten pending
  URLs in Search Console, starting with mosquito service. Reconcile form
  acceptances with office records before counting qualified inquiries.

- December 7. Matched all 57 sitemap URLs to the submitted-page report and
  inspected each pending URL in Search Console. Google accepted priority crawl
  requests for Contact, FAQ, Pest Guides, Del Valle, Driftwood, Kyle, Manchaca,
  San Marcos and wildlife. Mosquito service has an accepted December 1 request.
  At the next weekly check, compare these ten individual decisions with today's
  private coverage inventory. Revisit content or technical causes if Google
  reports a different reason for exclusion.
- All 57 live pages returned 200, allowed indexing, identified their own main
  address and were reachable from the homepage in at most two clicks. The FAQ
  lacked a link inside the main content of other pages. Added an estimate and
  treatment FAQ link and descriptive service links to the Services directory.
  The search and website analytics comparison is kept outside the public repo.

- 2026-12-02 indexing/content follow-up: Search Console now confirms the Buda
  location page is indexed. Its last crawl is December 1; fetch and indexing
  are allowed, and Google's selected canonical is the inspected Buda URL.
  The mosquito service is still unindexed, now reported as unknown to Google.
  Its December 2 smartphone live test fetched successfully, allowed indexing
  and read the correct self-canonical. The December 1 request was already
  accepted; no duplicate request was submitted. Live eligibility is not indexing.
- Google's overview flagged fewer impressions for the existing scorpion
  prevention guide. The compared weekly report actually shows improved average
  position, so do not describe the impression decrease as a proven ranking loss.
  Relevant queries include keeping scorpions out of a house and scorpion control
  in Austin. The short comparison does not establish the cause of the change.
  Private evidence: `../seo-qa/dec2-index-and-scorpion-evidence.json`.
- Improved that existing guide with a direct quick answer, four prevention
  steps, a sighting record, limits of treatment alone, practical questions for
  an inspection and a service-selected estimate link. Added Texas A&M AgriLife,
  Arizona Extension and UC IPM references; regional species descriptions are
  not treated as interchangeable. Removed unsupported superlatives, guaranteed
  outcomes and the article's medical-risk reassurance. Preserved the URL and
  September 5 publication date; updated its visible revision date, Article
  dateModified and sitemap lastmod to December 2. No duplicate article added.
- Root/preview checks pass for 106 HTML files, 57 sitemap pages, responsive
  media and simulated conversion events. Browser checks at 320, 390 and 1440px
  verified readable quick-answer layout, headings, dates/schema, all three FAQs,
  source links and the estimate's correct General Pest Control selection.
  No inquiries or analytics were sent. Only this guide's sitemap date changed.
- Published in `38b2fd6`. The production guide, guide index and sitemap match
  the tested build. Production and preview browser checks passed at all three
  widths. Google confirms the guide is indexed and accepted a fresh crawl
  request for the revised page into its priority queue. That acceptance does
  not establish that Google has processed the new content.
- Next: measure this guide's queries over comparable periods after recrawling.
  Recheck mosquito indexing on the next review;
  Buda's indexing milestone is complete. Ranking and lead gains are unmeasured.

- 2026-12-02: Direct production checks found ten old pest-service addresses
  returning 404 when ending in `/`: ant-control, scorpion-control, flea-control,
  tick-control, rodent-control, wildlife-live-trapping, general-pest-control,
  pest-control, mosquito-misting-systems and mosquito-control. Their existing
  `.html` aliases did not cover these paths. The December 1 Search Console
  evidence includes the old slashless ant address; this does not establish
  visits or lost leads on the slash-ending variants.
- Added directory landing files using the existing immediate refresh, browser
  redirect, canonical and visible fallback link to each matching current
  service. Added the missing flea/tick exact rules to the prepared Amplify
  configuration. Those configuration entries are not active hosting changes;
  the deployed repair uses HTML/browser redirects, not HTTP 301 responses.
- Root and preview builds pass the existing checks for 106 HTML files and 57
  canonical sitemap pages. All ten preview destinations retain `/Excel-Pest`.
  Local browser checks passed all ten journeys at 390px and 1440px, plus ant
  and mosquito journeys with JavaScript disabled. No horizontal overflow was
  found on the destinations. Tests blocked third-party analytics and submitted
  no inquiries. Existing service content and sitemap dates are unchanged.
- Published in `259bb9f`. Production and preview each passed all ten redirect
  response checks, twenty mobile/desktop journeys and two JavaScript-disabled
  journeys. An invented missing route still returns a genuine 404 on each host.
  Deployment was verified through the actual public pages; the GitHub workflow
  API did not return a run for this commit during verification.
- Next: review Search Console after recrawling for the old addresses and the
  pending Buda/mosquito pages. No ranking or conversion gain is measured yet.
  Private verification files are in `../seo-qa/dec2-*-results.json`.

- 2026-12-01 follow-up: Google URL Inspection still reported Buda as unknown
  and mosquito service as discovered but not indexed. Google's smartphone live
  tests at 09:50 and 09:54 Pacific fetched both successfully, allowed crawling
  and indexing, and read the correct self-canonicals. Both tests said the page
  can be indexed. Earlier priority-crawl requests remain pending; no duplicate
  requests were submitted. Live-test eligibility is not completed indexing.
- Both pages already have crawlable homepage and internal links, appear in the
  accepted sitemap, return 200, and have no robots or HTTP-header exclusion.
  There is no evidence that changing their URLs or adding more generic pages
  would resolve the pending status. Added a useful contextual Buda link and a
  descriptive mosquito card link on the homepage, with current service wording.
- Added fixed lastmod dates for six pages with documented substantive December 1
  revisions. Dates do not advance when rebuilding or changing shared templates.
  The sitemap still contains the same 57 canonical pages and no redirect stubs.
- Search Console's exact Buda fire-ant yard-treatment query points to the
  existing fire-ant guide and ant service, plus an old alias. Improved these
  existing pages: service selection and visit preparation on the service page;
  mound-versus-yard approaches, rain/irrigation, and assessment timing in the
  guide. Texas A&M AgriLife and EPA sources support the practical advice.
  Preserved the guide's publication date and recorded its actual revision date.
  No new article or unsupported service was introduced.
- Private evidence: `../seo-qa/dec1-followup-search-evidence.json`. Query and page
  impression totals aggregate differently; do not sum the page rows to recreate
  query totals or infer that no clicks proves a snippet problem. The existing
  baseline will be compared with equal periods after Google has recrawled.
- Root and preview checks pass for 96 HTML files, 57 sitemap pages, internal
  links, metadata, structured data, service scope and responsive media. The
  homepage, ant service and guide passed browser checks at 320, 390 and 1440
  pixels: no overflow or clipped headings, full-card mosquito navigation,
  correct estimate preselection, article dates, links and loaded images.
  Tests sent no leads or analytics. Six fixed non-article revision dates and
  unchanged dates on other pages were independently checked.
- Published follow-up in `5318075`; the preview deployment succeeded. All six
  changed production files match the tested build. The homepage, ant service
  and guide also passed live preview checks, including project-prefixed links.
  Google confirmed that both ant pages are indexed, and accepted a fresh crawl
  request for the revised ant service. The guide's request could not be confirmed
  after the browser connection failed, so do not record it as accepted. Its
  revised date is present in the already-submitted sitemap.
- Next review: inspect the Buda and mosquito Google-index results and selected
  canonicals, then compare the exact ant queries by landing page. Check the
  previously repaired old URLs after Google recrawls them. Google says crawling
  can take days to weeks and repeat requests do not accelerate it:
  [recrawl guidance](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).
  Lastmod is maintained according to
  [Google's sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

- 2026-12-01: Three parallel reviews covered search opportunities, technical
  faults, and content/conversion. Fetched the active branch before editing;
  no incoming changes conflicted. Improved the homepage's Buda title/heading,
  the existing mosquito service's local intent and practical decision guidance,
  and estimate-planning content on Buda, Kyle and San Marcos pages. City service
  links now name their destinations. The existing seven-signs rat guide now
  actually explains seven signs, with authoritative references and clearer
  removal/exclusion links. No duplicate article or unsupported service added.
- Repaired the expanded mobile navigation: all services and Contact can be
  reached by scrolling inside the menu, including short phone/tablet screens.
- Search Console exposed old addresses still returning 404. Added directory
  redirect pages for seven former service/FAQ paths and seven former city paths,
  each with a verified equivalent destination. These use the existing immediate
  refresh/browser redirect and canonical pattern. Exact HTTP 301 rules are
  prepared in `infra/amplify-redirects.json`; those require comparison and merge
  with the active hosting-console rules and are not activated by this commit.
  Unrelated retired lawn pages and old articles without an equivalent stay out
  of this repair. Do not claim all indexing exclusions have been resolved.
- Connected the approved management account to the production URL-prefix
  Search Console property. Google automatically verified ownership using the
  existing Analytics installation. Submitted the stable `/sitemap.xml` address;
  Google reported Success and 57 discovered pages on December 1. Preserve the
  existing Analytics verification code. No DNS change was needed.
- The initial real search report supports Buda as a near-term priority. A prior
  third-party November 1 snapshot helped identify the mosquito page, but it is
  not a current ranking or actual-traffic baseline. The private working evidence
  is `../seo-qa/search-console-baseline-2026-12-01.json` outside the repository.
  Do not publish raw account exports, emails, or client conversion data here.
- Production and preview builds pass checks for 96 HTML files, 57 sitemap URLs,
  internal links, structured data, service scope and 18 distinct responsive
  images. Contact-event and simulated-form checks pass without sending leads
  or analytics. Browser QA passed six changed routes at 320, 390 and 1440 pixels,
  including expanded-menu scrolling and Contact navigation on both phone sizes.
- Published in `f997b7e`; preview workflow completed successfully. All 107 live
  checks passed: 57 canonical sitemap URLs, 28 production legacy-path variants,
  14 preview redirect paths, seven changed production files matching local output,
  and the preview homepage. The production mosquito image also loaded and rendered
  correctly at 390 and 1440 pixels with analytics blocked during QA.
- Compared November 2–29 against October 5–November 1 in Search Console; the
  private baseline records both periods. After deployment, URL Inspection showed
  the homepage indexed, mosquito service discovered but not indexed, and the Buda
  location URL unknown to Google. Google accepted indexing requests for all three
  after testing the live URLs. This is queue acceptance, not proof of indexing
  or a ranking change. Check the two missing pages on the next review.
- Next: map Buda/ant/scorpion queries to landing pages and review the change in
  impressions and clicks using the private comparison. Review discovered/crawled exclusions individually, and
  repair only legacy URLs with a meaningful equivalent. Keep intentional
  redirects, noindex pages and canonical alternatives out of error totals.
  GA4 event receipt, Business Profile administration and booked jobs remain
  separate checks; no ranking gain or booked-work gain is claimed today.

- 2026-11-30. The active branch was clean and matched the fetched remote.
  The latest preview deployment succeeded. All 57 production sitemap pages
  returned 200 with their expected canonical, allowed indexing, and HTML
  attributes matching the branch. The corrected LocalBusiness markup is live
  throughout those pages. Preview home, contact, and wildlife pages also passed.
  The prior rodent URL repair and genuine 404 response remain working.
- Existing checks passed for 82 HTML pages, internal links, 18 distinct service
  images, and advertised service scope. Live tracking scripts match the tested
  source. Simulated form tests and browser checks of mobile, desktop, keyboard,
  and preview event handling passed with external analytics intercepted.
  These checks establish behavior in the page. Account receipt and actual
  customer outcomes still require Google and office records.
- Reviewed the same eight guides and Claude's documented publishing schedule.
  No new website change was warranted by this review. Google analytics,
  Search Console, and Business Profile data remain unavailable through the
  current connections. The next action is to connect the existing properties,
  inspect the homepage and one service page after recrawling, and compare
  the last 28 days of Search Console page/query data with the prior 28 days
  to choose the next existing page to improve. The office can separately
  classify inquiries and bookings from its records.

- 2026-11-24. All 57 live sitemap pages used the undefined Schema.org type
  `PestControlService`. Checked the current Schema.org vocabulary and replaced
  that type with `LocalBusiness` in the business entity and the service-provider
  references. The existing service descriptions identify the pest services.
  A comparison against the previous commit confirmed this is the only change
  in generated HTML.
- All generated schema types now exist in the current Schema.org vocabulary.
  Both root and preview builds passed the existing checks for 82 HTML pages,
  links, metadata, and service scope. Contact tests passed, including live
  mobile and desktop button tracking with analytics intercepted. The eight
  existing guides and Claude's publishing routine were reviewed.
- Before deployment, all 57 sitemap pages returned 200 with their expected
  canonical and allowed indexing. The repaired rodent URL remained available,
  and an unknown path returned 404. Next, verify the corrected business type
  on production and preview after deployment. With Search Console access,
  inspect the homepage and a service page after recrawling. Account metrics
  remain unavailable through the current connections, so traffic and booking
  outcomes remain unmeasured.
- References for this correction are the
  [Schema.org vocabulary](https://schema.org/version/latest/schemaorg-current-https.jsonld),
  [LocalBusiness definition](https://schema.org/LocalBusiness), and
  [Google's local business guidance](https://developers.google.com/search/docs/appearance/structured-data/local-business).

- 2026-11-16. On all 12 live service pages, five estimate buttons opened
  the form with an empty service field. Only the estimate-planning link
  carried the service through. All estimate buttons now use that same link.
  Visitors can change the preselected category, and the general Contact
  navigation still opens a blank selection.
- Browser tests at 390px and 1440px followed the estimate buttons on all 12
  pages and changed the selection in the form. Production and preview builds
  passed link, media, and service-scope checks. All 57 live sitemap pages
  returned 200 with their expected canonical and allowed indexing. The eight
  guides and Claude's publishing schedule were reviewed. Next measurement
  step when GA4 access is available is to compare service-page estimate clicks,
  form starts, and accepted forms over equal periods. Booking outcomes require
  office records.

- 2026-11-09: The November 1 US desktop search snapshot surfaced the old
  `/rodent-removal` address. A fresh production request followed it to
  `/rodent-removal/` and received HTTP 404. The current rat and mouse page at
  `/services/rodent-removal.html` returned 200. The build now supplies a
  directory index at the old address with an immediate refresh, browser
  redirect and visible link to the current page. The sitemap lists the
  destination. The preview uses its project prefix for browser navigation.
  Both old URL forms are also in the Amplify rules file for a future HTTP 301.
  A hosting administrator should first compare those entries with the active
  console rules and merge only the two exact paths if needed.
- The eight guide files and Claude's documented publishing schedule were
  reviewed. The production and preview builds passed checks for 82 HTML
  pages, local links, service scope, and 57 sitemap entries. The existing
  contact-event and form tests passed using simulated requests.
  Google account metrics and office booking outcomes remain
  unverified. Check both old URL forms against the destination after deploy.
  Use Search Console landing-page data to measure visits when available.

- 2026-11-02 weekly review: fetched the active branch with a clean tree and no
  incoming Claude changes. Reviewed all eight existing guides and the documented
  publishing routines; no overlapping article added. Today's read-only reporting
  review checked all 57 sitemap URLs (200, expected canonical, no noindex), and
  confirmed the current tracking script and approved wildlife/rodent scope.
  GA4, Search Console and Business Profile account metrics remain unavailable.
- Selected one small conversion improvement from actual form evidence: two
  October potential service inquiries in the backup log had no message. Replaced
  the vague "Anything else?" label with "What are you seeing?" and visible,
  screen-reader-associated help asking where activity occurs and when it began.
  The existing message stays optional; form delivery, analytics, service options
  and business claims are unchanged. This is intended to help visitors explain
  their problem, not a claim of measured conversion or traffic growth.
  Root build, all-page links/metadata/scope checks, media checks and existing
  conversion tests pass. Browser checks at 390px and 1440px verified wrapping,
  accessible help, optional input, service preselection and the existing message
  field name; no forms or analytics were sent. Verify the new prompt on both
  production and the GitHub preview after deployment.
- Next action: the office should classify the three potential October inquiries
  as genuine/supported, qualified and booked (or not) using its own records;
  one mixed request included unsupported termite work. Keep solicitations and
  tests out of lead counts. The backup log is incomplete evidence, not proof
  of email delivery or channel attribution. Connect the existing Google
  properties for reliable search and conversion comparisons. The legacy
  HTML-refresh redirect remains a separate hosting-console follow-up.

- 2026-10-26 weekly review: fetched the active branch; clean starting tree and no
  incoming Claude changes. Prior image/video deployment `3a0322e` is live and its
  preview workflow succeeded. Fresh HTTP checks confirmed 57/57 sitemap URLs
  return 200 with their expected canonical and no noindex, robots.txt returns
  200 with the correct sitemap, and an invented missing route returns 404.
  All 81 generated HTML pages, internal links, service scope and 18-image
  uniqueness/budgets pass the existing checks. The current wildlife page uses
  its new raccoon image; a search tool's cached older image was not a live rollback.
  The Austin flyover remains present. Existing eight guides and Claude's
  documented publishing routine were reviewed; no duplicate article was added.
- One modest improvement selected: the visible mobile call/estimate bar uses
  `.mobile-actionbar`, but tracking recognized only `.mobile-bar`, labeling its
  clicks as `content`. A new failing regression reproduced both errors before
  the selector fix. Updated the selector without changing events, destinations,
  form delivery, prices, service claims or any other business settings. Unit
  tests now cover both mobile classes, header, footer and ordinary content.
  Browser tests exercise the real visible buttons at 390px and 760px, desktop
  buttons at 1440px, keyboard activation and preview isolation; analytics
  requests are blocked and no inquiries are submitted. Repeat the browser test
  with `EXCEL_QA_LIVE=1` after deployment to verify the published script.
- Account evidence remains unavailable: discovery found Windsor.ai available
  but unconnected, with previous suggestions already recorded. No GA4, Search
  Console or Business Profile metrics, event receipt or booking outcomes are
  claimed. **Next action:** connect the existing Google properties, verify the
  corrected event placement in GA4, and use the last 28 versus previous 28 days
  of Search Console queries to choose an existing page to improve. Do not create
  a duplicate Google profile. A separate open technical item is the legacy
  `/general-pest-control.html` URL, which returns 200 with an HTML refresh rather
  than an HTTP 301; review the existing hosting redirect rules before any fix.

- 2026-10-23: first six workstreams implemented/prepared; termite guide corrected;
  current wildlife scope documented. Checks pass for 81 HTML pages and 57 sitemap
  URLs at both root and preview paths. Nineteen routes checked at desktop and
  mobile widths, including all 12 service pages. Conversion tests use mock
  requests, with no emails or analytics sent. Changes pushed in commit `75ef6c5`;
  the production library, calendar, service estimate section and tracking script
  returned HTTP 200 with the new content. GitHub preview also serves the library
  with correctly prefixed links. Weekly follow-up scheduled for Mondays at
  10:00 a.m. America/Los_Angeles in this chat. Google account connections remain
  outstanding; no ranking or traffic improvement has yet been measured.
