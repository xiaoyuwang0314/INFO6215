# SummerNest Final: Decisions

记录 final project 里已经定下来的决定。每条写清楚：决定了什么、为什么、依据从哪来、什么时候定的。
改了某个决定时，在原条目上更新，并在"变更"里写一句旧的是什么。
Midterm 的决定见 `../midterm/decisions.md`，这里不重复，除非 final 改了它。

---

## 产品范围

**F1. Final 继续做 SummerNest，Year 1 范围不变：Seattle ↔ SF Bay Area，6 所学校**（2026-11-18）
- 依据：用户决定；midterm D11。
- Instructions 要求假设 MVP 已经做完并验证过，所以 final 按 Year 1 正式上线来写。

## Channels（01-channels, due 11-19）

**F2. Distribution = 直接用 mobile-first web app + 学校机构（career center、国际学生办公室、housing office）**（2026-11-18）
- 为什么：MVP 就是 web app（midterm D10）；一年只用一两次的工具，用户不想下载 app。拿到 offer 的学生本来就会去学校机构找帮助，这条渠道零成本，还带学校的信任背书。
- 依据：midterm D10，加上我们的判断。
- 考虑过但没选：native app（一年用一两次，不值得下载）；挂到 Facebook Marketplace 或 Furnished Finder 上（会失去对验证和 $29 paywall 的控制）。
- 变更（2026-11-18）：rubric 复查后补上"考虑过但没选"，回应 instructions 里的 "assessment"。旧版只有选了什么和理由。

**F3. 雇主渠道（公司 HR 把链接发给 incoming interns）暂时不放 distribution，先留给 extra credit partnerships，待定**（2026-11-18）
- 为什么：和班上其他组不一定能合作成，先留着备用。
- 依据：用户决定。

**F4. USP："Every room verified in person, matched to your internship dates, for $29 a year."**（2026-11-18）
- 为什么：三部分分别对应三个痛点：骗局（D3 room verification）、日期对不上、付费选项太贵（$29 vs Airbnb ~15.5%）。
- 依据：midterm D3、D5，report Section 1 和 benchmarks。

**F5. Promotion 排序：1 campus ambassadors + 学校渠道，2 Instagram，3 Facebook 房源群；不做电视、广播、报纸**（2026-11-18）
- 变更（2026-11-18）：旧版"不做"里还有 podcast，已删掉。原因：deck p. 12 显示 15-25 岁每周听 podcast 的有 38%，高于 46-55 岁（33%）和 56 岁以上（22%），不符合"这个年龄段最少用"的说法。
- 依据：课上 deck "Media and Marketing Statistics by Age"（`slides/` 文件夹）：
  - 15-25 岁 39% 反感网站广告（p. 18），所以把同学推荐放第一
  - Instagram 18-29 岁使用率 71%（p. 21），Facebook 70%（p. 20）
  - 18-34 岁主要用手机（p. 4）；传统电视、广播、报纸在这个年龄段最低（p. 6, 11, 14）
- X（42%）和 Pinterest（32%）覆盖率低于前两名，不优先。
- 时间：1 到 2 月先推 host，搜房高峰期（2 到 5 月）推 renter（midterm report timeline、critical path）。

**F6. Slides 上只放课上 deck 里有的平台，RedNote 一行带过，标为团队判断**（2026-11-18）
- 为什么：deck 里没有 TikTok、LinkedIn、RedNote、Snapchat 的数据。

**F7. 分页：Slide 1 = USP + Distribution，Slide 2 = Promotion**（2026-11-18）
- 为什么：USP 是两页共同的主线；雇主渠道拿掉后 distribution 一页放不满。
- 依据：用户让我放到合理的位置，由我们判断。

**TA 对 Channels slides 的反馈（2026-12-01 收到），final report 里要补：**
- T1. 学校机构是关键渠道，要简单说明怎么让它们愿意合作：我们给它们什么，它们为什么信任一个新服务。
- T2. 把 $6,000 预算和预期产出挂钩（比如每个 ambassador 招多少 host、广告带来多少注册），并且要和 Business Case 对得上。
- 依据：TA 邮件。整体评价是 "one of the strongest submissions"。

**F8. Campus ambassador 报酬改成 $100 加一个免费会员**（2026-12-01）
- 为什么：用户判断这样能带来更多客户和收入。
- 依据：用户决定。
- 变更：midterm report 是每校 1 人 × $500 = $3,000。人数和 $100 是一次性还是按学期付，还没定。
- 用在哪：final report 的 Channels 和 Business Case（回应 T2），不放进 Growth slides。

## Growth & Commercialization（02-growth, due 12-03）

**F9. Growth engine 选 viral**（2026-12-01）
- 为什么：host 和 renter 往往是同一个人（midterm D2），会员会把房源分享给同学。Paid 不适合，因为 LTV 只有一个会员费 $29。Sticky 不适合，因为一年只用一次。
- Ambassadors 和学校渠道只作为增长循环里"第一批用户"的来源，slides 上不算它们的成本。
- 依据：用户决定；Lecture 9 engines of growth（建议先选一个引擎）。

**F10. 定价维持 $29 一年，不做 early-bird，也不做 referral 折扣**（2026-12-01）
- 为什么：不好算，单一价格更容易解释。
- 依据：用户决定；midterm D5、D9（不抽佣金）。

**F11. Year 1 收入只在 midterm funnel 上加一个新假设：viral coefficient 0.3**（2026-12-01）
- 算法：midterm 2,666 个注册 × 1.3 = 3,466 个注册，30% 付费 = 1,040 个会员，× $29 ≈ $30,160（midterm 是 $23,200）。
- 0.3 是估计，slides 上要标出来。
- 依据：我的建议，用户同意；instructions 要求用新的 growth 假设更新收入。

## Strategic Partnerships（03-partnerships, due 12-10, extra credit）

**F12. 班级合作方选 Reowno（Pooja Kanth & Kavya Patel），接受她们提议的结构：只在 Seattle、互相推广、不涉及钱、non-exclusive、6 个月、提前 30 天通知退出**（2026-12-01）
- 为什么：受众都是 Seattle 学生；暑假要离开 Seattle 的学生是我们 host 的来源。零成本，不占 promotion 预算。条款简单就够了，rubric 没有要求合作复杂，只要求写清楚各方在乎什么、negotiation strategy 和 final terms。
- 依据：Reowno 的 Teams 消息；用户决定；instructions #2 和第 32 行（两组报告里的 term sheet 必须一致）。
- 会前准备：`03-partnerships_due-12-10/reowno-our-side.md`。各自的具体推广位置是我们的建议，会上一起定。
- 最终条款已定（2026-12-03），全文见 `03-partnerships_due-12-10/term-sheet.md`，报告里原样照抄，不改一个字。
- 变更（2026-12-03）：旧版只有我们提的基本结构。Reowno 补了四项：referral link 追踪加每月互报总数、不共享个人数据、推广文案和品牌对外发布前互相批准、具体日期 2027-01-01 到 2027-06-30。我们全部接受。Reowno 那边的推广对象也从"暑假要搬走的卖家"扩大到"暑假搬家或临时搬走的用户"。
- Negotiation strategy：collaborative，也就是双方利益一致，一起把整体利益做大。我们提出基本结构，对方补充细节，我们全部接受。原因是新加的条款同时保护双方，日期也覆盖我们 1 到 5 月的推广期（F5）。准备过的让步（延长期限）没有用上。
- 依据：Reowno 的回复和最终 term sheet（Teams 消息）；用户决定直接同意。

## 还没定的

- F3：雇主渠道最后放 distribution 还是 partnerships。（可以放进 partnerships Part 1 的真实公司评估，还没定）
- F8：ambassador 人数，以及 $100 是一次性还是按学期付。