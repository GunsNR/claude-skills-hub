"""Blog post source for impactwindowsseo.com.

Rules every post follows:
  * No guarantees or promised results or timelines.
  * Every outside fact traces to an entry in SOURCES.md. If it is not there, it is
    not in the post.
  * Search numbers are Semrush US database, pulled 2026-10-08.
  * No em dashes.

Each post: slug, date, title, meta, primary/secondary keywords, alternate titles
(for A/B tests), body HTML, FAQ list. build.py turns these into WordPress-ready
HTML with JSON-LD. The visible FAQ and the FAQPage markup come from the same list.
Internal links use {{LINK:slug}}.
"""

POSTS = [
    # ------------------------------------------------------------------ 17 (Run 2026-12-24)
    {
        "slug": "website-redesign-seo-checklist-window-companies",
        "date": "2026-12-24",
        "kicker": "Website redesign",
        "title": "Website Redesign SEO Checklist: Protect the Pages That Bring Calls",
        "meta": "Planning a new website for your window company? Use this SEO checklist to map old pages, set up redirects, and launch without leaving good pages behind.",
        "primary_kw": "website redesign seo checklist",
        "secondary_kw": ["website redesign seo", "301 redirects website redesign", "website migration checklist", "window company website design"],
        "alt_titles": [
            "New Website for Your Window Company? Do These Things Before Launch",
            "The Redesign Mistake That Hides Your Best Window Pages",
            "Website Redesign SEO Checklist for Window and Door Companies",
        ],
        "images": [
            {"src": "images/redesign-url-map.svg",
             "alt": "Illustration of a URL map with four decisions for old pages: keep the same address, move with a 301 redirect, merge two pages into one, or retire with a 404 or 410.",
             "caption": "Illustration: a simple URL map. The addresses are made-up examples."},
            {"src": "images/redesign-redirects.svg",
             "alt": "Illustration comparing two redirect plans: three old pages all sent to the home page, marked wrong, and each old page sent to its matching new page, marked right.",
             "caption": "Illustration: match each old page to the closest new one."},
            {"src": "images/redesign-timeline.svg",
             "alt": "Illustration of a launch plan in three parts: save numbers and map pages before launch, turn on redirects and remove blocks on launch day, then watch reports and fix errors after launch.",
             "caption": "Illustration: the launch plan on one page."},
        ],
        "featured_image": {
            "src": "images/redesign-featured.png",
            "alt": "Illustration: pages on an old window company website, each with an arrow to its place on the new website.",
        },
        "body": """
<p>The new website looks great. The trucks are parked just right in the hero photo, the logo is crisp, and everyone in the office has clicked through it twice. Then someone searches for the sliding door page that used to bring in estimate requests, taps the result, and gets "Page not found."</p>
<p>Nobody meant to delete it. The page got a new address, and no one told Google or the people still clicking the old one. That is the part of a redesign that rarely shows up in the design mockups, and it is very fixable if you plan for it before launch.</p>
<aside class="iws-steps"><strong>Quick steps</strong>
<ol>
<li>Save your Search Console numbers before anything changes.</li>
<li>List every page on the current site.</li>
<li>Decide what happens to each one: keep, move, merge, or retire.</li>
<li>Redirect moved pages to their closest match, not to the home page.</li>
<li>On launch day, remove the "do not index" settings from the new site.</li>
<li>Submit the new sitemap, then watch for errors.</li>
</ol></aside>

<h2>Does a redesign hurt SEO?</h2>
<p>It can move things around. Google says that with any significant change to a site, "you may experience ranking fluctuations while Google recrawls and reindexes your site." As a general rule, it says a small to medium-sized website can take a few weeks for most pages to move.</p>
<p>A new look on the same addresses is the simpler job. The work grows when page addresses (URLs) change, when pages disappear, or when you switch domain names. So the first question for your web designer is not about colors. It is: "Which of our page addresses are going to change?"</p>
<p>If the answer is "none," you can skip most of the redirect work below. Keeping a good address is often the easiest choice you can make.</p>

<h2>Step 1: Save a "before" picture</h2>
<p>You cannot tell whether something slipped if you never wrote down where it was. Before the old site goes away, open the Performance report in Google Search Console, set the date range to the last 16 months, and export the pages and queries.</p>
<p>Why 16 months? Google suggests that range for reviewing traffic drops because it shows whether a dip happens every year. That matters in a business with busy and slow seasons.</p>
<p>If that report is new to you, start with <a href="{{LINK:search-console-performance-report-for-contractors}}">how to read the Performance report</a>. Then write down, for the same period, how many calls and form requests came from the website.</p>

<h2>Step 2: List every page you have now</h2>
<p>Do not work from the menu. Menus leave out old city pages, blog posts, and landing pages. Google suggests a few places to look for your important URLs:</p>
<ul>
<li><strong>Your sitemap,</strong> the file that lists the pages you submitted to Google.</li>
<li><strong>Your analytics or server logs,</strong> for the pages that get the most traffic.</li>
<li><strong>The Links report</strong> in Search Console, for pages that other sites link to.</li>
<li><strong>Your website system,</strong> such as WordPress, which can usually list everything it holds.</li>
</ul>
<p>Include images and PDFs too. Google says embedded files need to be moved the same way as the rest of your content. For a window company, that can mean product brochures and project photos.</p>

<h2>Step 3: Give every page one of four decisions</h2>
<p>Put the list in a spreadsheet, one row per page, and add a column for the decision. This is your URL map.</p>
{{IMAGE:1}}
<ul>
<li><strong>Keep.</strong> Same topic, same address. Nothing to redirect.</li>
<li><strong>Move.</strong> Same topic, new address. It needs a redirect.</li>
<li><strong>Merge.</strong> Two or three thin pages become one better page. Google says you can redirect the older URLs to the new, combined page.</li>
<li><strong>Retire.</strong> The page is gone and nothing replaces it. Google says to make sure those addresses return a 404 or 410 error code.</li>
</ul>
<p>Before you retire a page, check it against your "before" numbers. A plain page about casement windows may look dated and still be the one people find. That is a page to rewrite, not remove. The same goes for city pages with real local detail. Our guide to <a href="{{LINK:impact-window-company-city-pages}}">building city pages</a> covers what makes one worth keeping.</p>
<p class="iws-quote"><strong>A redesign is a move. You would not empty the old showroom without a list of what goes on which truck.</strong></p>

<h2>Step 4: Set up the redirects</h2>
<p>A redirect sends anyone who asks for the old address to the new one. Google recommends a permanent redirect, such as a 301, set up on the server when that is possible. It also says 301s and other permanent redirects do not cause a loss in PageRank, one of its measures of links.</p>
{{IMAGE:2}}
<p>Three rules to hand to whoever builds the site:</p>
<ul>
<li><strong>Match the topic.</strong> Google says not to send many old URLs to one irrelevant page, "such as the home page of the new site." It can confuse visitors and may be treated as a soft 404 error.</li>
<li><strong>Go in one hop.</strong> Google advises redirecting straight to the final page instead of chaining one redirect to another.</li>
<li><strong>Leave them on.</strong> Google says to keep redirects as long as possible, "generally at least 1 year," and to consider keeping them indefinitely for the sake of your visitors.</li>
</ul>
<p>Ask for permanent redirects by name. With a temporary redirect, such as a 302, Google's documentation says search results keep showing the old address.</p>

<h2>Step 5: Hide the draft site the right way</h2>
<p>While the new site is being built on a test address, you do not want it in Google. A password works. So does a <code>noindex</code> rule on the pages.</p>
<p>A robots.txt block alone is the wrong tool for this. Google says robots.txt "is not a mechanism for keeping a web page out of Google." And if a page is blocked in robots.txt, Google cannot see the <code>noindex</code> rule on it.</p>
<p>Whichever you use, write it on the launch list in big letters. Google includes leftover <code>noindex</code> and robots.txt blocks in its list of common site move mistakes. If the block goes live with the site, you are asking Google to leave your new pages out.</p>

<h2>Step 6: Plan launch day</h2>
{{IMAGE:3}}
<p>Google suggests timing a move for a period of lower traffic if you can. Your own 16-month chart shows when that is. We would also avoid a Friday afternoon, so there is someone around to fix what turns up.</p>
<p>On the day:</p>
<ul>
<li>Turn on the redirects and click through your top old addresses yourself.</li>
<li>Remove every <code>noindex</code> rule and robots.txt block that was only there for the build.</li>
<li>Check that internal links and canonical tags use the new addresses.</li>
<li>Test your main pages with the URL Inspection tool in Search Console.</li>
<li>Submit the new sitemap.</li>
<li>Send a test through every form, and tap every phone number on a real phone.</li>
</ul>
<p>That last one is our own rule, not Google's. A page can be perfectly indexed and still send estimate requests to an inbox nobody reads.</p>
<p>One more check: if Search Console was verified with a file or a tag on the old site, Google says to carry it over to the new one. Lose it and you may lose sight of the reports just when you need them.</p>

<h2>Step 7: Watch, fix, and update your links</h2>
<p>For the first few weeks, look at the Page indexing report for new 404s, soft 404s, and redirect errors. Compare the Performance report with the numbers you saved. Some movement is normal. A page that vanished is worth a look the same day, starting with its redirect and any leftover <code>noindex</code>.</p>
<p>Then update the links you control. Google mentions profile links and ad campaigns. For a window company, that includes the website link on your Google Business Profile, your social pages, and any manufacturer dealer page that points to you. Our <a href="{{LINK:google-business-profile-playbook-window-companies}}">Google Business Profile playbook</a> covers the rest of that profile.</p>

<h2>Changing your domain name too?</h2>
<p>Google's advice is to change one thing at a time. Its own example is moving to a new domain first, then changing the layout, instead of doing both at once.</p>
<p>When you change domains, there is one extra step: the Change of Address tool in Search Console, used after the site has moved and the redirects are on. You do not need it if you are only changing page addresses on the same domain, or moving from HTTP to HTTPS.</p>

<h2>Five questions to ask your web designer</h2>
<ol>
<li>Which page addresses will change, and can we keep the good ones?</li>
<li>Who builds the URL map, and will I see it before launch?</li>
<li>Will the redirects be permanent, server-side, and page to page?</li>
<li>Who removes the <code>noindex</code> settings, and who double-checks it?</li>
<li>Who watches Search Console after launch, and for how long?</li>
</ol>
<p>A good designer will have ready answers. If the reply is "we just redirect everything to the home page," show them the graphic above.</p>

<aside class="iws-takeaways"><strong>Key takeaways</strong>
<ul>
<li>Keep page addresses the same wherever you reasonably can.</li>
<li>Export your Search Console data before the old site is gone.</li>
<li>Map every old page: keep, move, merge, or retire.</li>
<li>Use permanent, page-to-page redirects and keep them for at least a year.</li>
<li>Remove <code>noindex</code> and robots.txt blocks on launch day, then test.</li>
<li>Expect some movement in search, and check for errors while it settles.</li>
</ul></aside>

<p class="iws-author">Written by Impact Windows SEO, sister company of RankLogic SEO. We work with impact window contractors and window and door installation companies. Google facts were checked on Google's own pages on December 24, 2026.</p>

<h2>Sources</h2>
<ul>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes">How to move a site</a></li>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes">Changing your hosting</a></li>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects">Redirects and Google Search</a></li>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing">Block Search indexing with noindex</a></li>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">Introduction to robots.txt</a></li>
<li>Google Search Central, <a href="https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops">Debugging drops in Google Search traffic</a></li>
<li>Search Console Help, <a href="https://support.google.com/webmasters/answer/9370220">Change of Address tool</a></li>
</ul>
""",
        "faq": [
            ("Will I lose my Google rankings if I redesign my website?",
             "Nobody can tell you for certain. Google says rankings may fluctuate while it recrawls a site after a significant change. Keeping page addresses the same, redirecting the ones that change, and removing any noindex settings at launch all avoid common mistakes."),
            ("How long should I keep 301 redirects after a redesign?",
             "Google says to keep them as long as possible, generally at least 1 year, and suggests considering keeping them indefinitely for visitors."),
            ("Can I redirect all my old pages to the home page?",
             "Google advises against sending many old pages to one irrelevant page such as the home page. It can confuse visitors and may be treated as a soft 404 error. Send each page to its closest match, and let pages with no replacement return a 404 or 410."),
            ("Do I need the Change of Address tool for a redesign?",
             "Only if you are moving to a different domain or subdomain. Google says you do not need it for new page addresses on the same domain, for a move from HTTP to HTTPS, or for switching between www and non-www."),
        ],
    },
    # ------------------------------------------------------------------ 16 (Run 2026-12-22)
    {
        "slug": "google-business-profile-suspended-window-installers",
        "date": "2026-12-22",
        "kicker": "Google Business Profile",
        "title": "Google Business Profile Suspended? A Plan for Window Installers",
        "meta": "Google suspended your window company's Business Profile? See what to check, which documents to gather, and how the one-time appeal works, step by step.",
        "primary_kw": "google business profile suspended",
        "secondary_kw": ["google business profile appeal", "google business profile reinstatement", "business profile suspension", "google business profile guidelines"],
        "alt_titles": [
            "Your Google Profile Vanished. Do These Five Things Before You Appeal",
            "Suspended on Google: What Window Installers Should Do First",
            "How to Appeal a Suspended Google Business Profile Without Wasting Your Shot",
        ],
        "images": [
            {"src": "images/suspension-rules.svg",
             "alt": "Illustration of five things to check before an appeal: business name without add-ons, a real address, a hidden home address, one profile per business, and a phone and website you control.",
             "caption": "Illustration: a pre-appeal check based on Google's guidelines, read December 22, 2026."},
            {"src": "images/suspension-evidence.svg",
             "alt": "Illustration of an evidence folder with business registration, business license, tax certificates and a utility bill, showing that the name and address on each document should match the profile.",
             "caption": "Illustration: the documents Google lists as helpful evidence."},
            {"src": "images/suspension-path.svg",
             "alt": "Illustration of the appeal path: read the decision, fix and gather, submit one appeal, Google reviews it, then the appeal is approved, or not approved with a possible additional review.",
             "caption": "Illustration of the appeal path. Not a screenshot of Google."},
        ],
        "featured_image": {
            "src": "images/suspension-featured.png",
            "alt": "Illustration: a placeholder window company profile marked Suspended beside a four-step plan: read the reason, fix the profile, gather documents, appeal once.",
        },
        "body": """
<p>It is Monday morning. You search your own company name, the way you do most weeks, and the panel with your photos, reviews, and call button is gone. In its place: nothing. Then you open the email from Google and see the word "suspended."</p>
<p>The first instinct is to do something fast. Send an appeal. Send another one. Start a fresh profile. Two of those three are things Google tells you not to do, and the first works better with an hour of homework behind it. Here is the order to work in.</p>
<aside class="iws-steps"><strong>Quick steps</strong>
<ol>
<li>Open Google's appeals tool and read the reason and the policy link.</li>
<li>Compare your profile with the guidelines, starting with name and address.</li>
<li>Collect documents that show the same name and address as the profile.</li>
<li>Submit one complete appeal, with every file attached.</li>
<li>Wait for the email. Do not create a second profile.</li>
</ol></aside>

<h2>What does a suspension actually do?</h2>
<p>Google says it may suspend or disable profiles that do not follow its guidelines. Its help page on suspended profiles describes what happens when a profile is removed: the public cannot go to it, and the owner and managers cannot act on it. You can ask Google to reinstate it, and if Google agrees, the profile comes back along with its owner and managers.</p>
<p>So this is not a setting you can switch back on. It is a decision, and there is a process for asking Google to look again.</p>

<h2>Step 1: Read the reason before you touch anything</h2>
<p>Sign in to the Google Business Profile appeals tool with the account that manages the profile. Select the business, then the decision. According to Google, the tool shows the date of the decision, the reason for it, a link to the policy, whether it can be appealed, and its current status.</p>
<p>That policy link is your starting point. If it says the problem is your address, spend your time on the address.</p>
<h3>Is it the profile, or your whole account?</h3>
<p>Sometimes the restriction sits on the Google account, not on one profile. Google says that when an account is restricted, the Business Profiles it manages are suspended, and you cannot create or claim others. In that case there are two appeals, in order: first the account, from the "My accounts" page, then the profile.</p>

<h2>Step 2: Check the five spots where installers slip</h2>
<p>Google asks you to make sure the profile follows all of its guidelines before you appeal. These five apply directly to window and door companies.</p>
{{IMAGE:1}}
<ul>
<li><strong>The name.</strong> Google wants your real-world name, as used on your storefront, website, and stationery. It says unnecessary information in the name "isn't permitted, and could result in the suspension of your Business Profile." Its examples of what to leave out include taglines, phone numbers, and service or location details. If your trucks say "Your Window Company," the profile should not say "Your Window Company Impact Windows Fort Lauderdale."</li>
<li><strong>The address.</strong> P.O. boxes and mailboxes at remote locations are not acceptable. Neither is a virtual office, which Google describes as a mailing address you rent but do not operate from. A co-working office needs clear signage, customers received there during business hours, and your own staff on site during those hours.</li>
<li><strong>The home office.</strong> If you run the company from home and travel to customers, Google says to hide the address and use a service area.</li>
<li><strong>Extra profiles.</strong> Google says there should be one profile per business. A service business can have one for each location only when each has its own service area and its own staff.</li>
<li><strong>The phone and website.</strong> The number must be under your direct control. Google does not allow numbers or links that redirect people to landing pages or phone numbers other than those of the actual business.</li>
</ul>
<p>Look at the last few edits too. Google says significant changes to a name or category may be rejected, because edits that change the nature of a business are often fraudulent. A real rebrand can look like that from the outside, so be ready to show it is real.</p>
<p>If the profile will not let you make a correction while it is suspended, write down what is wrong and what the correct detail is. You will have a place to explain it in the appeal.</p>

<h2>Step 3: Build your evidence folder first</h2>
<p>Evidence is optional, but Google says it can strengthen an appeal, and it recommends preparing your documents before you submit. It lists four kinds:</p>
{{IMAGE:2}}
<p>The detail that matters most is the match. Google's tip is to check that the business name and address on each document match the profile you are appealing. If your license shows an old suite number, get that sorted out, or choose a document that is current, before you file.</p>
<p class="iws-quote"><strong>You get one submission. Treat it like a permit package: complete, consistent, and checked before it goes in.</strong></p>

<h2>Step 4: Submit one complete appeal</h2>
<p>In the appeals tool, choose the profile and the decision, attach your files, and use the text box to explain why the profile should be reinstated. Google notes that "Appeals can only be submitted once," and you tick a box confirming that your evidence is attached before you send it.</p>
<p>Keep the explanation short and factual. A sample to adapt, using only what is true for your company:</p>
<ul>
<li><strong>Who you are:</strong> "We install windows and doors. We operate from the address on this profile."</li>
<li><strong>What was wrong:</strong> "Our business name included the words 'impact windows.' Our registered name does not, and this is the correct name."</li>
<li><strong>What you attached:</strong> "Attached are our business registration and a current electric bill. Both show the same name and address."</li>
</ul>
<p>If nothing was wrong, say so plainly and let the documents carry it. Do not guess at a violation you did not commit.</p>

<h2>Step 5: Wait, and avoid the two big mistakes</h2>
<p>Google's help center says reviews and decisions "can take up to 5 business days," and the answer comes by email. You can check the status in the appeals tool at any time.</p>
{{IMAGE:3}}
<p>While you wait, Google is direct about two things:</p>
<ul>
<li><strong>Do not create a new Business Profile for the same business.</strong></li>
<li><strong>Do not submit multiple appeals for the same issue</strong> before you have a decision.</li>
</ul>
<p>Your website and phone still work, so keep answering leads from other places as usual. And be careful with anyone who promises to get you reinstated. Google makes that decision, and nobody outside Google can promise it.</p>

<h2>What if the appeal is denied?</h2>
<p>A denial is not always the end. Google says it may be able to do an additional review of a denied request, and that you can include evidence you did not add the first time. So go back to the stated reason, find the document or correction you were missing, and send that. Repeating the same argument gives the reviewer nothing new to look at.</p>
<p>If the honest answer is that the profile does not qualify, for example because the address is a rented mailbox, better paperwork will not change that. Fix the underlying setup first.</p>

<h2>Is it a suspension, or a review restriction?</h2>
<p>These are different problems. If Google decides a business has broken its fake engagement policy, it may block new reviews for a set period, unpublish existing ones for a set period, or show a warning that fake reviews were removed. Google says it emails owners about these restrictions and that they can be appealed. The best prevention is asking for reviews the right way, which we cover in <a href="{{LINK:google-review-request-wording-window-companies}}">how to ask for Google reviews without breaking Google's rules</a>.</p>

<h2>Keep a simple file so this is easier next time</h2>
<p>These are our suggestions, not Google requirements:</p>
<ul>
<li>Keep a current registration, license, and utility bill in one folder.</li>
<li>Write down who has access to the profile, and remove people who have left.</li>
<li>Keep a dated note of every change to the name, address, or category.</li>
<li>Save your own job photos somewhere other than Google. Our <a href="{{LINK:google-business-profile-photos-for-installers}}">photo shot list for window installers</a> gives you a set worth keeping.</li>
</ul>
<p>Once the profile is back and accurate, our <a href="{{LINK:google-business-profile-playbook-window-companies}}">Google Business Profile playbook for window companies</a> covers what to work on next.</p>

<aside class="iws-takeaways"><strong>Key takeaways</strong>
<ul>
<li>Read the reason and policy link in the appeals tool before you do anything else.</li>
<li>Check name, address, home office, duplicate profiles, and phone against Google's guidelines.</li>
<li>Match the name and address on every document to the profile.</li>
<li>Appeals can only be submitted once, so attach everything the first time.</li>
<li>Google says a decision can take up to 5 business days. Do not open a new profile while you wait.</li>
<li>If you are denied, ask for an additional review and bring new evidence.</li>
</ul></aside>

<p class="iws-author">Written by Impact Windows SEO, a Fort Lauderdale SEO agency for window and door companies and a sister company of RankLogic SEO. Google's guidance quoted here was checked on December 22, 2026, and applies to businesses in the United States. The process differs in parts of Europe. Google updates its help pages, so read the current versions before you appeal.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://support.google.com/business/answer/4569145">Google Business Profile Help: Fix suspended or disabled profiles</a></li>
<li><a href="https://support.google.com/business/answer/13597551">Google Business Profile Help: Appeal Business Profile content and profile restrictions</a></li>
<li><a href="https://support.google.com/business/answer/3038177">Google Business Profile Help: Guidelines for representing your business on Google</a></li>
<li><a href="https://support.google.com/business/answer/13762416">Google Business Profile Help: Overview of Google Business Profile policies</a></li>
<li><a href="https://support.google.com/business/answer/14114287">Google Business Profile Help: Business Profile restrictions for policy violations</a></li>
</ul>
""",
        "faq": [
            ("How long does a Google Business Profile appeal take?",
             "Google's help center says appeal reviews and decisions can take up to 5 business days, and that the decision arrives by email. You can check the status in the Google Business Profile appeals tool."),
            ("Can I create a new profile if mine is suspended?",
             "No. Google's instructions say not to create a new Business Profile for the same business. Appeal the suspended profile instead."),
            ("What documents help a Business Profile appeal?",
             "Google lists official business registration, a business license, tax certificates, and utility bills such as electricity, phone, water, or internet. The business name and address on them should match the profile."),
            ("What can I do if Google denies my appeal?",
             "Google says it may be able to do an additional review of a denied request, and that you can provide evidence that was not in your original appeal. A second review does not mean the decision will change."),
        ],
    },
    # ------------------------------------------------------------------ 1
    {
        "slug": "seo-for-window-companies",
        "date": "2026-10-08",
        "title": "SEO for Window Companies: What Gets the Phone Ringing",
        "meta": "A plain-English, five-part SEO plan for window and door companies: Google profile, reviews, product and city pages, proof, and call tracking.",
        "primary_kw": "seo for window companies",
        "secondary_kw": ["window company marketing", "window contractor marketing", "window replacement near me"],
        "alt_titles": [
            "Your Next Window Customer Is Already Searching. Will They Find You?",
            "The 5-Part SEO Plan for Window and Door Companies",
            "Where Window Companies Lose Local Searches, and What to Fix First",
        ],
        "body": """
<p>Someone in your service area searched "window replacement near me" today. Semrush's US data puts that phrase at about 33,100 searches a month. Each of those searchers is a homeowner deciding who to call from whatever shows up on the screen.</p>
<p>If your company is not in those first results, the homeowner may never get the chance to compare your price or your quality.</p>
<p>This is the plan we recommend, in the order we recommend doing it.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Window SEO comes down to five things: a complete Google Business Profile, a steady flow of recent reviews, one real page for every product and city you serve, proof on every page, and call tracking so you know what works. Start at the top of the list.</aside>

<h2>Why window SEO behaves differently</h2>
<p>A window or door replacement is a big, considered purchase. Homeowners tend to compare photos, reviews, warranties, financing, and installers before they pick up the phone. Two kinds of searches matter at the same time:</p>
<ul>
<li><strong>Local searches</strong> like "window replacement near me" or "window installers in Fort Lauderdale." These often show a map with local businesses, and they can send calls.</li>
<li><strong>Product searches</strong> like "impact windows cost" or "casement vs double hung." These bring researchers, who may call later if your page was the helpful one.</li>
</ul>
<p>Start with the local side. Those searchers are looking for someone to call.</p>

<h2>1. Finish your Google Business Profile</h2>
<p>Your profile is what appears in the map results. A half-filled profile gives Google and homeowners less to go on. A complete one has:</p>
<ul>
<li>The closest primary category, plus every secondary category that truly applies.</li>
<li>Every product and service you install, each with a short description.</li>
<li>Real photos of finished installs, your crew, and your trucks, with new ones added regularly.</li>
<li>A service area that lists the cities you actually work in.</li>
<li>Regular posts. A photo of a finished job counts.</li>
</ul>
<p>We walk through every field in our <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile checklist for window companies</a>.</p>

<h2>2. Build a review habit, not a review burst</h2>
<p>Homeowners read reviews, and your profile displays them. What helps is a steady flow of recent, specific reviews from real customers, not a pile collected in one weekend.</p>
<p>A simple system: when an install is signed off, text the customer a direct link to your Google review page within a day or two, while the job is fresh. Reply to every review, good or bad.</p>
<p>Our sister company, RankLogic SEO, worked with Wayne's Roofing Co. in Ocean County, New Jersey, which now has more than 331 Google reviews and is the number one rated roofing company in the county. Roofing and windows are different trades, and results vary by business, but both depend on homeowners trusting what other homeowners say.</p>

<h2>3. Build one real page for every product and city</h2>
<p>Google can only send a homeowner to a page that exists. If you install impact windows in Fort Lauderdale, Pompano Beach, and Hollywood, each city deserves its own page with the products you install there, photos of local jobs, and the permit details for that area.</p>
<p>Do not clone one page and swap the city name. Near-identical pages tell a homeowner nothing new. Write each page so it would still be useful with your logo removed.</p>

<h2>4. Put proof on every page</h2>
<p>A homeowner choosing between three installers is looking for a reason to trust one. Give them reasons:</p>
<ul>
<li>Product approvals and warranty terms in plain English.</li>
<li>Photos of real installs, ideally with the city named.</li>
<li>What affects price, so the first call is not a surprise.</li>
<li>Financing options, license numbers, and your best reviews.</li>
</ul>

<h2>5. Track calls, not rankings</h2>
<p>A ranking report does not pay your crew. Set up call tracking and form tracking so you can see which searches and pages produce estimates. Then judge your SEO on booked estimates and signed jobs.</p>

<h2>How long it takes</h2>
<p>There is no fixed timeline. It depends on how competitive your cities are and how much work your profile and website need. A sensible checkpoint is day 90: by then you should be able to see whether calls, profile actions, and map positions are moving the right way. Nobody outside Google controls rankings, so no agency can honestly guarantee a position or a date.</p>
<p>Compare this with paying for leads in our guide to <a href="{{LINK:window-replacement-leads}}">renting versus owning window replacement leads</a>.</p>
""",
        "faq": [
            ("How much does SEO cost for a window company?",
             "It depends on how many cities you serve and how competitive each one is. A one-city shop needs less than a company covering a whole county. Any agency should be able to review your profile, site, and competitors, then tell you what the work costs before you commit."),
            ("Is SEO better than paying for window leads?",
             "They do different jobs. Paid leads and ads usually bring calls faster, and they stop when you stop paying. SEO usually takes longer to build and has no per-lead fee. Many companies use both and compare cost per signed job."),
            ("How long does SEO take to work for a window company?",
             "There is no fixed timeline, because it depends on your market and the work needed. Check progress at 90 days by comparing calls, profile actions, and map positions with where you started. No one can guarantee a ranking or a date."),
            ("Do I need a blog to rank?",
             "Not first. Complete your Google Business Profile, build a review habit, and publish your product and city pages before anything else. Blog posts can support those pages later."),
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "window-replacement-leads",
        "date": "2026-10-08",
        "title": "Window Replacement Leads: Rent Them or Own Them?",
        "meta": "Shared lead sites and ads rent you customers by the click. See how organic search compares for window companies, with the math to check it yourself.",
        "primary_kw": "window replacement leads",
        "secondary_kw": ["window replacement near me", "window contractor marketing"],
        "alt_titles": [
            "What a Window Replacement Lead Really Costs You",
            "Paid Leads vs SEO for Window Companies: A Fair Comparison",
            "Stop Guessing: Cost per Signed Job for Window Companies",
        ],
        "body": """
<p>Search "window replacement leads" and you land in a wall of lead vendors. Semrush's US data shows advertisers paying an average of about $22.57 a click on that phrase and about $30.60 a click on "window replacement near me." Those are market estimates, but they show that other companies think your customers are worth bidding for.</p>
<p>The question is whether you want to keep renting access to them.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Paid leads and ads usually bring calls faster, and they stop when you stop paying. Organic search usually takes longer and has no per-lead fee. Track cost per signed job for each channel and let the numbers decide.</aside>

<h2>What renting leads costs</h2>
<p>There are two common ways to rent customers:</p>
<ul>
<li><strong>Shared lead sites.</strong> The same homeowner request goes to more than one contractor. You race to call first and quote best.</li>
<li><strong>Pay-per-click ads.</strong> You pay for every click, whether or not that person ever calls.</li>
</ul>
<p>Neither one is wrong. Both share one trait: when you stop paying, the leads and clicks stop.</p>

<h2>Do the math with your own numbers</h2>
<p>Cost per lead is the wrong number. The number that matters is cost per signed job:</p>
<p><strong>Cost per signed job = what you spent on the channel &divide; jobs you signed from it</strong></p>
<p>Here is an illustration with made-up numbers, not a benchmark. Say you spend $3,000 and get 40 leads. Twelve become booked estimates and four become signed jobs. That is $750 per signed job in lead cost alone, before your estimator's time and drive. Your own numbers will differ, which is the point. Run them.</p>

<h2>What owning leads looks like</h2>
<p>Owning leads means showing up in the map results and on page one when a homeowner searches, so they call your business directly. You still compete with other companies for those positions, but there is no per-lead fee.</p>
<table>
<thead><tr><th>&nbsp;</th><th>Renting (leads, ads)</th><th>Owning (organic search)</th></tr></thead>
<tbody>
<tr><td>Time to first calls</td><td>Typically faster</td><td>Typically slower, depends on market</td></tr>
<tr><td>How you pay</td><td>Per lead or per click</td><td>Ongoing work, no per-lead fee</td></tr>
<tr><td>Competition</td><td>Shared leads go to several contractors; ads compete in an auction</td><td>You compete for rankings, but the call goes to your listing</td></tr>
<tr><td>If you stop paying</td><td>Leads and clicks stop</td><td>Rankings and reviews may persist, but need upkeep</td></tr>
</tbody>
</table>

<h2>When renting still makes sense</h2>
<ul>
<li>You are entering a new city and have no reviews yet.</li>
<li>Your crew has open capacity this month.</li>
<li>You need calls while your <a href="{{LINK:seo-for-window-companies}}">SEO work</a> builds.</li>
</ul>

<h2>A sane way to shift budget</h2>
<ol>
<li>Give every channel its own tracking phone number and form.</li>
<li>For 90 days, record leads, booked estimates, and signed jobs per channel.</li>
<li>Calculate cost per signed job for each.</li>
<li>Move budget toward the channels that win, a little at a time.</li>
</ol>
<p>Ask every lead vendor for their lead-to-signed rate for window companies in your area. If they cannot give you one, you now know how much they track.</p>
<p>Thinking about hiring help? Read <a href="{{LINK:how-to-hire-seo-agency-for-window-company}}">9 questions to ask before you hire an SEO agency</a>.</p>
""",
        "faq": [
            ("Are shared window replacement leads worth buying?",
             "It depends on your cost per signed job. Shared leads go to more than one contractor, so you are racing others for the same homeowner. Track spend against signed jobs for 90 days before deciding."),
            ("Can SEO replace paid leads for a window company?",
             "For some companies it can reduce reliance on paid leads, but results depend on your market and the work done. SEO builds slowly, so many companies keep a smaller paid budget while organic rankings and reviews grow."),
            ("How do I know if a lead is exclusive?",
             "Ask the vendor in writing how many contractors receive each lead. If the answer is more than one, it is a shared lead."),
            ("How much does a window replacement lead cost?",
             "Prices vary by market and vendor. Semrush's US data shows advertisers averaging about $22.57 per click on the phrase 'window replacement leads.' A click is not yet a lead, so your cost per signed job will be higher than the cost per click."),
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "local-seo-for-contractors",
        "date": "2026-10-08",
        "title": "Local SEO for Contractors: A 90-Day Plan",
        "meta": "A month-by-month local SEO plan for contractors: what to fix first, what to skip, and what to check at day 90. Plain language, no vanity metrics.",
        "primary_kw": "local seo for contractors",
        "secondary_kw": ["seo for contractors", "local seo for home services"],
        "alt_titles": [
            "Local SEO for Contractors, Explained in 90 Days",
            "What to Fix First if Your Contracting Business Is Hard to Find on Google",
            "The Contractor's Month-by-Month Local SEO Checklist",
        ],
        "body": """
<p>About 3,600 people a month search "seo for contractors" in the US, according to Semrush, and another 1,600 search "local seo for contractors." Contractors are looking for a clear starting point, so here is one.</p>
<p>This plan is built around one result: calls from homeowners in your service area.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Month 1 is foundation, month 2 is pages and reviews, month 3 is expansion and measurement. Skip blogging first, link buying, and directory blasts until the basics are done.</aside>

<h2>Month 1: Foundation</h2>
<ul>
<li><strong>Claim and complete your Google Business Profile.</strong> Categories, services, photos, service area, hours.</li>
<li><strong>Keep your name, address, and phone number identical everywhere.</strong> Every listing should point to the same business.</li>
<li><strong>Set up call and form tracking.</strong> Without it you are guessing.</li>
<li><strong>Fix the technical basics.</strong> The site should load quickly and work well on a phone.</li>
<li><strong>Map your keywords.</strong> One service in one city equals one page.</li>
</ul>
<p>The profile work is detailed enough that we gave it its own guide: <a href="{{LINK:google-business-profile-for-window-companies}}">the Google Business Profile checklist</a>. It is written for window companies, but the structure fits most trades.</p>

<h2>Month 2: Pages and reviews</h2>
<ul>
<li><strong>Publish your core service pages.</strong> Real copy, real project photos, plain-English process, what affects price.</li>
<li><strong>Start the review habit.</strong> After each finished job, text a direct review link within a day or two.</li>
<li><strong>Reply to every review.</strong> Good and bad. Calm and specific.</li>
</ul>

<h2>Month 3: Expand and measure</h2>
<ul>
<li><strong>Add city pages</strong> for the areas you want more work in. Each one needs local detail, not a copy with a new city name.</li>
<li><strong>Look at the calls.</strong> Which pages and searches produced estimates? Do more of that.</li>
<li><strong>Look at the review gap.</strong> Count how many new reviews the top three map results add each month, and decide what pace you can match.</li>
</ul>

<h2>What to skip at first</h2>
<ul>
<li><strong>Blogging before the foundation.</strong> Posts can support your pages later. They do not replace a complete profile.</li>
<li><strong>Buying links.</strong> Google's guidelines treat links bought to influence rankings as a violation.</li>
<li><strong>Mass directory submissions.</strong> Start with a few accurate, relevant listings and add more only with a reason.</li>
</ul>

<h2>What to check at day 90</h2>
<p>Compare profile views, call and direction taps, form leads, and map positions with where you started. If numbers moved, find out which work caused it and do more of it. If they did not, look at the data before changing course. Results vary by market, and no one can promise a date or a ranking.</p>
<p>For a trade-specific version of this plan, see <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>.</p>
""",
        "faq": [
            ("How long does local SEO take for contractors?",
             "There is no fixed timeline. It depends on how competitive your market is and how much your profile and website need. Use day 90 as a checkpoint to compare calls, profile actions, and map positions with where you started."),
            ("What should a contractor fix first for local SEO?",
             "Your Google Business Profile. Complete every field, add real photos, list your services, and set your service area."),
            ("Do citations and directory listings still matter?",
             "Listings on a small number of relevant sites keep your business details consistent across the web. Start with the platforms homeowners actually use, and make sure your name, address, and phone number match everywhere."),
            ("How many Google reviews does a contractor need?",
             "There is no set number. Look at the top three map results for your main service and city, compare their totals and how often they add new reviews, and set a pace you can keep."),
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "google-business-profile-for-window-companies",
        "date": "2026-10-08",
        "title": "Google Business Profile for Window Companies: A Checklist",
        "meta": "A field-by-field Google Business Profile checklist for window and door companies, the mistakes that break Google's guidelines, and a 15-minute weekly routine.",
        "primary_kw": "google business profile for contractors",
        "secondary_kw": ["google maps ranking contractors", "window company marketing"],
        "alt_titles": [
            "The Google Business Profile Checklist Every Window Company Needs",
            "Is Your Google Business Profile Costing You Window Jobs?",
            "15 Minutes a Week: Keeping a Window Company's Google Profile Strong",
        ],
        "body": """
<p>When a homeowner searches for a window installer, your Google Business Profile is often one of the first things they see. It can show your reviews, photos, hours, and a button that calls you.</p>
<p>Some profiles stop at the name and phone number. Use this checklist to finish the job.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Complete every field honestly, show real work, collect reviews steadily, and avoid the handful of mistakes that break Google's guidelines.</aside>
{{PROFILE_CARD}}

<h2>The checklist</h2>
<h3>Basics</h3>
<ul>
<li><strong>Business name:</strong> the real-world name you use on your signs, website, and paperwork. Google's guidelines say not to add taglines, phone numbers, URLs, or other extra descriptors.</li>
<li><strong>Address:</strong> a real location where you operate. If customers do not visit you, set the profile up as a service-area business and hide the address.</li>
<li><strong>Phone:</strong> a local number that matches your website.</li>
<li><strong>Website link:</strong> point it to the page that best matches the profile, usually your homepage or a main service page.</li>
<li><strong>Hours:</strong> accurate hours, updated for holidays.</li>
</ul>
<h3>Categories and services</h3>
<ul>
<li><strong>Primary category:</strong> pick the closest match from the category list in your dashboard.</li>
<li><strong>Secondary categories:</strong> add every other category that truly applies to work you do.</li>
<li><strong>Services:</strong> list each product and service you install, with a short description.</li>
</ul>
<h3>Photos and proof</h3>
<ul>
<li>Real photos of finished installs, before and after pairs, your crew, and your trucks.</li>
<li>Add new photos on a regular schedule.</li>
<li>Skip stock images. They show customers nothing about your work.</li>
</ul>
<h3>Reviews</h3>
<ul>
<li>Create your direct review link and use it in every follow-up text.</li>
<li>Ask within a day or two of sign-off, while the job is fresh.</li>
<li>Reply to every review.</li>
</ul>
<h3>Activity</h3>
<ul>
<li>Post regularly: a finished job, a seasonal reminder, a short tip.</li>
<li>Keep products, services, and hours current.</li>
</ul>

<h2>Mistakes that break Google's guidelines</h2>
<ul>
<li><strong>Extra words in the business name.</strong> Google's guidelines say unnecessary information in the name can lead to suspension.</li>
<li><strong>A virtual office or mailbox as your address.</strong> Google says a rented mailing address where you do not operate is not eligible.</li>
<li><strong>More than one profile for the same business.</strong> Google says you can have only one Business Profile per business, and duplicates may be hidden.</li>
<li><strong>Offering a reward for reviews.</strong> Google prohibits incentives, financial or otherwise, in exchange for a review. Asking is fine. Rewarding is not.</li>
</ul>
<p>Google updates its guidelines, so check the current version in Business Profile Help before making big changes.</p>

<h2>A 15-minute weekly routine</h2>
<ol>
<li>Upload two or three new job photos.</li>
<li>Reply to any new reviews.</li>
<li>Send review requests for jobs signed off this week.</li>
<li>Check calls and direction taps in the profile insights.</li>
</ol>
<p>The profile is step one of a larger plan. See how it fits in <a href="{{LINK:local-seo-for-contractors}}">the 90-day local SEO plan</a> and in <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>.</p>
""",
        "faq": [
            ("How many categories can a Google Business Profile have?",
             "You choose one primary category and can add secondary ones. Add every secondary category that truly describes work you do, and skip the rest. The category list in your dashboard shows the current options."),
            ("Can a window company use a Business Profile without a storefront?",
             "Yes, if it serves customers at their locations. Google lets service-area businesses hide their street address and list the areas they serve."),
            ("How often should I post on my Google Business Profile?",
             "Regularly. A photo of a finished job with one or two sentences is enough. Pick a schedule you can keep."),
            ("What can get a Google Business Profile suspended?",
             "Google's guidelines say extra descriptors in the business name can lead to suspension, and they also prohibit virtual-office addresses, duplicate profiles, and incentivized reviews. Read the current guidelines in Business Profile Help for the full list."),
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "impact-window-marketing-florida",
        "date": "2026-10-08",
        "title": "Impact Window Marketing in Florida: What to Build First",
        "meta": "A practical guide to the pages, product approvals, and reviews Florida impact window companies need so homeowners can find and trust them.",
        "primary_kw": "impact windows florida",
        "secondary_kw": ["impact window installation", "hurricane windows cost", "impact windows cost"],
        "alt_titles": [
            "Florida Impact Window Companies: The Pages Worth Building First",
            "How Impact Window Companies Earn Trust Online",
            "The Pages Every Florida Impact Window Company Should Have",
        ],
        "body": """
<p>Florida's Atlantic hurricane season runs June 1 through November 30. Semrush's US data shows people search for impact windows in every month of the past year, and it shows the scale of the searching: "impact windows florida" and "impact windows cost" each draw about 720 searches a month, "hurricane windows cost" about 1,000, and "impact window installation" about 720, with an average ad cost near $20 a click.</p>
<p>Semrush's twelve-month trend for these phrases moves up and down without one obvious peak, so we would not plan around a single predictable spike. Check your own Search Console data for your market.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Publish product, cost, and city pages before you need them, show your product approvals, explain the insurance and permit steps carefully, and make the next step easy. Keep the tone calm and clear.</aside>

<h2>1. Build the pages before you need them</h2>
<p>New pages are not instantly visible in search, so publish them early. These are worth having:</p>
<ul>
<li>One page per product type you install.</li>
<li>A "what do impact windows cost" page that explains the factors, such as size, frame, glass, and permit, even if you only give ranges.</li>
<li>A page for each city or county you serve, with local jobs and permit details.</li>
<li>A page explaining your estimate and installation process from first call to final inspection.</li>
</ul>

<h2>2. Show your product approvals</h2>
<p>Miami-Dade and Broward counties make up Florida's High Velocity Hurricane Zone. Homeowners and building officials both care that the product installed is approved for where it goes. We cover how to present approvals in <a href="{{LINK:product-approvals-impact-window-pages}}">how to show product approvals on your impact window pages</a>.</p>

<h2>3. Explain the insurance and permit steps carefully</h2>
<p>Florida law requires insurers to provide discounts, credits, or other rate differentials for features that reduce windstorm damage, and homeowners document those features on the state's Uniform Mitigation Verification Inspection Form. Homeowners ask about this. Explain the process, point them to their insurer, and never promise a discount amount. Our guide to <a href="{{LINK:wind-mitigation-inspection-window-companies}}">what window companies should say about wind mitigation</a> goes deeper.</p>

<h2>4. Make the next step easy</h2>
<p>A worried homeowner who finds you late in the evening will not read five pages. Give them a click-to-call button, a short estimate form, and honest expectations on timing. Then answer quickly.</p>

<h2>5. Keep reviews moving all year</h2>
<p>Do not wait for storm season to ask for reviews. A steady flow of recent reviews, plus photos of real Florida installs, gives homeowners something to judge you by. The <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile checklist</a> covers how.</p>

<h2>A note on tone</h2>
<p>People searching around a storm are often worried. Help them understand their options and let them decide. Skip fear-based ads. Calm, clear information treats homeowners fairly and keeps your reputation intact.</p>
<p>The general framework is in <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>.</p>
""",
        "faq": [
            ("When should an impact window company publish its pages?",
             "As early as you can. New pages are not instantly visible in search, so publish them before you need them."),
            ("Do I need separate pages for Miami-Dade and Broward?",
             "It is a good idea. Separate pages let you show local jobs and the details that matter in each county, instead of one page that tries to cover both."),
            ("What should an impact window product page include?",
             "The product type and features, approval numbers with links to the official records, warranty terms, photos of real installs, what affects price, and a clear way to request an estimate."),
            ("Should I run ads for impact windows?",
             "Ads can bring calls while organic results build. Check the cost per click in your ad platform, and track cost per signed job so you know whether the spend is worth it."),
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "how-to-hire-seo-agency-for-window-company",
        "date": "2026-10-08",
        "title": "How to Hire an SEO Agency for a Window Company: 9 Questions",
        "meta": "Nine questions to ask before hiring an SEO agency for your window company, what good answers sound like, and the red flags that should end the call.",
        "primary_kw": "window contractor marketing",
        "secondary_kw": ["seo for window companies", "window company marketing", "seo for contractors"],
        "alt_titles": [
            "9 Questions That Separate Real SEO Agencies From Report Sellers",
            "Before You Hire an SEO Agency, Ask These 9 Things",
            "Hiring an SEO Agency for Your Window Company? Start Here",
        ],
        "body": """
<p>A monthly report is easy to produce. More phone calls are harder to prove. Ask questions that show which one an agency delivers before you sign.</p>
<p>Use these nine. Ask them of every agency you talk to, including us.</p>
<aside class="iws-tldr"><strong>The short version:</strong> A good agency tells you who owns what, reports on calls and booked jobs, shows its process before you pay, and does not promise rankings it cannot control.</aside>

<h2>The nine questions</h2>
<h3>1. Who owns my Google Business Profile, website, and analytics?</h3>
<p><strong>Good answer:</strong> You do, and you are the owner or an admin on every account from day one. <strong>Red flag:</strong> They hold the accounts, or the site sits on their platform and cannot leave.</p>
<h3>2. What will you report on each month?</h3>
<p><strong>Good answer:</strong> Calls, form leads, booked estimates, and signed jobs, tied to tracked sources. <strong>Red flag:</strong> Impressions, traffic, and "keywords ranking" without calls.</p>
<h3>3. What is the contract length and how do I leave?</h3>
<p><strong>Good answer:</strong> A short initial term, then month to month, with a clear exit and an account handoff. <strong>Red flag:</strong> Twelve months locked in with penalties.</p>
<h3>4. What do you do in the first 30 days?</h3>
<p><strong>Good answer:</strong> Profile completion, tracking setup, a technical check, and a keyword and page plan, in specifics. <strong>Red flag:</strong> "We will optimize your site."</p>
<h3>5. How do you get reviews?</h3>
<p><strong>Good answer:</strong> A system for asking real customers after real jobs, with replies handled. <strong>Red flag:</strong> Buying reviews or offering rewards for them. Google prohibits incentivized reviews.</p>
<h3>6. How do you build links?</h3>
<p><strong>Good answer:</strong> Relevant local and industry sources earned through useful content and real relationships. <strong>Red flag:</strong> Bulk packages of links, or a private blog network. Google's guidelines treat links bought to influence rankings as a violation.</p>
<h3>7. Who will actually work on my account?</h3>
<p><strong>Good answer:</strong> Named people you can speak with. <strong>Red flag:</strong> A sales rep up front and an anonymous team afterward.</p>
<h3>8. Do you know my trade and my market?</h3>
<p><strong>Good answer:</strong> They can talk about your products, approvals, and local competitors without notes. <strong>Red flag:</strong> The same pitch they would give any business.</p>
<h3>9. What happens if it is not working?</h3>
<p><strong>Good answer:</strong> A review point, a straight conversation, and an exit. <strong>Red flag:</strong> Excuses and a longer contract.</p>

<h2>Red flags that should end the call</h2>
<ul>
<li>A guaranteed number one ranking, or page one by a set date. Nobody outside Google controls rankings.</li>
<li>No questions about your business before quoting.</li>
<li>Pressure to sign today.</li>
<li>Refusing to show you any process or sample work.</li>
</ul>

<h2>What a good first month looks like</h2>
<p>You should see your profile fully built, tracking numbers live, a written plan for pages and cities, and the first review requests going out. Rankings and calls come after the groundwork, and no one can promise when.</p>
<p>For the full strategy behind these questions, read <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>, and compare options in <a href="{{LINK:window-replacement-leads}}">renting versus owning window replacement leads</a>.</p>
""",
        "faq": [
            ("How much should a window company pay for SEO?",
             "Cost depends on how many cities you serve and how competitive they are. A reputable agency should review your profile, site, and competitors, then give you a scope and a price before you commit."),
            ("How long should an SEO contract be?",
             "Ask what the minimum term is and what it costs to leave. Long lock-ins put the risk on you, so look for a short initial term followed by month to month."),
            ("Should I hire a niche agency or a general one?",
             "A team that knows your trade may understand your products, approvals, and market better. Ask for examples relevant to window and door companies, and check that they can talk about your products and local competitors."),
            ("What should I own when an SEO engagement ends?",
             "Your Google Business Profile, website, domain, analytics, and any content written for you. Confirm ownership in writing before you sign."),
        ],
    },
    # ------------------------------------------------------------------ 7  (Day 1, new)
    {
        "slug": "product-approvals-impact-window-pages",
        "date": "2026-10-08",
        "title": "How to Show Product Approvals on Your Impact Window Pages",
        "meta": "Miami-Dade NOA or Florida Product Approval? What each one is, how to present approval numbers on product pages, and how to keep them accurate.",
        "primary_kw": "florida product approval",
        "secondary_kw": ["miami dade noa", "impact window installation", "impact windows florida"],
        "alt_titles": [
            "Miami-Dade NOA vs Florida Product Approval: What to Put on Your Website",
            "Product Approvals on Impact Window Pages: A Practical Guide",
            "Show Your Approvals: Building Trust on Impact Window Product Pages",
        ],
        "body": """
<p>Homeowners, permit offices, and building officials all want to know one thing about an impact window: is this product approved for where it is going? Your product pages can answer that clearly, and clear answers build trust.</p>
<p>The search numbers show people look for this. Semrush's US data puts "florida product approval" at about 4,400 searches a month and "miami dade noa" at about 1,000.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Name the approval type and number on every product page, link to the official record, explain it in plain English, and recheck it on a schedule. Do not guess. If you are unsure, ask the manufacturer or the building department.</aside>

<h2>The terms, in plain English</h2>
<ul>
<li><strong>High Velocity Hurricane Zone (HVHZ).</strong> The part of Florida with its own product approval requirements. Sources describe it as Miami-Dade and Broward counties.</li>
<li><strong>Miami-Dade Notice of Acceptance (NOA).</strong> An approval issued by Miami-Dade County. Sources say building-envelope products installed in the HVHZ generally need a valid one.</li>
<li><strong>Florida Product Approval (FPA).</strong> The statewide approval system run through the Florida Building Commission, used for products across Florida. The state maintains a database of approved products.</li>
</ul>
<p>The two are not interchangeable in every case. A statewide approval does not automatically satisfy a local building official, and whether an FPA is accepted in the HVHZ depends on the listing itself. Read the approval record for the exact product and use, and confirm current rules with the local building department before you publish a claim.</p>

<h2>What to put on each product page</h2>
<ul>
<li>The product name and series.</li>
<li>The approval type (NOA or FPA) and the approval number.</li>
<li>A link to the official record, so a homeowner or inspector can check it themselves.</li>
<li>A plain-English line about what the approval covers.</li>
<li>The date you last checked it.</li>
<li>Warranty terms and photos of real installs.</li>
</ul>

<h2>Keep it accurate</h2>
<ol>
<li>Assign one person to own approval records.</li>
<li>Recheck every product page on a set schedule, and whenever you add or change a product.</li>
<li>Remove or update pages for discontinued products.</li>
<li>If a record changes, change the page the same day.</li>
</ol>

<h2>What not to do</h2>
<ul>
<li>Do not write that a product is "approved everywhere" or "hurricane proof." Approvals are specific to a product, a use, and a place.</li>
<li>Do not copy approval numbers from a brochure without checking the record.</li>
<li>Do not guess. If you cannot confirm it, leave the claim off the page.</li>
</ul>

<h2>The SEO angle</h2>
<p>Product pages with clear headings, a visible approvals section, and honest detail answer more of a buyer's questions than a page with a photo and a phone number. They also give you something specific to link to from your <a href="{{LINK:impact-window-marketing-florida}}">Florida marketing pages</a>. Publishing approval numbers is a trust practice. This guide cannot tell you it is legally required, so ask your licensing or legal contact if you are unsure.</p>
""",
        "faq": [
            ("What is the difference between a Miami-Dade NOA and a Florida Product Approval?",
             "An NOA is issued by Miami-Dade County, and sources say products installed in the High Velocity Hurricane Zone generally need one. A Florida Product Approval is the statewide system. A statewide approval does not automatically satisfy a local building official, so check the exact record and the local requirement."),
            ("Which counties are in Florida's High Velocity Hurricane Zone?",
             "Sources describe the zone as Miami-Dade and Broward counties. Confirm with the building code and your local building department."),
            ("Do I have to publish approval numbers on my website?",
             "Publishing them is a trust practice, and this guide cannot tell you it is legally required. If you are unsure, ask your licensing or legal contact."),
            ("How often should I recheck product approvals?",
             "Whenever you add or change a product, and on a schedule you set, such as quarterly. Update the page the same day if a record changes."),
        ],
    },
    # ------------------------------------------------------------------ 8  (Day 1, new)
    {
        "slug": "wind-mitigation-inspection-window-companies",
        "date": "2026-10-08",
        "title": "Wind Mitigation and Window Companies: What to Say Online",
        "meta": "Homeowners ask about wind mitigation discounts when they shop for impact windows. Here is what window companies can explain, and what to leave to insurers.",
        "primary_kw": "wind mitigation inspection",
        "secondary_kw": ["wind mitigation form", "impact windows florida", "impact windows insurance discount"],
        "alt_titles": [
            "Wind Mitigation Inspections: A Guide for Florida Window Companies",
            "What Window Companies Can Say About Insurance Discounts (and What They Can't)",
            "Wind Mitigation Basics Your Impact Window Pages Should Explain",
        ],
        "body": """
<p>Homeowners who shop for impact windows often ask whether they will save on insurance. Semrush's US data shows people searching for the topic: "wind mitigation inspection" gets about 3,600 searches a month and "wind mitigation form" about 320.</p>
<p>A window company can help by explaining the basics clearly. The line to hold is simple: explain the process, do not promise a result.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Explain what a wind mitigation inspection is, link to the official form, tell homeowners to ask their own insurer what applies, and never quote a discount amount.</aside>

<h2>What the law says, in brief</h2>
<p>Florida Statute 627.0629 requires insurers to provide discounts, credits, or other rate differentials for construction techniques that reduce damage and loss in windstorms. Opening protection and the strength of windows and doors are among the features it covers.</p>
<p>Homeowners document those features with the state's Uniform Mitigation Verification Inspection Form (OIR-B1-1802). State law lists which licensed professionals may sign it, and the form is revised from time to time. Link to the current version on the Office of Insurance Regulation's website instead of copying details onto your pages.</p>

<h2>What you can explain on your pages</h2>
<ul>
<li>What a wind mitigation inspection is, in two or three plain sentences.</li>
<li>That homeowners submit the form to their insurer to document features like opening protection.</li>
<li>That each insurer decides how it applies the credits, so the homeowner should ask theirs.</li>
<li>How your own process works: permits, installation, final inspection, and what paperwork you provide.</li>
</ul>

<h2>What to leave off</h2>
<ul>
<li><strong>Discount amounts.</strong> They vary by insurer, policy, and home. If you quote a number, you own the claim.</li>
<li><strong>Promises.</strong> Never write "you will save" or "guaranteed discount."</li>
<li><strong>Insurance advice.</strong> You are a window company. Send homeowners to their insurer or agent for coverage questions.</li>
</ul>

<h2>How to build the page</h2>
<ol>
<li>Title it for the question: "Wind Mitigation and Impact Windows in Florida."</li>
<li>Open with a two-sentence answer, then a short explanation of the form.</li>
<li>Link to the official form and to the statute.</li>
<li>Add a FAQ for the questions your estimators hear most.</li>
<li>End with a plain call to action: request an estimate.</li>
<li>Review the page every few months, since forms and rules change.</li>
</ol>

<h2>Where this fits</h2>
<p>This page works best next to your product pages and your <a href="{{LINK:product-approvals-impact-window-pages}}">product approvals</a>, and as part of the wider plan in <a href="{{LINK:impact-window-marketing-florida}}">impact window marketing in Florida</a>.</p>
""",
        "faq": [
            ("What is a wind mitigation inspection?",
             "It is an inspection that documents features of a home that reduce windstorm damage, such as opening protection, recorded on Florida's Uniform Mitigation Verification Inspection Form. The homeowner can submit the form to their insurer."),
            ("What does Florida law say about wind mitigation discounts?",
             "Florida Statute 627.0629 requires insurers to provide discounts, credits, or other rate differentials for construction techniques that reduce damage and loss in windstorms. How much a homeowner receives depends on the insurer and the policy."),
            ("Can a window company promise an insurance discount?",
             "No. Discounts depend on the insurer, the policy, and the home. Explain the process and send homeowners to their insurer."),
            ("Who can sign the wind mitigation form?",
             "State law lists the licensed professionals who may sign it, and the rules can change. Link to the Office of Insurance Regulation and the statute instead of repeating the list on your page."),
        ],
    },
    # ------------------------------------------------------------------ 9  (Day 2, 2026-11-11)
    {
        "slug": "google-review-request-wording-window-companies",
        "date": "2026-11-11",
        "title": "How to Ask for Google Reviews Without Breaking Google's Rules",
        "meta": "Review request wording for window and door companies that stays inside Google's review policy and the FTC review rule. Text, email, and in-person scripts.",
        "primary_kw": "how to ask for google reviews",
        "secondary_kw": ["google review request template", "google review policy", "review gating"],
        "alt_titles": [
            "Review Request Wording for Window Companies That Follows Google's Policy",
            "Asking for Google Reviews: Scripts That Stay Inside the Rules",
            "The Review Request Text Every Window Installer Can Copy",
        ],
        "body": """
<p>Reviews matter to a window company because homeowners read them before they call. But the way you ask for them matters too. Google's review policy and a federal rule both draw lines around what a business can and cannot do when it asks.</p>
<p>This guide gives you wording you can copy, and explains which kinds of requests cross those lines.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Ask every customer the same way, ask for an honest review, never offer anything in return, and never screen out unhappy customers first. Use the review link or QR code from your own Business Profile. Keep staff names and quotas out of it.</aside>

<h2>What Google's policy allows</h2>
<p>Google's policy for user contributed content lets businesses ask customers for reviews that reflect a genuine experience. Asking is fine. The problems start with how you ask and what you offer.</p>
<p>Google Business Profile even gives you a tool for it. In your profile, open your reviews and look for the option to get more reviews. It creates a review link you can copy and a QR code you can download. Google's help page says the QR code can only be generated from a computer browser, and suggests sharing the link in places like thank-you emails and receipts.</p>

<h2>What Google's policy does not allow</h2>
<ul>
<li><strong>Incentives.</strong> No money, discounts, gift cards, free service, or prize drawings for posting a review. The same goes for offering something to get a customer to change or remove a negative review.</li>
<li><strong>Review gating.</strong> Google's policy says merchants may not discourage negative reviews or selectively ask only happy customers for positive ones. A "Were you happy? If yes, review us on Google" flow is the classic example.</li>
<li><strong>Staff quotas and staff names.</strong> Google's policy now also lists requiring staff to collect a certain number of reviews and asking customers to include specific content, such as naming a staff member.</li>
<li><strong>Reviews from your own side.</strong> Google's conflict of interest rule says people who own or work at a business should not review it.</li>
</ul>

<h2>The federal rule to know about</h2>
<p>The Federal Trade Commission's rule on consumer reviews and testimonials took effect in October 2024. Among other things, it bars buying fake reviews, paying or rewarding customers for reviews that express a particular sentiment, and certain reviews by company insiders that do not disclose the connection. The FTC can seek civil penalties for knowing violations. If you have questions about how it applies to you, ask your attorney.</p>

<h2>Wording you can copy</h2>
<p>Each script below asks for an honest review, offers nothing in return, and goes to every customer.</p>
<p><strong>Text message, the day the job is signed off:</strong></p>
<p>"Hi [first name], this is [your name] from [company]. Thanks for having us install your windows. If you have a minute, we would appreciate an honest review of your experience on Google: [review link]. Any feedback helps us and helps your neighbors choose."</p>
<p><strong>Email follow-up:</strong></p>
<p>"Subject: How did your installation go? Hi [first name], thank you for choosing [company]. We read every review, good or bad, and use what customers tell us to improve. If you are willing, you can leave a review here: [review link]. Thank you for your time."</p>
<p><strong>In person, at the final walkthrough:</strong></p>
<p>"We ask every customer for an honest review on Google. Here is a card with a QR code if you would like to leave one."</p>

<h2>Wording to avoid</h2>
<ul>
<li>"Leave us a 5-star review." That asks for a particular sentiment, not an honest review.</li>
<li>"Review us and get $25 off your next service." That is an incentive.</li>
<li>"Please mention Mike by name." That asks for specific staff content.</li>
<li>"If you were not happy, call us instead of posting." That discourages negative reviews.</li>
</ul>

<h2>A note on other review sites</h2>
<p>Each platform sets its own rules. Yelp, for example, is widely reported to discourage businesses from asking for reviews at all. Read each site's current guidelines before you add it to your follow-up messages.</p>

<h2>Where this fits</h2>
<p>Reviews are one part of a complete profile. See our <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile checklist for window companies</a>, the wider plan in <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>, and our guide to <a href="{{LINK:reply-to-negative-reviews-window-companies}}">replying to negative reviews</a> for what to do once the reviews come in.</p>
""",
        "faq": [
            ("Is it against Google's rules to ask customers for reviews?",
             "No. Google's policy lets businesses ask for reviews that reflect a genuine experience. What it prohibits is offering incentives, discouraging negative reviews, and asking only satisfied customers."),
            ("Can I offer a discount or gift card for a Google review?",
             "No. Google's policy prohibits incentives for reviews, and the FTC's review rule bars paying or rewarding customers for reviews that express a particular sentiment."),
            ("What is review gating?",
             "Review gating means screening customers first and sending only happy ones to Google. Google's policy says merchants may not discourage negative reviews or selectively solicit positive ones."),
            ("Where do I get my Google review link?",
             "In your Google Business Profile, open your reviews and choose the option to get more reviews. Google provides a link to copy and a QR code to download from a computer browser."),
        ],
    },
    # ------------------------------------------------------------------ 10 (Day 2, 2026-11-11)
    {
        "slug": "reply-to-negative-reviews-window-companies",
        "date": "2026-11-11",
        "title": "How Window Companies Should Reply to Negative Reviews",
        "meta": "A calm, practical way for window and door companies to reply to negative Google reviews, report ones that break policy, and avoid replies that backfire.",
        "primary_kw": "how to respond to negative reviews",
        "secondary_kw": ["reply to google reviews", "remove google review", "negative review response example"],
        "alt_titles": [
            "Replying to a Bad Review: A Guide for Window and Door Installers",
            "What to Say When a Customer Leaves a One-Star Review",
            "Negative Reviews for Window Companies: Reply, Report, or Both",
        ],
        "body": """
<p>Every window company that does enough installs will get a negative review eventually. A delayed permit, a missed appointment, a scratched frame. The review is public, and so is your reply.</p>
<p>That second part is the opportunity. The reviewer reads your reply, but so does every homeowner who looks at your profile afterward.</p>
<aside class="iws-tldr"><strong>The short version:</strong> Reply calmly and briefly, protect the customer's privacy, move the details offline, and fix what you can. Report a review only if it breaks Google's policy. Never offer anything to get a review removed, and never threaten a reviewer.</aside>

<h2>What Google says about replies</h2>
<p>Google's Business Profile help pages describe replies as public and recommend keeping them positive and relevant. For negative reviews, Google advises protecting the reviewer's privacy and avoiding personal attacks.</p>
<p>Google also notes that the reviewer is notified when you reply and can update their review afterward. A constructive reply gives them a reason to.</p>

<h2>A simple structure for every negative reply</h2>
<ol>
<li><strong>Thank them and acknowledge the problem.</strong> Name the issue in plain words without arguing about it.</li>
<li><strong>Take responsibility for your part.</strong> If the crew was late, say so.</li>
<li><strong>Move it offline.</strong> Give a name and a direct way to reach you.</li>
<li><strong>Keep private details private.</strong> No invoice amounts, addresses, or job history in a public reply.</li>
<li><strong>Follow up.</strong> If you fix the problem, the customer may choose to update the review. Do not ask for that in exchange for the fix.</li>
</ol>

<h2>Example replies</h2>
<p><strong>A scheduling problem:</strong></p>
<p>"Thank you for letting us know, [first name]. You should not have had to wait on a missed install date, and we are sorry. I would like to make this right. Please call me directly at [number] so I can look into what happened. [Your name], [title]."</p>
<p><strong>A workmanship complaint:</strong></p>
<p>"We are sorry the finish on your new windows was not what you expected. We want to take a look. Please contact our service manager, [name], at [number] or [email] so we can schedule a visit."</p>
<p><strong>A review you do not recognize:</strong></p>
<p>"We take every review seriously, but we could not find a record matching this description. If you worked with us, please call [number] so we can help."</p>

<h2>Replies that backfire</h2>
<ul>
<li>Arguing the facts point by point in public.</li>
<li>Sharing the customer's job details, price, or address.</li>
<li>Copying the same reply onto every review.</li>
<li>Hinting at legal action. The FTC's consumer review rule bars using unfounded legal threats, intimidation, or certain false public accusations to prevent or remove a negative review.</li>
</ul>

<h2>When to report a review instead</h2>
<p>Disagreeing with a review is not a reason to report it. Reporting is for reviews that break Google's policies, such as spam, conflicts of interest, or off-topic content. Google's help pages describe a Reviews Management Tool where you can check the status of reviews you have reported and, in some cases, appeal a decision.</p>
<p>Whatever happens, do not offer a customer a refund, discount, or anything else to remove or change a review. Google's policy prohibits incentives for revising or removing reviews.</p>

<h2>Where this fits</h2>
<p>The best protection against one bad review is a steady flow of honest ones. Use the scripts in <a href="{{LINK:google-review-request-wording-window-companies}}">how to ask for Google reviews without breaking Google's rules</a>, keep your <a href="{{LINK:google-business-profile-for-window-companies}}">Business Profile</a> complete, and see how reviews fit into <a href="{{LINK:local-seo-for-contractors}}">local SEO for contractors</a>.</p>
""",
        "faq": [
            ("Should a window company reply to every negative review?",
             "Replying is recommended. Google describes replies as public and suggests keeping them positive and relevant, and the reviewer is notified when you reply and can update their review."),
            ("Can I get a negative Google review removed?",
             "Only if it breaks Google's policies, such as spam or a conflict of interest. You can report it and check its status in Google's Reviews Management Tool. Disagreeing with a review is not grounds for removal."),
            ("Can I offer a refund if the customer deletes their review?",
             "No. Google's policy prohibits offering incentives to revise or remove reviews. Fix the problem because it is the right thing to do, and let the customer decide about the review."),
            ("Can I threaten legal action over a bad review?",
             "Be careful. The FTC's consumer review rule bars using unfounded legal threats, intimidation, or certain false public accusations to prevent or remove a negative review. Talk to an attorney before taking any step."),
        ],
    },
    # ------------------------------------------------------------------ 11 (Day 3, 2026-11-12)
    {
        "slug": "city-pages-for-window-companies",
        "date": "2026-11-12",
        "title": "City Pages for Window Companies Without Duplicate Content",
        "meta": "How window and door companies can build city and location pages that help homeowners, stay clear of Google's doorway policy, and avoid copy-paste content.",
        "primary_kw": "location pages seo",
        "secondary_kw": ["city landing pages", "local landing pages", "doorway pages"],
        "alt_titles": [
            "Location Pages for Window Installers: Useful, Not Copy-Paste",
            "How to Build City Pages That Google and Homeowners Both Respect",
            "One Page per City, Done Right: A Guide for Window Companies",
        ],
        "body": """
<p>Most window companies work in more than one city, and most want a page for each. The common shortcut is to write one page, copy it, and swap the city name. That shortcut is the problem this guide is about.</p>
<p>People search for this. Semrush's US data puts "location pages seo" at about 480 searches a month and "local landing pages" at about 390.</p>
<aside class="iws-tldr"><strong>Short answer:</strong> A city page should exist only when you have something specific to say about that city: real jobs, local permit steps, the products you install there, and photos. Link each city page from one service-area hub. Google's spam policy lists city-targeted pages that funnel users to one page, and substantially similar pages, as doorway abuse.</aside>

<h2>Are city pages against Google's spam policies?</h2>
<p>No, but copy-paste city pages can be. Google's policy targets pages that exist only to catch a search, not pages with real local information.</p>
<p>Google's spam policies for web search describe "doorway abuse" as sites or pages created to rank for specific, similar search queries that lead users to intermediate pages less useful than the final destination. The examples Google lists include:</p>
<ul>
<li>Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page.</li>
<li>Creating substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy.</li>
</ul>
<p>The same policy page describes "scaled content abuse": many pages generated mainly to manipulate rankings rather than help users, no matter how they are created. Google says these behaviors can lead to a page or a whole site ranking lower or being left out of results.</p>
<p>None of that bans city pages. It bans city pages that exist only to catch a search and add nothing.</p>

<h2>How do you know if a city page is worth publishing?</h2>
<p>Ask one question: would a homeowner in this city learn something here that they could not learn on your other city pages? If the honest answer is no, do not publish the page yet.</p>

<h2>What should a window company city page include?</h2>
<p>Local proof and local detail. Each item below should be specific to that city.</p>
<ul>
<li><strong>Jobs you actually did there.</strong> Photos of real installs in that city, with a sentence on what the job involved.</li>
<li><strong>Local permit and inspection steps.</strong> How the process works with that building department, in plain English. Check it with the department before you publish.</li>
<li><strong>Products you install there.</strong> If the city sits in an area with specific product approval needs, say which approvals your products carry and link to the records. Our guide to <a href="{{LINK:product-approvals-impact-window-pages}}">showing product approvals</a> covers how.</li>
<li><strong>Questions you hear from that city.</strong> Older homes, condo association rules, HOA approvals, whatever your estimators actually get asked.</li>
<li><strong>A clear next step.</strong> Phone number, estimate form, and honest expectations on timing.</li>
</ul>

<h2>How should city pages be structured?</h2>
<p>As a simple hierarchy: one hub page that links to each city page.</p>
<ol>
<li><strong>One service-area hub page.</strong> Lists every city you serve and links to each city page.</li>
<li><strong>One page per city where you have real work to show.</strong> Linked from the hub and from relevant product pages.</li>
<li><strong>Product pages stay product pages.</strong> Link from them to the city pages where you install that product, instead of cloning the product page per city.</li>
</ol>
<p>That gives homeowners, and Google, a browseable hierarchy instead of a pile of near-duplicates.</p>

<h2>What city page mistakes should you avoid?</h2>
<ul>
<li>Do not generate dozens of pages from a template and change only the city name.</li>
<li>Do not create pages for cities you do not actually serve.</li>
<li>Do not stuff a list of neighborhoods into a footer to catch searches.</li>
<li>Do not use AI or spinning tools to churn out "unique" versions of the same page. Google's policy applies no matter how the pages are made.</li>
</ul>

<h2>How many city pages should you start with?</h2>
<p>Start with the cities where you already have the most finished jobs and photos. Add a new city page when you have enough real material to make it useful. Fewer, better pages beat a long list of thin ones.</p>

<h2>Where this fits</h2>
<p>City pages are step three in our <a href="{{LINK:seo-for-window-companies}}">SEO plan for window companies</a>. Make sure the service area in your <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile</a> matches the cities your pages describe. If you add structured data to city pages, keep it accurate and visible on the page; our guide to <a href="{{LINK:faq-schema-for-contractors}}">FAQ schema for contractors</a> explains what changed and what still matters.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://developers.google.com/search/docs/essentials/spam-policies">Google Search Central: Spam policies for Google web search</a> (doorway abuse and scaled content abuse)</li>
</ul>
""",
        "faq": [
            ("Are city pages against Google's guidelines?",
             "No. Google's spam policy targets doorway pages: pages aimed at specific cities that funnel users to one page, or substantially similar pages with little value. A city page with real local jobs, permit steps, and photos is not that."),
            ("Can I reuse some text across city pages?",
             "Some shared material, such as your warranty terms or contact details, is normal. The core of each page should be specific to that city: local jobs, local steps, and local questions."),
            ("How many city pages should a window company have?",
             "There is no set number. Build a page for each city where you have real work to show, and add more as you finish jobs in new areas."),
            ("Should I use AI to write city pages faster?",
             "Google's scaled content abuse policy applies to pages generated mainly to manipulate rankings, no matter how they are made. If you use any tool, add real local detail and check every fact before publishing."),
        ],
    },
    # ------------------------------------------------------------------ 12 (Day 3, 2026-11-12)
    {
        "slug": "call-tracking-for-window-companies",
        "date": "2026-11-12",
        "title": "Call Tracking for Window Companies: A Setup That Stays Clean",
        "meta": "How window companies can use call tracking numbers to see which pages and ads bring estimates, while keeping Google Business Profile details consistent.",
        "primary_kw": "call tracking numbers",
        "secondary_kw": ["dynamic number insertion", "call tracking for small business", "call tracking seo"],
        "alt_titles": [
            "Call Tracking Numbers for Window Installers, Explained",
            "Which Ads and Pages Bring Your Window Estimates? Call Tracking Basics",
            "Track Every Call Without Confusing Google: A Window Company Guide",
        ],
        "body": """
<p>Homeowners often call before they fill out a form, especially for a big job like windows. If you cannot tell which search, ad, or page produced a call, you cannot tell which marketing is paying for itself.</p>
<p>Semrush's US data shows people researching the tools: about 390 searches a month for "call tracking numbers" and about 880 for "dynamic number insertion."</p>
<aside class="iws-tldr"><strong>The short version:</strong> Give each marketing source its own tracking number, keep your real local number published and consistent, follow Google's phone rules on your Business Profile, and get proper consent before recording calls. Judge everything on booked estimates and signed jobs.</aside>

<h2>How call tracking works</h2>
<p>A tracking number is a phone number that forwards to your real line and records which source the call came from. There are two common setups:</p>
<ul>
<li><strong>One number per source.</strong> A different number on your Business Profile, your ads, your truck wrap, and your mailers.</li>
<li><strong>Dynamic number insertion.</strong> Your website shows a different number depending on how the visitor arrived, so a visitor from an ad sees one number and a visitor from organic search sees another.</li>
</ul>

<h2>What Google's Business Profile guidelines say about phone numbers</h2>
<p>Google's guidelines for representing your business say:</p>
<ul>
<li>Provide a phone number that connects to your individual business location.</li>
<li>Use a local phone number instead of a central call center helpline whenever possible.</li>
<li>Do not provide phone numbers that redirect or refer users to numbers other than those of the actual business.</li>
<li>The phone number must be under the direct control of the business.</li>
<li>Additional phone numbers can be used on Business Profile and other local surfaces.</li>
</ul>
<p>The guideline text does not mention call tracking numbers by name. Many call tracking vendors describe the same setup: a local tracking number that rings your business goes in the primary phone field, and your main business number goes in the additional phone field. That is a vendor recommendation, not a Google statement, so read the current guidelines yourself before you change your profile.</p>

<h2>Keep your real number consistent</h2>
<p>Your main local number is the one that should appear on your website footer, your directory listings, and your paperwork. Tracking numbers are for measurement. Pick tracking numbers that are local, that you control, and that you can keep long term, because a number printed on a truck or a yard sign stays out there.</p>

<h2>Recording calls in Florida</h2>
<p>Many tracking tools can record calls, which helps with training and with checking which calls became estimates. Florida's law on intercepting communications makes recording lawful when all parties to the call have given prior consent. If you record, tell callers at the start and talk to your attorney about how to get consent properly. If callers can be outside Florida, ask about their states' rules too.</p>

<h2>What to measure</h2>
<p>A call count is a start, not an answer. For each source, track:</p>
<ol>
<li>Calls from real prospects, not vendors or existing customers.</li>
<li>Booked estimates.</li>
<li>Signed jobs.</li>
<li>Spend, so you can work out cost per signed job.</li>
</ol>
<p>We walk through that math in <a href="{{LINK:window-replacement-leads}}">renting versus owning window replacement leads</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li>Putting a different tracking number on every directory, which spreads several numbers across the web as if they were your main line.</li>
<li>Using numbers that belong to a vendor's account, so you lose them if you switch vendors. Ask who controls the numbers before you sign.</li>
<li>Recording calls without telling callers.</li>
<li>Reporting calls without checking which ones became booked estimates.</li>
</ul>

<h2>Where this fits</h2>
<p>Tracking is step five in our <a href="{{LINK:seo-for-window-companies}}">SEO plan for window companies</a> and part of month one in <a href="{{LINK:local-seo-for-contractors}}">the 90-day local SEO plan</a>.</p>
""",
        "faq": [
            ("Can I use a call tracking number on my Google Business Profile?",
             "Google's guidelines do not mention tracking numbers by name. They require a number that connects to your business, is under your direct control, and does not redirect callers to another business, and they allow additional phone numbers. Many vendors suggest a local tracking number as primary and your main number as additional. Check the current guidelines first."),
            ("What is dynamic number insertion?",
             "It is a website feature that shows a different phone number depending on how the visitor arrived, such as from an ad or from organic search, so each call can be traced to its source."),
            ("Is it legal to record customer calls in Florida?",
             "Florida's law makes recording lawful when all parties to the call have given prior consent. Tell callers at the start and ask your attorney how to handle consent properly."),
            ("What should a window company measure with call tracking?",
             "Calls from real prospects, booked estimates, signed jobs, and spend for each source, so you can compare cost per signed job across channels."),
        ],
    },
    # ------------------------------------------------------------------ 13 (Run 2026-11-12, unattended)
    {
        "slug": "faq-schema-for-contractors",
        "date": "2026-11-12",
        "title": "FAQ Schema for Contractors: What Changed and What to Do Now",
        "meta": "Google stopped showing FAQ rich results in May 2026. What that means for window and door contractors, what to keep, and which structured data still matters.",
        "primary_kw": "faq schema",
        "secondary_kw": ["local business schema", "localbusiness schema", "structured data for contractors"],
        "alt_titles": [
            "Is FAQ Schema Still Worth It for Window Companies?",
            "FAQ Rich Results Are Gone: A Plain Guide for Contractors",
            "Structured Data for Contractors After the FAQ Rich Result Change",
        ],
        "body": """
<aside class="iws-tldr"><strong>Short answer:</strong> FAQ schema is FAQPage structured data that marks up questions and answers on a page. Google stopped showing FAQ rich results in Search starting May 7, 2026, and removed the feature's documentation. Keep a visible FAQ if it helps homeowners, do not pay for FAQ schema to win rich results, and spend that effort on accurate business details.</aside>
<p>For years, contractors were told to add FAQ schema so their answers would show as expandable questions under their listing in Google. If someone is still selling you that idea, this guide explains what changed, using Google's own pages.</p>
<p>The search numbers show the topic is still popular. Semrush's US data puts "faq schema" at about 2,400 searches a month.</p>

<h2>What is FAQ schema?</h2>
<p>FAQ schema is code, usually JSON-LD, that labels the questions and answers on a page using the FAQPage type. It is invisible to visitors and is read by search engines.</p>
<p>Structured data in general is a way to describe a page's content in a format machines can read. Google's general structured data guidelines say the markup must be a true representation of the page content.</p>

<h2>Does Google still show FAQ rich results?</h2>
<p>No. Google's Search Central documentation changelog says the FAQ rich result feature "will no longer appear in Google Search starting May 7, 2026," and a later entry removed the documentation for the feature.</p>
<p>This was the end of a longer change. In August 2023, Google announced that FAQ rich results would only be shown for well-known, authoritative government and health websites, and would no longer be shown regularly for all other sites. Most contractor sites stopped seeing them then.</p>

<h2>Should a contractor remove FAQ schema from their site?</h2>
<p>There is no need to rush. In its 2023 announcement, Google said there was no need to proactively remove FAQ structured data, and that structured data that is not being used does not cause problems for Search but also has no visible effects.</p>
<p>What matters more is whether the questions on the page help a homeowner. A short, honest FAQ that answers what your estimators hear every week is useful to readers with or without markup.</p>

<h2>What structured data still matters for a window company?</h2>
<p>Local business details. Google's LocalBusiness structured data page says it can tell Google about business hours, departments, and more, and lists these properties:</p>
<table>
<thead><tr><th>Property</th><th>Google's label</th><th>What to put in it</th></tr></thead>
<tbody>
<tr><td>name</td><td>Required</td><td>Your real business name, exactly as on your signs and Business Profile</td></tr>
<tr><td>address</td><td>Required</td><td>Your real address, matching your Business Profile</td></tr>
<tr><td>telephone</td><td>Recommended</td><td>Your main local number</td></tr>
<tr><td>url</td><td>Recommended</td><td>The page for this location</td></tr>
<tr><td>openingHoursSpecification</td><td>Recommended</td><td>Real hours only</td></tr>
<tr><td>geo</td><td>Recommended</td><td>Latitude and longitude of the location</td></tr>
</tbody>
</table>
<p>Google's page also lists review and rating properties, and describes review markup for sites that capture reviews about other businesses. Do not add rating or review markup for your own company unless you have confirmed it fits Google's current rules.</p>

<h2>What rules apply to any structured data?</h2>
<p>Google's general structured data guidelines say:</p>
<ol>
<li>Your structured data must be a true representation of the page content.</li>
<li>Do not mark up content that is not visible to readers of the page.</li>
<li>Do not mark up irrelevant or misleading content, such as fake reviews.</li>
<li>Do not use structured data to deceive or mislead users.</li>
<li>Provide up-to-date information.</li>
</ol>
<p>The same page says a structured data issue can lead to a manual action. A structured data manual action means the page loses eligibility to appear as a rich result; Google says it does not affect how the page ranks in web search.</p>

<h2>What should you ask an agency that sells schema?</h2>
<ul>
<li>Which rich result is this markup for, and is it still listed in Google's current documentation?</li>
<li>Does every marked-up item appear on the visible page?</li>
<li>Do the name, address, and phone in the markup match the Business Profile exactly?</li>
<li>Is any review or rating markup included, and why does it fit Google's rules?</li>
</ul>
<p>If the answers are vague, put the budget into work homeowners can see: a complete <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile</a> and useful <a href="{{LINK:city-pages-for-window-companies}}">city pages</a>. For more questions to ask before you hire, see <a href="{{LINK:how-to-hire-seo-agency-for-window-company}}">9 questions to ask an SEO agency</a>.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://developers.google.com/search/updates">Google Search Central: Latest documentation updates</a> (entries "Deprecating the FAQ rich result feature" and "Removing documentation for the FAQ rich result feature")</li>
<li><a href="https://developers.google.com/search/blog/2023/08/howto-faq-changes">Google Search Central Blog: Changes to HowTo and FAQ rich results (August 8, 2023)</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/local-business">Google Search Central: Local Business (LocalBusiness) structured data</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">Google Search Central: General structured data guidelines</a></li>
</ul>
""",
        "faq": [
            ("Does Google still show FAQ rich results in 2026?",
             "No. Google's documentation changelog says the FAQ rich result feature no longer appears in Google Search starting May 7, 2026, and Google has removed the feature's documentation."),
            ("Will FAQ schema hurt my contractor website?",
             "In 2023 Google said structured data that is not being used does not cause problems for Search and that there is no need to proactively remove FAQ markup. It also has no visible effect in results."),
            ("Should I still have an FAQ section on my pages?",
             "Yes, if it answers questions homeowners actually ask. A visible FAQ helps readers whether or not it is marked up."),
            ("What structured data should a window company use?",
             "LocalBusiness markup with accurate name and address, plus recommended details such as telephone, url, and opening hours, all matching your Google Business Profile. Follow Google's general structured data guidelines."),
        ],
    },
    # ------------------------------------------------------------------ 14 (Run 2026-12-16)
    {
        "slug": "service-area-business-window-companies",
        "date": "2026-12-16",
        "kicker": "Google Business Profile",
        "title": "Service Areas on Google: A Setup Guide for Window Installers",
        "meta": "Should your window company show its address or list service areas on Google? Google's own rules, the 20-area limit, the 2-hour guideline, and a setup checklist.",
        "primary_kw": "service area business google",
        "secondary_kw": ["google business profile service area", "hide address google business profile", "hybrid business google"],
        "alt_titles": [
            "Hide Your Address or Show It? Google Service Areas for Window Companies",
            "Google Service Area Rules Every Window Installer Should Know",
            "How to Set Your Service Area on Google Without Breaking the Rules",
        ],
        "images": [
            {"src": "images/service-area-decision.svg",
             "alt": "Illustration of a decision flow: if customers come to a staffed address, set up a hybrid profile that shows the address and lists service areas; if not, remove the address and list service areas. P.O. boxes, remote mailboxes and unstaffed virtual offices are not eligible.",
             "caption": "Illustration: which profile type fits. Based on Google Business Profile Help, checked December 16, 2026."},
            {"src": "images/service-area-rules.svg",
             "alt": "Illustration of a checklist of Google's service area rules: up to 20 service areas, cities or postal codes or other areas, no radius, an overall area of about 2 hours of driving, and remove the address if customers are not served there.",
             "caption": "Illustration: Google's service area rules at a glance."},
            {"src": "images/service-area-steps.svg",
             "alt": "Illustration of five steps to edit service areas: open your Business Profile, select Edit profile, select Location, select Edit next to Service area, then add or remove areas and save.",
             "caption": "Illustration of the editing steps. Not a screenshot of Google."},
        ],
        "featured_image": {
            "src": "images/service-area-featured.png",
            "alt": "Illustration: a home base pin surrounded by city and ZIP code service areas inside a dashed ring marking about two hours of driving, with the headline Set Up Your Service Area the Right Way.",
        },
        "body": """
<p>Most window and door installers never sell from a showroom. The estimator drives to the house, the crew drives to the house, and the office is a desk where nobody walks in. Yet plenty of these companies still show a street address on Google, or list towns they would never send a truck to.</p>
<p>Google has specific rules for this. Get them right and your profile tells homeowners, accurately, where you work. Get them wrong and you can end up with a profile that does not match how Google expects a business like yours to be set up. Semrush's US data from November 2026 shows about 90 searches a month for "service area business google," so owners are asking.</p>
<aside class="iws-steps"><strong>Quick steps</strong>
<ol>
<li>Decide your type: do customers come to a staffed address, or do you go to them?</li>
<li>If nobody is served at your address, remove it from your profile.</li>
<li>Add up to 20 service areas by city, postal code, or other area.</li>
<li>Keep the overall area to about 2 hours of driving from where you are based.</li>
<li>Match your website's service area page to the same list.</li>
</ol></aside>

<h2>What is a service-area business on Google?</h2>
<p>Google Business Profile Help defines two setups that fit most window companies:</p>
<ul>
<li><strong>Service-area business:</strong> "A business that visits or delivers to customers directly but doesn't serve customers at their business address."</li>
<li><strong>Hybrid business:</strong> "A business that serves customers at its business address but also directly visits or delivers to them."</li>
</ul>
<p>An installer that works from a home office or a warehouse with no customer area is usually the first kind. A company with a staffed showroom where homeowners come to see samples, and that also installs at homes, is usually the second.</p>
{{IMAGE:1}}

<h2>Should a window company hide its address?</h2>
<p>If customers do not come to you, yes. Google's guidelines for representing your business say: "If you're a service-area business, you should hide your business address from customers." The service area help page puts it as an instruction: if you don't serve customers at your business address, remove your address from your Business Profile.</p>
<p>If you do serve customers at your address, keep it. Google says hybrid businesses can show their storefront address and designate a service area, and that the location should be staffed by your team and able to receive customers during its stated hours. If you are changing from a storefront setup and still serve customers at your address, Google's advice is to enter both your address and your service area.</p>
<p class="iws-quote"><strong>Your profile should describe how your business actually works. If no homeowner ever walks through your door, Google asks you not to show the door.</strong></p>

<h2>What addresses does Google not accept?</h2>
<p>Google's guidelines rule out a few setups that contractors sometimes try:</p>
<ul>
<li>"P.O. boxes or mailboxes located at remote locations aren't acceptable."</li>
<li>A rented mailing address you do not operate from is not eligible for a Business Profile.</li>
<li>Service-area businesses "can't list a 'virtual' office unless that office is staffed during business hours."</li>
</ul>
<p>Google also says it determines how best to display your business address, so what appears in Maps may not look exactly like what you typed.</p>

<h2>How many service areas can you add?</h2>
<p>Up to 20. Google's help page says you can specify them by city, postal code, or another type of area, and that you can't set your service area as a radius distance around your business.</p>
<p>The same page sets an outer limit: the boundaries of your overall area shouldn't be more than about 2 hours of driving time from where your business is based. Google's guidelines add that for some businesses, larger service areas may be appropriate.</p>
{{IMAGE:2}}
<p>Twenty is a ceiling, not a target. List the places where you actually install and would be glad to send a crew on a Monday morning. A list padded with towns you rarely serve tells homeowners something that is not true.</p>

<h2>Does your service area change where you rank?</h2>
<p>Google does not say it does. The service area help page says setting a service area "helps people find your Business Profile," and stops there.</p>
<p>Google's page on local ranking says local results are mainly based on relevance, distance, and how well known a business is (the section is titled "Prominence"). It also says "There's no way to request or pay for a better local ranking on Google," and that businesses with complete and accurate info are more likely to show up in local search results. Treat your service area as part of that complete and accurate information, not as a ranking dial. Anyone who promises a ranking change from editing service areas is guessing.</p>

<h2>How to set or edit your service areas</h2>
<p>Google's current steps, from Business Profile Help:</p>
<ol>
<li>Go to your Business Profile and select <strong>Edit profile</strong>, then <strong>Location</strong>.</li>
<li>Next to "Service area," select <strong>Edit</strong>.</li>
<li>Select a suggested area or type one in. To remove one, take it off the "Selected service areas" list.</li>
<li>Select <strong>Save</strong>.</li>
</ol>
{{IMAGE:3}}
<p>Google changes its menus from time to time. If yours look different, follow the current help page linked in the sources below.</p>

<h2>What about more than one location?</h2>
<p>Google's guidelines say a service-area business should have one profile for its central office or location, with a designated service area. If you run separate locations, each with its own staff, the guidelines allow one profile for each location. They also say: "Do not create more than one page for each location of your business."</p>

<h2>Make your website match</h2>
<p>Your profile and your website should tell the same story. If your profile lists eight service areas, your service-area page should list the same eight, and any city pages should cover cities from that list. Our guide to <a href="{{LINK:city-pages-for-window-companies}}">city pages for window companies</a> explains how to build those pages without copy-paste content.</p>
<p>The service area is one field among many. For the rest of the profile, use our <a href="{{LINK:google-business-profile-for-window-companies}}">Google Business Profile checklist for window companies</a>, and once your details are right, start asking happy customers for reviews with <a href="{{LINK:google-review-request-wording-window-companies}}">wording that stays inside Google's rules</a>.</p>

<aside class="iws-takeaways"><strong>Key takeaways</strong>
<ul>
<li>If customers do not come to your address, Google asks you to remove it and list service areas instead.</li>
<li>Keep a showroom address only if it is staffed and able to receive customers during your stated hours.</li>
<li>You can add up to 20 areas, by city, postal code, or other area. No radius.</li>
<li>Keep the overall area to about 2 hours of driving from where you are based.</li>
<li>P.O. boxes, remote mailboxes, and unstaffed virtual offices are not acceptable addresses.</li>
<li>Google does not say service areas change rankings. Set them for accuracy.</li>
</ul></aside>

<p class="iws-author">Written by Impact Windows SEO, a Fort Lauderdale SEO agency for window and door companies and a sister company of RankLogic SEO. Google's rules quoted here were checked on December 16, 2026. Google updates its help pages, so check the current versions before making changes.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://support.google.com/business/answer/9157481">Google Business Profile Help: Manage your service areas for service-area &amp; hybrid businesses</a></li>
<li><a href="https://support.google.com/business/answer/3038177">Google Business Profile Help: Guidelines for representing your business on Google</a></li>
<li><a href="https://support.google.com/business/answer/7091">Google Business Profile Help: Tips to improve your local ranking on Google</a></li>
</ul>
""",
        "faq": [
            ("Should a window installer hide its address on Google?",
             "If customers do not come to your address, yes. Google's guidelines say a service-area business should hide its business address, and its help page says to remove the address if you do not serve customers there."),
            ("How many service areas can I add to my Google Business Profile?",
             "Up to 20. You can add them by city, postal code, or another type of area, but not as a radius around your business."),
            ("How far can my service area reach?",
             "Google says the boundaries of your overall area should not be more than about 2 hours of driving time from where your business is based, and that larger areas may be appropriate for some businesses."),
            ("Will adding more service areas help me rank in more cities?",
             "Google does not say that. It says service areas help people find your profile, that local results are mainly based on relevance, distance, and prominence, and that you cannot pay for a better local ranking. List only areas you actually serve."),
        ],
    },
    # ------------------------------------------------------------------ 15 (Run 2026-12-17)
    {
        "slug": "core-web-vitals-window-company-websites",
        "date": "2026-12-17",
        "kicker": "Website speed",
        "title": "Core Web Vitals for Window Companies: Find and Fix Slow Pages",
        "meta": "What Google's Core Web Vitals report says about your window company website, the thresholds that count as good, and a simple loop for fixing slow pages.",
        "primary_kw": "core web vitals",
        "secondary_kw": ["core web vitals report", "pagespeed insights", "largest contentful paint", "cumulative layout shift"],
        "alt_titles": [
            "Is Your Window Company Website Too Slow? Read Core Web Vitals in 10 Minutes",
            "Core Web Vitals, Explained for Window and Door Installers",
            "Fix the Pages That Make Homeowners Wait: A Core Web Vitals Guide",
        ],
        "images": [
            {"src": "images/core-web-vitals-thresholds.svg",
             "alt": "Illustration of a table of Core Web Vitals thresholds: LCP good at 2.5 seconds or less and poor over 4 seconds; INP good at 200 milliseconds or less and poor over 500 milliseconds; CLS good at 0.1 or less and poor over 0.25.",
             "caption": "Illustration: Google's thresholds from Search Console Help, checked December 17, 2026."},
            {"src": "images/core-web-vitals-lab-field.svg",
             "alt": "Illustration comparing field data, which comes from real Chrome visitors over the previous 28 days and is judged at the 75th percentile, with lab data, which comes from one simulated Lighthouse test and produces the 0 to 100 score.",
             "caption": "Illustration: the two kinds of data in PageSpeed Insights."},
            {"src": "images/core-web-vitals-workflow.svg",
             "alt": "Illustration of a five-step repair loop: open the Core Web Vitals report, pick the worst page group, test an example URL in PageSpeed Insights, fix images, layout shifts and long script tasks, then click Start tracking for 28-day monitoring.",
             "caption": "Illustration of the repair loop. Not a screenshot of Google."},
        ],
        "featured_image": {
            "src": "images/core-web-vitals-featured.png",
            "alt": "Illustration: the three Core Web Vitals with Google's good thresholds, LCP 2.5 seconds, INP 200 milliseconds and CLS 0.1, next to the headline Core Web Vitals for Window Company Websites.",
        },
        "body": """
<p>Picture a homeowner on the driveway, phone in hand, looking up impact windows after a storm warning. Your page starts loading. The big project photo arrives late, the text jumps down just as they reach for the call button, and they tap a gallery thumbnail instead. Nothing broke, exactly. The page was just slow and shifty at the moment it mattered.</p>
<p>Google measures that experience with three numbers called Core Web Vitals. They are free to check, and Search Console already groups the trouble spots for you. This guide shows a window or door company owner how to read them and what usually needs fixing.</p>
<aside class="iws-steps"><strong>Quick steps</strong>
<ol>
<li>Open the Core Web Vitals report in Search Console and start with mobile.</li>
<li>Pick the page group with the worst status.</li>
<li>Test one example URL from that group in PageSpeed Insights.</li>
<li>Fix the usual causes: oversized or late-loading images, images without set dimensions, long script tasks.</li>
<li>Click Start tracking in the report and give it the 28-day window.</li>
</ol></aside>

<h2>What are Core Web Vitals?</h2>
<p>Google's Search Central documentation names three metrics:</p>
<ul>
<li><strong>Largest Contentful Paint (LCP)</strong> measures loading performance. Google says to "strive to have LCP occur within the first 2.5 seconds of the page starting to load."</li>
<li><strong>Interaction to Next Paint (INP)</strong> measures responsiveness, meaning how quickly the page reacts when someone taps or clicks. Google's target is "an INP of less than 200 milliseconds." INP became a stable Core Web Vital in 2024.</li>
<li><strong>Cumulative Layout Shift (CLS)</strong> measures visual stability, meaning how much the page jumps around while it loads. The target is "a CLS score of less than 0.1."</li>
</ul>
<p>Google's web.dev guidance says the number to judge is the 75th percentile of page loads, split across mobile and desktop. In plain terms, most of your visits, not just your best one, should hit the target.</p>
{{IMAGE:1}}

<h2>Do Core Web Vitals affect rankings?</h2>
<p>They count, but they are not the whole story. Google's page experience documentation says "Core Web Vitals are used by our ranking systems." The same page also says good results in reports do not guarantee top rankings, and that "Google Search always seeks to show the most relevant content, even if the page experience is sub-par."</p>
<p class="iws-quote"><strong>A fast page with thin content will not beat a genuinely useful page. Speed is how you stop losing the homeowner you already earned.</strong></p>
<p>So treat Core Web Vitals as part of a sound website, alongside clear service pages and an accurate business profile. Nobody can honestly promise a ranking change from a speed fix.</p>

<h2>Where to find your numbers</h2>
<p>There are two free places to look, and they answer different questions.</p>
<h3>Search Console: which pages have a problem</h3>
<p>The Core Web Vitals report in Search Console uses real-visitor data from the Chrome UX Report. It groups URLs "into pages that have a similar user experience" and labels each group Good, Need improvement, or Poor, separately for mobile and desktop. A group takes the status of its worst metric, so good INP does not cancel out poor CLS.</p>
<p>If your site is new or gets little traffic, the report may say "No data available." Google says a URL group needs enough data to appear, and URLs without it are left out. That is common for small contractor sites and does not mean anything is wrong.</p>
<h3>PageSpeed Insights: why one page is slow</h3>
<p>PageSpeed Insights shows two kinds of data. Field data is real-user data from the Chrome UX Report over the previous 28-day collection period. Lab data comes from Lighthouse, which tests the page in a simulated environment and produces the familiar score: 90 or above is good, 50 to 89 needs improvement, below 50 is poor.</p>
{{IMAGE:2}}
<p>The pass or fail line at the top ("Core Web Vitals assessment") comes from real visits: a page passes when the 75th percentile of all three metrics is good. If a single page lacks enough visits, PageSpeed Insights falls back to data for your whole site, or shows no real-user data at all. Use the lab score to find what to fix, and the field data to judge whether visitors actually feel the difference.</p>

<h2>The usual suspects on a window company site</h2>
<p>Window and door sites lean heavily on photos: before and after shots, product close-ups, project galleries. That makes images the first place to look.</p>
<ul>
<li><strong>Images without dimensions.</strong> Google's web.dev guide on layout shifts lists "images without dimensions" as a common cause of poor CLS. Its advice: "Always include width and height size attributes on your images and video elements," or reserve the space with CSS such as aspect-ratio.</li>
<li><strong>Embeds and ads without reserved space.</strong> The same guide lists ads, embeds, and iframes without dimensions, which covers things like an embedded map or a video added to a page. Web fonts are on the list too.</li>
<li><strong>The hero photo loading lazily.</strong> Lazy loading is useful further down a gallery, but web.dev's research on LCP suggests avoiding lazy loading for images that are above the fold. Your top project photo should load right away.</li>
<li><strong>Long script tasks.</strong> For INP, web.dev explains that script work can create long tasks on the main thread that delay a page's response to a tap. Its general advice for interaction code is to "do as little work as possible." Review chat widgets, sliders, and plugins you no longer use with your web developer.</li>
</ul>
<p>None of these require a new website. Most are settings in your theme, image plugin, or page builder, and a developer can confirm which apply to your pages.</p>

<h2>Check that the fix worked</h2>
<p>Once a fix is live, go back to the issue in the Core Web Vitals report and select <strong>Start tracking</strong>. Google describes this as starting "a 28-day monitoring session," and says that if the issue does not appear in any URLs during that window, it is considered fixed. Google also notes that starting tracking "does not trigger re-indexing or any other active behavior." It only watches. If the issue is still there, fix what is left and start a new validation.</p>
{{IMAGE:3}}
<p>Google changes its menus from time to time. If the button names look different, follow the current Search Console Help page linked below.</p>

<h2>Where speed fits in the bigger picture</h2>
<p>A fast page helps the visitor you already have. Getting more of them takes the basics covered in our guide to <a href="{{LINK:seo-for-window-companies}}">SEO for window companies</a>, and if you are building location pages, check them against our advice on <a href="{{LINK:city-pages-for-window-companies}}">city pages without duplicate content</a>. Once the site is in good shape, keep fresh proof coming with <a href="{{LINK:google-review-request-wording-window-companies}}">review requests that stay inside Google's rules</a>.</p>

<aside class="iws-takeaways"><strong>Key takeaways</strong>
<ul>
<li>Core Web Vitals are three numbers: LCP for loading, INP for responsiveness, CLS for visual stability.</li>
<li>Good means LCP within 2.5 seconds, INP under 200 milliseconds, and CLS under 0.1, at the 75th percentile of visits.</li>
<li>Google uses Core Web Vitals in ranking, but relevance comes first and good scores guarantee nothing.</li>
<li>Search Console shows which page groups struggle; PageSpeed Insights helps explain why one page is slow.</li>
<li>On photo-heavy contractor sites, start with image dimensions and a hero image that loads right away.</li>
<li>After a fix, Start tracking runs a 28-day check. It does not trigger re-indexing.</li>
</ul></aside>

<p class="iws-author">Written by Impact Windows SEO, a Fort Lauderdale SEO agency for window and door companies and a sister company of RankLogic SEO. Google's guidance quoted here was checked on December 17, 2026. Google updates its documentation, so check the current versions before making changes.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://developers.google.com/search/docs/appearance/core-web-vitals">Google Search Central: Understanding Core Web Vitals and Google search results</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/page-experience">Google Search Central: Understanding page experience in Google Search results</a></li>
<li><a href="https://support.google.com/webmasters/answer/9205520">Search Console Help: Core Web Vitals report</a></li>
<li><a href="https://developers.google.com/speed/docs/insights/v5/about">About PageSpeed Insights</a></li>
<li><a href="https://web.dev/articles/vitals">web.dev: Web Vitals</a></li>
<li><a href="https://web.dev/articles/optimize-cls">web.dev: Optimize Cumulative Layout Shift</a></li>
<li><a href="https://web.dev/articles/lcp-lazy-loading">web.dev: The performance effects of too much lazy loading</a></li>
<li><a href="https://web.dev/articles/optimize-inp">web.dev: Optimize Interaction to Next Paint</a></li>
</ul>
""",
        "faq": [
            ("What is a good Core Web Vitals score?",
             "Google's targets are LCP within 2.5 seconds, INP under 200 milliseconds, and CLS under 0.1. Google's web.dev guidance says to measure them at the 75th percentile of page loads, separately for mobile and desktop."),
            ("Do Core Web Vitals affect Google rankings?",
             "Google says Core Web Vitals are used by its ranking systems, but also that good scores do not guarantee top rankings and that it always seeks to show the most relevant content, even when page experience is weaker."),
            ("Why does Search Console say no data available for my site?",
             "The report uses real-visitor data from the Chrome UX Report. If a site is new or a group of pages does not have enough visits, Google leaves those URLs out of the report."),
            ("How long does Search Console take to confirm a fix?",
             "Selecting Start tracking begins a 28-day monitoring session. If the issue does not appear in any URLs during that window, Google considers it fixed. Starting tracking does not trigger re-indexing."),
        ],
    },
]

