# SummerNest: Final Report

INFO 6215, Fall 2026
Xiaoyu Wang and Aurora Ouyang
December 17, 2026

<!-- Draft notes for the team (delete before export):
- Built from the four component slides, plus every TA suggestion (T1 to T9 in ../decisions.md). Each one is tagged [T#] in a comment so we can check them off.
- Numbers changed from the slides: ambassador cost is now $1,200 (F8), so fixed costs, break-even and CAC are updated. The Growth slide said break-even was 376 members. It is now 309.
-->

---

## 1. Product Summary

### Product description

SummerNest is a verified sublet marketplace for students who move to another city for a summer internship. We launch with one city pair, Seattle and the San Francisco Bay Area, at 6 schools: UW Seattle, Northeastern Seattle, SF State, USF, UC Berkeley and Stanford.

Hosts list their empty room for free. To get the "Room verified ✓" badge, they upload a photo of themselves holding their ID inside the room, plus five photos from different angles, and our team reviews each one. Renters search by city and internship dates and see a free preview: a summary, one cover photo and the badge. A $29 one-year membership unlocks all photos, full details and chat. The sublease itself is arranged directly between members.

![Renter view: a verified listing with locked details](../../midterm/04-mvp_due-10-22/mockup-renter.png) ![Host view: verify the room, then join to reply](../../midterm/04-mvp_due-10-22/mockup-host.png)

*Figure 1. SummerNest app mock-ups from our midterm MVP.*

### Customer segments and jobs to be done

| | Renters: interns moving to a new city | Hosts: students leaving for the summer |
|---|---|---|
| Job to be done | Find a room near my internship for exactly my dates, before I arrive | Cover my rent while I'm away, with someone I trust in my room |
| Biggest pains | Scams and fake listings; can't see the room before paying; dates rarely line up | Paying rent on an empty room; endless messages and no-shows; not knowing who moves in |
| Value proposition | Verified rooms that match your internship dates, from anywhere | Fill your room with a verified student whose dates match |

The two segments overlap. A student leaving Seattle for an SF internship has a room to fill in Seattle and needs one in SF. One $29 membership covers both roles, and one sign-up can add both supply and demand. Section 4 adds a third side, employers.

---

## 2. Channels: Distribution and Promotion

### Unique selling proposition

**Every room verified in person, matched to your internship dates, for $29 a year.**

Each part answers one pain: scams (verified rooms), dates that don't line up (date matching) and paid options that cost too much ($29 against about $700 in Airbnb fees for a summer).

### Distribution

| Channel | How it works | Why |
|---|---|---|
| Mobile-first web app | Sign up with a school email from one of our 6 launch schools. No download | Students need us once or twice in college, so they won't install an app. The web app is the product we validated in the MVP |
| School offices | Career centers, international student offices and housing offices list SummerNest as a summer housing resource for students with internship offers | Students with an offer already go to these offices for help. It costs us nothing, and the school's name builds trust in a market full of scams |

**Considered, not chosen:** a native app (used once or twice, not worth a download), and listing on Facebook Marketplace or Furnished Finder (we would lose control of verification and the $29 paywall).

<!-- [T1] -->
**How we get school offices on board.** These offices already field questions about summer housing and see students lose deposits to scams. We give them a free, verified resource to share, with no ads and no fees for the school or the student to list. We only ask them to add a link to their housing or internship resource page. Three things make a new service easier to trust:
- Every room is checked by a person before it gets the badge.
- We charge no commission and never handle rent money.
- Students sign up with their school email, so every user belongs to a partner school.

We start with the UW Career & Internship Center and the international student offices, since international students have the fewest local contacts and are the most exposed to scams.

### Promotion

Our users are 18 to 24. We prioritized channels using the class data, "Media and Marketing Statistics by Age."

| Priority | Channel | Target | Why |
|---|---|---|---|
| 1 | Campus ambassadors, 2 per school | Hosts and renters | 39% of 15 to 25 year olds dislike ads on websites (p. 18). A classmate's recommendation works better than a banner |
| 2 | Instagram: targeted ads and posts showing real verified rooms | Renters | 71% of 18 to 29 year olds use Instagram, the highest of any platform in the data (p. 21). We sell seeing the room, and Instagram is built for photos |
| 3 | Facebook housing groups: free posts inviting hosts to list | Hosts | 70% of 18 to 29 year olds use Facebook (p. 20), and sublet posts already live in these groups |
| Skip | TV, radio, print | | This age group uses each of these the least of any age group (p. 4, 6, 11, 14) |

Team judgment, not in the class data: RedNote posts reach the international students at our launch schools.

**Timing:** January to February, we recruit hosts first, because a renter who finds an empty site won't come back. February to May, we push renters during peak search season.

<!-- [T2] -->
### Promotion budget and expected results

| Channel | Cost | Expected result (estimate) | Cost per sign-up |
|---|---|---|---|
| Campus ambassadors: 12 (2 per school), $100 each plus a free membership, paid once for the spring season | $1,200 | 10 verified rooms and 100 sign-ups each: 120 rooms, 1,200 sign-ups | $1.00 |
| Social ads (Instagram, Facebook) | $3,000 | 1,466 sign-ups | $2.05 |
| **Total** | **$4,200** | **2,666 sign-ups from our channels** | **$1.58** |

These 2,666 sign-ups are the starting point of the revenue funnel in Section 3, so the two sections use the same numbers. 120 verified rooms is double the 60 rooms (30 per city) we set as the minimum before pushing renters. Our target cost per sign-up is $2.25 or less, and both channels come in under it.

Ambassadors are paid once, not per semester, because all of their work falls in the spring search season. Two per school lets one focus on international students and one on domestic students. The free membership lets them list and reply on the platform, so they can show classmates how it works. Each ambassador gets a unique sign-up link, so we can see which ones bring in rooms and sign-ups.

---

## 3. Growth & Commercialization

### Engine of growth: viral

Our hosts and renters are often the same students. Every member has a room to share or a friend moving to the same city.

1. **Seed:** school offices and campus ambassadors bring the first members at our 6 schools.
2. **Share:** hosts send their verified listing to classmates. Renters send good finds to friends moving to the same city.
3. **Sign up:** friends join through the link with their school email.
4. **Pay:** they buy a $29 membership to chat, then share their own listings, and the loop starts again.

**Why not the other two engines.** Paid: a member pays $29 once a year, which leaves little profit to fund ads. Sticky: students need us once or twice in college, so repeat use is low.

<!-- [T3] -->
**Sharing helps, but it can't grow SummerNest on its own.** Our estimated viral coefficient is 0.3, so each member brings in less than one new member. Every season, new interns get offers, so school offices and ambassadors keep bringing in new members while sharing adds 30% on top.

### Metrics we track

| Metric | How we measure it | Target |
|---|---|---|
| Viral coefficient | New sign-ups from members' share links ÷ members. Every share link carries the member's ID | ≥ 0.3 (estimate) |
| Sign-up to paid | % of verified sign-ups who buy the $29 membership | 30% (break-even: 309 members, 8.9%) |
| Host join-to-reply | % of hosts with waiting messages who pay to reply | ≥ 10% (below this, hosts reply free) |
| Cost per sign-up | Marketing spend ÷ sign-ups, per channel | ≤ $2.25 |

### Monetization

- **Value we charge for:** access to verified, date-matched rooms and the people behind them.
- **How:** posting and room verification are free, which keeps listings coming in. A $29 one-year membership unlocks all photos, full details and chat. Renters and hosts both need it to send or reply to messages.
- **No commission on rent:** we never handle rent money, so legal and operating risk stays low.

### Pricing: $29 a year, one price

| Why this price | Detail |
|---|---|
| Value-based | Priced against what students compare us with. Airbnb takes about 15.5% from hosts, about $700 on a $1,500/month room for 3 months. Furnished Finder charges landlords $199 a year. $29 is less than 1% of a summer's rent |
| One price for both roles | Many members both list a room and rent one. One $29 covers both |
| Yearly, not monthly | The search runs across a few months, so students decide once per year |

We don't offer early-bird or referral discounts. One price is easier to explain and to plan around.

<!-- [T4] -->
### Why we expect 30% of sign-ups to pay

- **You must pay to chat.** The free preview shows a verified room that matches your dates, but you can't contact the host without a membership. Students pay at the moment they have found something they want.
- **Every sign-up has a real need.** People who sign up already have an internship offer in another city and a move-in date. They aren't casual browsers.
- **Our survey.** 11 of 30 people we surveyed and interviewed (37%) said they would pay $29. Stated intent usually runs higher than real payment, so we set our base case lower, at 30%.
- **Small next to the stakes.** $29 is less than 1% of a summer's rent, and far less than losing a deposit to a scam.

Break-even is 8.9%, so even at half our target we still make a profit (see sensitivity below).

### Year 1 revenue

| Step | Number |
|---|---|
| Sign-ups from our channels | 2,666 |
| Plus viral: each member brings 0.3 new sign-ups (estimate) | × 1.3 = 3,466 |
| Buy the $29 membership (30%) | 1,040 members |
| **Year 1 revenue** | **1,040 × $29 ≈ $30,160** |

Our midterm estimate was $23,200. The increase comes only from the viral assumption.

### Year 1 P&L

| Line | Calculation | Year 1 |
|---|---|---|
| **Revenue** | 1,040 × $29 | **$30,160** |
| Payment processing | $1.14 per charge (Stripe 2.9% + $0.30) × 1,040 | ($1,186) |
| Customer support | $1 per member (estimate) | ($1,040) |
| **Gross profit** | 93% margin | **$27,934** |
| Campus ambassadors | 12 × $100 | ($1,200) |
| Social ads | Estimate | ($3,000) |
| Hosting and software | ~$175 / month (estimate) | ($2,100) |
| Legal review of terms (one time) | Estimate | ($2,000) |
| **Operating profit** | 65% margin | **$19,634** |

Founders are unpaid in Year 1 and review room photos by hand. The 12 free ambassador memberships are not counted as revenue.

- Contribution per member: $26.86 ($29 minus $1.14 Stripe and $1 support)
- Fixed costs: $8,300
- Break-even: about 309 members, or 8.9% of sign-ups paying
- CAC (marketing ÷ members): $4.04, against a lifetime value of about one membership ($29)

| Sign-up to paid | Members | Operating profit |
|---|---|---|
| 30% (base) | 1,040 | +$19,634 |
| 15% | 520 | +$5,667 |
| 8.9% (break-even) | 309 | ~$0 |
| 5% | 173 | −$3,653 |

<!-- [T5] -->
### Beyond Year 1

| | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| City pairs | 1 (Seattle ↔ Bay Area) | 2 | 3 |
| Schools | 6 | 12 | 18 |
| Revenue (rough estimate) | $30,160 | ~$60,000 | ~$90,000 |

We add one city pair and 6 schools a year, and assume each school brings in about the same revenue as in Year 1 (about $5,000). The next pair would link one of our cities to another intern hub. This view leaves out employer sales (Section 4) and members who return in a later year, so it is conservative.

---

## 4. Multi-sided Platform

SummerNest already connects two sides, hosts and renters. We add a third side: **employers** that hire summer interns in Seattle and the Bay Area.

### Value proposition and monetization for each side

| Side | Job to be done | What SummerNest gives them | Monetize or subsidize |
|---|---|---|---|
| Hosts | Sublet my room while I'm away for the summer | Free listing and room verification, matched to renters with the right dates | Subsidize listing. Pay $29 only to reply |
| Renters | Find a safe room for my internship dates | Verified rooms matched to internship dates | Monetize: $29 a year |
| Employers (new) | Get incoming interns housed and ready on day one | One trusted place to send interns for verified housing. A recruiting perk | Monetize: buy $29 memberships for their interns in bulk |

<!-- [T8] -->
**Hosts: subsidized, then paid.** Hosts list their room and get it verified for free. That is where we subsidize them, because without rooms there is nothing for renters to find. Hosts pay $29 only when they want to reply to renters, which is when a deal is in sight. If fewer than 10% of hosts with waiting messages pay to reply, we will let hosts reply for free and charge only renters.

**What employers get.** Beyond buying memberships in bulk, each employer gets a simple housing dashboard. It shows which of their interns have found a verified room and which still need help, so HR can follow up before day one instead of hearing about problems in the first week. This gives employers a reason to pay and to come back each summer. The price stays at $29 per intern.

### The flywheel

1. More verified rooms
2. More renters find a match
3. Hosts get more messages and pay to reply
4. More hosts list their rooms, and the loop starts again

Employers speed it up: one employer brings a whole intern class with fixed dates, so hosts know demand is coming.

### Kick-starting the flywheel

| Side | When | Focus | Why |
|---|---|---|---|
| Hosts | First, January to February | Free listing and verification. Ambassadors and school offices | Verified rooms are the scarce side. Renters only come if rooms are there |
| Renters | February to May | Peak search season. Many are our own hosts heading to the other city | They are already searching, so they are easy to reach |
| Employers | Once rooms are live | 2 to 3 employers for summer 2027, reached through school career centers | Harder to sign, so we need rooms to show them first |

As in Section 3, sharing alone won't keep the flywheel turning. School offices and ambassadors bring in new members every season.

### Preventing disintermediation

- **We charge before contact, not on the deal.** Members pay $29 to chat. There is no commission on rent, so a deal made off the platform costs us nothing.
- **Contact details stay hidden** until both sides are members.
- **Trust lives on SummerNest.** The "Room verified ✓" badge, date matching and scam reports only work on the platform.
- **Employers renew each year.** One membership per intern, plus the housing dashboard, is cheaper and easier than finding housing intern by intern.

---

## 5. Strategic Partnerships (Extra Credit)

### Partnership strategy

| Partner type | Real company | Relationship | Why them |
|---|---|---|---|
| School offices (trust and reach) | UW Career & Internship Center, plus career and international student offices at our 6 schools | Channel partner. No money | Students with offers already ask them for help. We give them a free, verified housing resource, so fewer students get scammed |
| ID verification (scale) | Persona (first choice), Stripe Identity (backup) | Vendor. We pay per check | Checking IDs by hand won't scale. Persona has a free startup plan. Stripe Identity is about $1.50 a check (estimate from third-party reviews). Room photos stay with our team |
| Renters insurance (extra value) | Lemonade | Referral partner | Covers Washington and California, from about $5 a month. Renters see it after they book |

How we chose them: school offices give us trust and reach at no cost (see Section 2). For ID checks we compared two vendors. Persona's free startup plan fits our Year 1 volume, and Stripe Identity is the backup because it is simple to add. Lemonade sells renters insurance online, in both of our states, at a price students can afford.

**How the Lemonade referral works.** After a renter books, we show a link to Lemonade renters insurance. We will ask Lemonade for a referral fee for each policy sold through our link. If they don't offer one, we keep the link anyway as a free extra for renters, because it helps them move in safely. Either way, it costs us nothing, and we don't build it into our revenue forecast.

### Class partnership: Reowno

**Reowno** (Pooja Kanth and Kavya Patel) is a used furniture marketplace for students in Seattle. Reowno reached out to us after seeing SummerNest on the class project list.

**What mattered to each team**

| SummerNest | Reowno |
|---|---|
| More hosts: students leaving Seattle for the summer | More buyers: students arriving in Seattle |
| Visibility during our February to May search season | Clear tracking and control over their brand |

**Negotiation strategy: collaborative.** Our interests were aligned, so we aimed to grow the value for both sides rather than win points. Reowno proposed a simple structure: non-exclusive cross-promotion, no money, Seattle only, six months. We agreed in principle and suggested where each team would place the other's link. Reowno then added referral tracking, a no-data-sharing rule, approval of each other's promotional wording, and fixed dates. We accepted all of these.

**What we would not have accepted.** Before the meeting, we set our limits:
- **Exclusivity**, because it would block us from working with other partners.
- **Any payment or revenue share**, because the value is roughly equal on both sides and our budget is small.
- **Sharing users' personal data**, because our users trust us with photos of their IDs.
- **A term that ends before May**, because it would miss our peak search season.

**Why accepting was the right choice.** Reowno's proposal stayed inside all four limits. Every term they added protects both teams: tracking shows whether the partnership works, the data rule protects our users, and brand approval keeps either team from overpromising. The dates, January 1 to June 30, 2027, cover our whole search season. We had prepared one concession, a longer term to cover Reowno's August to September peak, but we didn't need it.

**Final agreed term sheet** (identical in both teams' reports)

**SummerNest x Reowno — Final Agreed Term Sheet**

| Term | Agreed terms |
|---|---|
| Parties | SummerNest — Xiaoyu Wang and Aurora Ouyang; Reowno — Pooja Kanth and Kavya Patel. |
| Purpose and scope | Reciprocal promotion to help students find temporary housing and used essentials in Seattle. The partnership covers Seattle only. |
| SummerNest’s responsibility | SummerNest includes the Reowno link in move-in information after a Seattle booking is confirmed. |
| Reowno’s responsibility | Reowno shows SummerNest to users planning a summer move or temporary relocation. |
| Measurement and reporting | Each team uses a separate referral link to track visits and sign-ups and shares aggregate visit and sign-up counts monthly. |
| Customer data | Neither team shares personal customer data with the other. |
| Promotional approval | Each team approves the other’s promotional wording and use of its branding before publication. |
| Financial terms | No payments, referral fees or revenue sharing between the teams. |
| Exclusivity | Non-exclusive. Both teams may work with other partners. |
| Term | Six months, from January 1 to June 30, 2027. |
| Exit | Either team may end the partnership with 30 days’ written notice to the other team. |

---

## Sources

- Ries, Eric. *The Lean Startup*. Crown Business, 2011 (engines of growth, Ch. 10).
- INFO 6215 Lecture 9, "Growth & Monetization" (engines of growth, value-based pricing).
- INFO 6215 class activity deck, "Media and Marketing Statistics by Age" (Statista; data from Pew Research Center 2021, Nielsen 2020, AudienceProject 2018 to 2020).
- INFO 6215 Week 11 in-class activity, Vinted multi-sided platform worksheets.
- SummerNest Midterm Report, October 29, 2026 (enrollment funnel, survey, P&L base, benchmarks).
- Airbnb host fees and Furnished Finder pricing, as cited in our Midterm Report.
- UW Career & Internship Center, careers.uw.edu. Accessed December 2026.
- Persona, withpersona.com/pricing. Accessed December 2026.
- Stripe Identity, stripe.com/identity. Accessed December 2026.
- Lemonade renters insurance, lemonade.com/renters. Accessed December 2026.
- SummerNest x Reowno Final Agreed Term Sheet, December 3, 2026.

## AI Use

"Help plan and draft the Final Report for SummerNest, a verified sublet marketplace for interns, from our component slides and TA feedback" prompt. *Claude*, Opus 5.5 version, Anthropic, 15 Dec. 2026, claude.ai.

We used Claude to organize our component slides into a report, check our numbers, and draft wording from our decisions. The product decisions, survey data and partnership negotiation are our own.
