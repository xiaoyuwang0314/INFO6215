# SummerNest Midterm: Decisions

记录 midterm 里已经定下来的决定。每条写清楚：决定了什么、为什么、依据从哪来、什么时候定的。
改了某个决定时，在原条目上更新，并在"变更"里写一句旧的是什么。
数字和细节以 `05-report_due-10-29/report-draft.md` 为准，这里只记决定本身。

---

## 产品

**D1. 做 SummerNest，不做 Wellwish**（2026-10-02）
- 依据：课堂投票，SummerNest 胜出。

**D2. 目标用户是跨城市实习的学生，host 和 renter 往往是同一个人**（2026-10-07）
- 为什么：离开 Seattle 去 SF 实习的人，Seattle 有房要转租，SF 要找房。一个用户同时带来供给和需求，用来解决 cold start。
- 状态：还没验证，是 R2 的一部分，MVP 里用 "I'm also looking for a room in ___" 字段测。

**D3. 验证房间，不只验证人**（2026-10-19）
- 内容：host 拿着 ID 在房间里拍照，加 5 张不同角度的房间照片，团队人工审核，通过后显示 "Room verified ✓"。
- 依据：TA 10/8、10/15 feedback（verify rooms not just people，can't see the room）。

**D4. Competition 表用分组完整列表，不给自己打满分**（2026-10-08）
- 为什么：外部 feedback 说表格"太完美"，我们接受了。SummerNest 在 "open to any student intern" 上是 ~。
- Kopa 已倒闭，放在 "What the table does not show" 里作为风险证据，不进表格。

## 商业模式

**D5. 发布和验证免费，$29 一年会员解锁完整信息和聊天，host 和 renter 都要付**（2026-10-19）
- 为什么：先保证供给（免费发布），在用户最想要的时候收费（renter 找到房，host 有消息在等）。一个 $29 覆盖两种角色，符合 D2。
- 变更：10/15 business case 是 $29 season pass，发布也要付费。

**D6. 保留 host 付费回复，不改成免费**（2026-10-27）
- 依据：Sagar 10/27 MVP feedback 建议考虑免费 host 回复，我们决定保留。
- 为什么：见 report Section 3 "Why hosts also pay to reply"。
- 退路：如果有消息的 host 里点 "Join to reply" 的不到 10%，下一轮改成 host 免费回复。

**D7. 转化率 base case 定 30%**（2026-10-27）
- 依据：自己做的问卷和访谈，30 人里 11 人愿意付（37%）。stated intent 偏高，所以往下取 30%。
- 状态：仍是假设，R1 测它。break-even 是 14.1%。

**D8. 40% relocation 估算先保留，不细化**（2026-10-27）
- 为什么：这是初步估算，MVP 阶段不需要那么细。在 Limitations 里说明它包含所有城市的搬迁。

**D9. 不抽租金佣金**（未写进 report）
- 理由：抽佣就要经手租金，法律和运营风险更大，固定会员费更简单。
- 状态：Aurora 2026-12-01 确认同意。变更：旧版标的是"待和 Aurora 确认"。

## MVP

**D10. Wizard of Oz MVP，前端是能用的 web app，验证靠人工**（2026-10-19）

**D11. 只做一个城市对：Seattle ↔ SF Bay Area，6 所学校**（2026-10-19）
- 学校：UW Seattle、Northeastern Seattle、SF State、USF、UC Berkeley、Stanford。
- 为什么：overlap 至少要两个城市，一对城市比四个城市更快攒够房源。
- 依据：TA feedback（start with 1-2 cities）。

**D12. 用 fake door 测付费意愿，不收真钱**（2026-10-19）
- 为什么：我们是 F-1 学生，课程项目不收钱。点击只能代表意愿，写进 Limitations。

## 交付物和流程

**D13. Final report 里的 Business Case 按 MVP 更新，不重交 03 作业**（2026-10-27）
- 依据：对 Sagar 10/27 feedback 的理解，由我们自己判断。

**D14. Final report 和 presentation 直接呈现最新方案，不写"和旧版相比改了什么"**（2026-10-23）

**D15. Report 用 Markdown 写，presentation 先做 HTML，PDF 和 PPTX 要用时再生成**（2026-10-27）
- AI citation 在 slides 里只放最后一页。
- Q&A 准备材料只留本地，不提交。

**D16. 课程文件夹做成 public GitHub repo，用链接发给 Aurora review**（2026-10-27）
- 不上传：Lean Startup PDF、Lecture slides、presentation-draft.md。

## 还没定的

- Team number，Canvas 文件名要用 `Team<N>_SummerNest`。
- 为什么选这 6 所学校（Q&A 里的 [confirm]）。
- D9 的理由要不要写进材料。
