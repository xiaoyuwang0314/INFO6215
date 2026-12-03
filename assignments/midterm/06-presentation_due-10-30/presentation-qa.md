# SummerNest: Q&A Prep (Oct 30)

Likely questions from Sagar and classmates, with short answers you can say out loud. Every answer comes from our final report; the section is in brackets so you can check it. Items marked **[confirm]** are not in the report, so agree on them before class.

---

## Product

**1. Which 6 schools?**
Seattle: UW Seattle and Northeastern Seattle. SF Bay Area: SF State, USF, UC Berkeley and Stanford. That's about 148,000 students in total. [Report 2, Model scope; Revenue funnel]
**[confirm]** Why these six: our own campus plus the large, well-known schools in each metro. More schools, such as San Jose State, could come after the MVP.

**2. Why only Seattle and the Bay Area?**
Overlap only works between two cities. A student leaving Seattle for an SF internship lists their Seattle room and searches in SF. One city pair builds enough listings faster than four cities would, so we avoid a cold start everywhere at once. [Report 3, Design choices]

**3. How does room verification work?**
The host uploads a photo of themselves holding their ID inside the room, plus 5 photos from different angles. We review each one by hand. If it passes, the listing gets a "Room verified ✓" badge. [Report 3, Requirement 1]

**4. Can't someone still fake it?**
It's much harder than on a free board: they need a school email, their ID and their face in that exact room, and a person checks it. It isn't perfect, so if a listing fails, we remove it and block the account. Reviews after a stay and LinkedIn or ID checks come later. [Report 3, Requirements; Risk mitigation]

**5. Why would anyone use this instead of Facebook groups or RedNote?**
Those are free, but nothing is verified and you can't filter by your dates. Scams are the number one pain we heard. We add verified rooms and date search, in English, for international students too. [Report 1, Segments; Competition]

**6. Why not just use Airbnb?**
Airbnb is trusted, but it isn't built for 2 to 4 month student sublets, and it's expensive. The host fee alone on a $1,500/month room for 3 months is about $700. We offer verification at student-to-student rent. [Report 1, Competition; Report 2, Benchmarks]

**7. Kopa tried something similar and shut down. Why would you succeed?**
Honestly, we don't know yet, and that's exactly why we test before building more. Our MVP costs about $850, covers one city pair, and tests willingness to pay first. If the numbers fail, we pivot early. [Report 1, What the table does not show; Report 4]

**8. Who handles the lease and the money? What about legal risk?**
The sublease is arranged directly between members. We don't take rent or sign the lease, which keeps us out of the transaction. We budgeted $2,000 for a legal review of our terms. [Report 1, Product description; Report 2, P&L]

**9. What about interns who aren't students?**
At launch, sign-up needs a .edu email from the 6 schools, because that verifies students for free. LinkedIn or ID checks for non-students come later. [Report 3, Later]

---

## Business case

**10. Why $29?**
It sits close to the free options and far below the paid ones. Furnished Finder charges hosts $199 a year, and Airbnb's fee is around $700. $29 is less than 1% of a summer's rent. [Report 2, Benchmarks; Why 30% conversion]

**11. Why do hosts pay to reply? Won't that hurt supply?** (Sagar asked this)
Posting and verification are free, so listings aren't blocked, and renters see every verified room. Hosts pay only when renters are already waiting ("You have 3 messages"). Many hosts are also renters in the other city, and one $29 covers both. If fewer than 10% of hosts with messages join, we make replies free. [Report 3, Why hosts also pay to reply]

**12. How do you justify 30% conversion?**
We surveyed 30 people and 11 said they'd pay, which is 37%. People overstate what they'll pay, so we planned on 30%. Our users have an internship offer and a move-in date, so their intent is high. They also see the paywall only after finding a room that matches. 30% is still our main assumption, and the MVP tests it. [Report 2, Why 30% conversion]

**13. When do you break even?**
At about 376 members, which is 14.1% of sign-ups paying. Fixed costs are $10,100, and each member contributes $26.86. [Report 2, Key ratios]

**14. What if conversion is only 5%?**
We lose about $6,500. That's why willingness to pay is our riskiest assumption and the first thing the MVP tests. [Report 2, Sensitivity]

**15. Users only need this once or twice. Isn't lifetime value low?**
Yes, about $29. That's why customer acquisition cost has to stay low: our estimate is $7.50 per member, through campus ambassadors and school email. [Report 2, Key ratios; R3]

**16. Isn't 40% "relocate to another city" too high, since you only cover two cities?**
Fair point. It counts every student who moves for an internship, not only Seattle and Bay Area moves. It's a first estimate, and the MVP data will show the real share. We list it as a limitation. [Report 2, Revenue funnel; Report 4, Limitations]

**17. Why not take a commission on rent like Airbnb?**
We'd have to handle rent payments, which brings more legal and operational risk. A flat membership is simpler and keeps us out of the transaction. **[confirm]** This reasoning isn't written in the report.

---

## MVP and next steps

**18. Why a fake door and not real payments?**
We're F-1 students, so we won't collect real money for a class project. The "Unlock for $29" button records the click, which measures intent. We know a click isn't a payment, so real conversion will likely be lower. [Report 3, MVP definition; Report 4, Limitations]

**19. How do you solve the cold start?**
Supply first. Ambassadors and our own networks recruit hosts until there are 30 verified rooms per city, before we open search to renters. If hosts are slow, we post in existing Facebook and RedNote groups inviting hosts to list for free. [Report 4, Critical path; Risk mitigation]

**20. What would make you pivot?**
If fewer than 8% of verified sign-ups click "Unlock," or customer acquisition costs more than $5 per sign-up, we rethink. If fewer than 10% of hosts join to reply, we make replies free. [Report 4, Metrics for success]

**21. How long, and how much, to test this?**
One 9-week cycle, January to early March 2027, for about $850. On March 8 we decide whether to pivot or persevere. [Report 4, Timeline; Budget]

**22. Why manual review instead of automation?**
It's the cheapest way to offer verification at launch, a Wizard of Oz MVP. We automate only if users show they value it. [Report 3, Design choices]
