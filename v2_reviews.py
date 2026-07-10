"""Independent D3 transfer prompts and later-review production tasks."""


D3_TRANSLATIONS = {
    # ch01
    "make an effort": (
        "主持人特意照顾第一次参加活动的人，让他们也能加入谈话。",
        "The host made an effort to include people attending the event for the first time.",
    ),
    "a lot of": (
        "旧硬盘里存了很多照片，但没有一份可靠备份。",
        "The old drive contains a lot of photos but has no reliable backup.",
    ),
    "interested in": (
        "如果你对老建筑感兴趣，周六有一场免费的步行导览。",
        "If you are interested in old buildings, there is a free walking tour on Saturday.",
    ),
    "able to": (
        "系统更新后，用户终于可以一次导出整年的记录。",
        "After the update, users are able to export a full year of records at once.",
    ),
    "basic idea": (
        "这个预约系统的核心是让急诊需求优先，而不是简单地先到先得。",
        "The basic idea of the booking system is to prioritize urgent needs rather than serve everyone strictly in arrival order.",
    ),
    "opportunity for": (
        "临时负责会议，为她提供了展示组织能力的机会。",
        "Running the conference temporarily created an opportunity for her to demonstrate her organizational skills.",
    ),
    "concentrate on": (
        "装配精密零件时，工人必须专心观察每个细小偏差。",
        "Workers must concentrate on every small variation when assembling precision parts.",
    ),
    "effective method": (
        "给顾客发送实时配送状态，是减少重复咨询的有效办法。",
        "Sending customers live delivery updates is an effective method for reducing repeated inquiries.",
    ),
    "limited time": (
        "面试只剩十分钟，我们先讨论最重要的项目经历。",
        "We have limited time left in the interview, so let us discuss the most important project experience first.",
    ),
    "available resources": (
        "暴雨切断道路后，救援队根据现有人员和设备重新安排了任务。",
        "After the storm blocked the road, the rescue team reorganized its available resources.",
    ),

    # ch02
    "solution to": (
        "增加停车位并不是校门口拥堵的唯一解决办法。",
        "Adding parking spaces is not the only solution to congestion outside the school.",
    ),
    "problem with": (
        "这份在线表格的问题是，关闭页面后不会保存草稿。",
        "The problem with the online form is that it does not save a draft when the page closes.",
    ),
    "real problem": (
        "厨房并不缺人，真正的问题是所有订单都挤在同一个工作台。",
        "The kitchen is not short of staff; the real problem is that every order passes through one workstation.",
    ),
    "cause of": (
        "工程师花了一整天才找到水压突然下降的原因。",
        "The engineers spent a full day identifying the cause of the sudden drop in water pressure.",
    ),
    "common mistake": (
        "买保险时，只比较月费而不看免赔额是常见错误。",
        "Comparing only the monthly price and ignoring the deductible is a common mistake when buying insurance.",
    ),
    "face a challenge": (
        "旅游淡季到来时，这家新店将面临维持现金流的挑战。",
        "The new shop will face the challenge of maintaining cash flow during the quiet tourist season.",
    ),
    "make a mistake": (
        "我核对发票时发现自己把同一笔运费算了两次。",
        "I realized that I had made a mistake by counting the same delivery charge twice.",
    ),
    "afraid of": (
        "团队不应该因为害怕负面反馈，就只邀请满意的顾客参加调查。",
        "The team should not invite only satisfied customers because it is afraid of negative feedback.",
    ),
    "major problem": (
        "对这个村庄来说，桥梁关闭的最大问题是救护车需要绕行四十分钟。",
        "A major problem with the bridge closure is the forty-minute detour for ambulances.",
    ),
    "serious issue": (
        "未经同意公开顾客地址，是严重的隐私问题。",
        "Publishing customer addresses without permission is a serious privacy issue.",
    ),

    # ch03
    "the findings suggest that": (
        "访谈结果表明，员工离职更多是因为晋升机会少，而不是工资低。",
        "The findings suggest that limited promotion opportunities matter more to employees than low pay.",
    ),
    "this is supported by": (
        "研究人员认为新涂层更耐磨，六个月的现场测试支持这一判断。",
        "The researchers believe the new coating is more durable, and this is supported by six months of field testing.",
    ),
    "strong evidence": (
        "多家独立实验室得到相同结果，构成了有力证据。",
        "The same result from several independent laboratories provides strong evidence.",
    ),
    "draw a conclusion": (
        "在了解没有回复问卷的人之前，我们不该从结果中下定论。",
        "We should not draw a conclusion from the results before considering who did not answer the survey.",
    ),
    "based on": (
        "维修优先级应根据安全风险确定，而不是根据谁抱怨得最响。",
        "Repair priorities should be based on safety risk, not on who complains the loudest.",
    ),
    "clear evidence": (
        "同一处裂缝每周都在扩大，清楚表明问题仍在发展。",
        "The crack growing every week is clear evidence that the problem is continuing.",
    ),
    "reliable source": (
        "查询药物相互作用时，应使用医院或专业药师提供的可靠来源。",
        "Use a reliable source from a hospital or qualified pharmacist when checking drug interactions.",
    ),
    "this is consistent with": (
        "夜间订单较少的结果，与去年同一时期的数据一致。",
        "The lower number of evening orders is consistent with the data from the same period last year.",
    ),
    "taken together, these findings suggest that": (
        "综合事故记录、司机访谈和现场观察来看，这个路口需要重新设计。",
        "Taken together, these findings suggest that the intersection needs to be redesigned.",
    ),
    "example of": (
        "这座改造后的仓库，是旧工业建筑重新利用的一个好例子。",
        "The converted warehouse is a good example of an old industrial building being reused.",
    ),

    # ch04
    "this suggests that": (
        "周日延长营业后客流没有增加，这说明时间可能不是主要障碍。",
        "Customer numbers did not rise after longer Sunday hours, and this suggests that opening time is not the main barrier.",
    ),
    "significant impact": (
        "新的边境检查对容易变质的食品运输产生了显著影响。",
        "The new border checks have had a significant impact on deliveries of perishable food.",
    ),
    "negative impact": (
        "夜间施工持续数月，可能会对附近居民的睡眠产生负面影响。",
        "Months of night construction may have a negative impact on nearby residents' sleep.",
    ),
    "influence on": (
        "经理是否公开承认错误，会影响团队以后是否愿意报告问题。",
        "Whether managers admit mistakes openly has an influence on the team's willingness to report future problems.",
    ),
    "result of": (
        "排队时间缩短，是增加服务窗口和简化表格共同作用的结果。",
        "The shorter queue was the result of both additional service desks and a simpler form.",
    ),
    "important role": (
        "社区护士在帮助老年患者理解出院说明方面发挥重要作用。",
        "Community nurses play an important role in helping older patients understand discharge instructions.",
    ),
    "effect on": (
        "试点将跟踪免费早餐对学生上午出勤率的影响。",
        "The pilot will track the effect of free breakfast on morning attendance.",
    ),
    "key factor": (
        "对夜班员工来说，可靠的回家交通是是否接受岗位的关键因素。",
        "Reliable transport home is a key factor for employees deciding whether to accept night work.",
    ),
    "this implies that": (
        "设备只在潮湿天气失灵，这意味着密封可能已经损坏。",
        "The equipment fails only in wet weather, and this implies that a seal may be damaged.",
    ),
    "play a role": (
        "除了价格，售后支持也会影响企业选择哪家供应商。",
        "After-sales support plays a role in which supplier a business chooses, along with price.",
    ),

    # ch05
    "responsible for": (
        "活动协调员负责确认场地保险在活动当天仍然有效。",
        "The event coordinator is responsible for confirming that the venue insurance remains valid.",
    ),
    "essential to": (
        "准确的库存记录对于在召回期间找到受影响产品至关重要。",
        "Accurate inventory records are essential to locating affected products during a recall.",
    ),
    "with respect to": (
        "就维修责任而言，租约中的两项条款似乎互相矛盾。",
        "With respect to repair duties, two clauses in the lease appear to contradict each other.",
    ),
    "apply for": (
        "餐厅计划申请延长露台营业时间。",
        "The restaurant plans to apply for longer opening hours for its terrace.",
    ),
    "in most cases": (
        "大多数情况下，顾客可以在购买后三十天内退回未使用的商品。",
        "In most cases, customers can return unused items within thirty days of purchase.",
    ),
    "suitable for": (
        "这个统计方法适合大型样本，但不适合只有八名参与者的试验。",
        "The statistical method is suitable for a large sample, not a trial with only eight participants.",
    ),
    "meet a requirement": (
        "仅仅加一道锁并不能满足保险公司的安全要求。",
        "Adding one lock is not enough to meet the insurer's security requirement.",
    ),
    "it should be noted that": (
        "应当指出，投诉数量增加的同时，顾客总数也翻了一倍。",
        "It should be noted that the number of customers doubled while complaints increased.",
    ),
    "pay for": (
        "合同没有说明谁来承担移除旧设备的费用。",
        "The contract does not state who will pay for removing the old equipment.",
    ),
    "it is important to note that": (
        "需要注意的是，试用价格只在前三个月有效。",
        "It is important to note that the introductory price applies only to the first three months.",
    ),

    # ch06
    "ask for": (
        "如果房间与预订照片明显不符，可以要求退款。",
        "You can ask for a refund if the room is clearly different from the booking photos.",
    ),
    "talk about": (
        "签合同前，我们需要谈清楚加班和周末支持。",
        "We need to talk about overtime and weekend support before signing the contract.",
    ),
    "I get your point": (
        "我明白你的意思，但把所有资金都花在外观上仍然风险太大。",
        "I get your point, but spending the entire budget on appearance is still too risky.",
    ),
    "what I mean is": (
        "我的意思是先做一个小范围测试，而不是立刻全面上线。",
        "What I mean is that we should run a small test before launching everywhere.",
    ),
    "similar to": (
        "这次故障和去年那次相似，但发生在系统的不同部分。",
        "This failure is similar to last year's incident, although it occurred in a different part of the system.",
    ),
    "raise a question": (
        "同样的工作由不同员工完成时差异很大，这对培训质量提出了疑问。",
        "The wide variation between employees raises a question about the quality of the training.",
    ),
    "I see what you mean": (
        "我理解你的意思；便宜的方案第一年省钱，之后维护却更贵。",
        "I see what you mean: the cheaper option saves money in the first year but costs more to maintain later.",
    ),
    "connection between": (
        "审计人员发现，未经培训的临时员工和库存错误之间存在联系。",
        "The auditors found a connection between untrained temporary staff and inventory errors.",
    ),
    "ask a question": (
        "报价里没有写保修期限，我会在批准前问清楚。",
        "I will ask a question about the warranty period before approving a quote that does not mention it.",
    ),
    "agree on": (
        "双方已经同意价格，但还没有确定交付时间。",
        "Both sides agree on the price but have not yet agreed on the delivery schedule.",
    ),

    # ch07
    "consist of": (
        "标准检查包括一次视觉检查、一次压力测试和一份书面报告。",
        "The standard inspection consists of a visual check, a pressure test, and a written report.",
    ),
    "aware of": (
        "访客进入施工区域前必须了解落物风险。",
        "Visitors must be aware of the risk of falling objects before entering the construction area.",
    ),
    "take notes": (
        "谈判时，她不仅记数字，也记下了每个条件由谁提出。",
        "During the negotiation, she took notes on both the figures and who proposed each condition.",
    ),
    "available to": (
        "这项补贴只面向员工不超过五十人的企业。",
        "The grant is available only to businesses with no more than fifty employees.",
    ),
    "a wide range of": (
        "该热线处理从住房到家庭照护等各种实际问题。",
        "The helpline deals with a wide range of practical issues, from housing to family care.",
    ),
    "take advantage of": (
        "持票人可以利用开场前的免费行李寄存服务。",
        "Ticket holders can take advantage of free luggage storage before the event.",
    ),
    "the extent to which": (
        "报告研究了自动化在多大程度上减少重复劳动，而不是简单计算裁员人数。",
        "The report examines the extent to which automation reduces repetitive work rather than simply counting job losses.",
    ),
    "capable of": (
        "经过修复后，这座老泵站每天仍能处理数百万升水。",
        "After the repair, the old pumping station is still capable of processing millions of liters of water each day.",
    ),
    "benefit of": (
        "把服务集中到一个窗口的好处，是顾客不必在三个部门之间来回跑。",
        "The benefit of a single service desk is that customers do not have to visit three departments.",
    ),
    "the way in which": (
        "这项应用改变了餐厅接收和分配外卖订单的方式。",
        "The app has changed the way in which restaurants receive and assign delivery orders.",
    ),

    # ch08
    "care about": (
        "真正关心隐私的应用，不应该默认收集位置数据。",
        "An app that genuinely cares about privacy should not collect location data by default.",
    ),
    "awareness of": (
        "新的标签提高了消费者对产品含糖量的认识。",
        "The new labels increased consumers' awareness of the amount of sugar in the product.",
    ),
    "believe in": (
        "这位教练相信严格训练，也相信运动员需要充分恢复。",
        "The coach believes in hard training as well as adequate recovery.",
    ),
    "certain about": (
        "我们确定故障发生的时间，但还不能确定是谁改了设置。",
        "We are certain about when the failure occurred but not about who changed the setting.",
    ),
    "complain about": (
        "顾客抱怨等待时间时，也经常提到现场没有任何解释。",
        "When customers complain about the wait, they often mention the lack of any explanation.",
    ),
    "attitude toward": (
        "公司是否奖励主动报告，会改变员工对小错误的态度。",
        "Whether a company rewards early reporting can change employees' attitude toward small mistakes.",
    ),
    "familiar with": (
        "找一位熟悉当地规定的工程师审查施工图。",
        "Ask an engineer familiar with local regulations to review the building plans.",
    ),
    "to be fair": (
        "公平地说，供应商提前警告过我们可能延迟。",
        "To be fair, the supplier warned us in advance about the possible delay.",
    ),
    "concerned about": (
        "居民担心的是施工车辆在孩子上学时经过，而不是工程本身。",
        "Residents are concerned about construction vehicles passing during the school run, not about the project itself.",
    ),
    "let me think": (
        "让我想想。最早能重新安排的时间应该是下周二上午。",
        "Let me think. The earliest time we can reschedule is probably next Tuesday morning.",
    ),

    # ch09
    "at the same time": (
        "这个设计增加了座位，同时保留了轮椅通道。",
        "The design adds more seating and, at the same time, preserves wheelchair access.",
    ),
    "main reason": (
        "夜间事故减少的主要原因似乎是照明改善，而不是车流变少。",
        "The main reason for the fall in nighttime accidents appears to be better lighting, not lower traffic.",
    ),
    "in the context of": (
        "放在紧急医疗的背景下，十分钟的延误可能非常重要。",
        "In the context of emergency care, a ten-minute delay can be highly significant.",
    ),
    "it is widely believed that": (
        "人们普遍认为游客只看主要景点，但移动数据呈现了更分散的活动。",
        "It is widely believed that tourists visit only the main sights, but mobility data show a more dispersed pattern.",
    ),
    "it is often argued that": (
        "人们经常主张提高罚款能减少违规停车，但执法频率可能同样重要。",
        "It is often argued that higher fines reduce illegal parking, although enforcement frequency may matter just as much.",
    ),
    "due to the fact that": (
        "这次估算不确定性较高，因为近三分之一的商店没有提交数据。",
        "The estimate is uncertain due to the fact that almost one-third of the shops submitted no data.",
    ),
    "the degree to which": (
        "研究人员正在衡量树荫在多大程度上影响炎热天气中的步行量。",
        "Researchers are measuring the degree to which shade affects walking in hot weather.",
    ),
    "the difference between": (
        "短期客流增长和长期顾客留存之间存在重要区别。",
        "There is an important difference between a short-term increase in visits and long-term customer retention.",
    ),
    "likely to": (
        "路线越简单，第一次来的访客越可能找到正确入口。",
        "First-time visitors are more likely to find the right entrance when the route is simple.",
    ),
    "as a result of": (
        "由于重新设计了路口，行人平均等待时间缩短了。",
        "Average pedestrian waiting time fell as a result of the redesigned intersection.",
    ),

    # ch10
    "do you happen to know": (
        "你碰巧知道这张票能不能改到更早一班车吗？",
        "Do you happen to know whether this ticket can be changed to an earlier train?",
    ),
    "this is likely to": (
        "本周末关闭两条入口，很可能会在南门造成排队。",
        "Closing two entrances this weekend is likely to create a queue at the south gate.",
    ),
    "more or less": (
        "我们基本同意总体方向，只是对时间表还有分歧。",
        "We more or less agree on the overall direction, but we still disagree about the schedule.",
    ),
    "sort of": (
        "新办公室有点像仓库，不过采光比我预想的好。",
        "The new office is sort of like a warehouse, although the natural light is better than I expected.",
    ),
    "this may lead to": (
        "如果退款步骤仍然藏得很深，顾客可能会直接发起拒付。",
        "If the refund process remains hard to find, this may lead to customers disputing the charge.",
    ),
    "kind of": (
        "临时标识有点难看，但至少能让人找到正确入口。",
        "The temporary sign is kind of ugly, but at least it directs people to the correct entrance.",
    ),
    "this is due to": (
        "周末平均速度较慢，主要是因为路线上增加了三个停靠点。",
        "The lower average weekend speed is mainly due to three additional stops on the route.",
    ),
    "you know": (
        "我可能还是会选旧桌子，你知道，它虽然有划痕但非常结实。",
        "I may still choose the old desk, you know; it is scratched but extremely solid.",
    ),
    "take a break": (
        "连续开了三个小时后，我们停下来休息并重新检查路线。",
        "After driving for three hours, we took a break and checked the route again.",
    ),
    "if that makes sense": (
        "我想让报告更直接，但不是更武断，不知道这样说是否清楚。",
        "I want the report to sound more direct but not more certain, if that makes sense.",
    ),
}


FINAL_TRANSLATIONS = {
    "kind of": (
        "这杯咖啡有点太苦了，不过加牛奶以后应该可以。",
        "This coffee is kind of bitter, but it should be fine with some milk.",
    ),
    "ready to": (
        "工程师完成最后检查后，这座桥就可以重新开放。",
        "The bridge will be ready to reopen after the engineers complete the final inspection.",
    ),
    "apply for": (
        "社区小组准备申请资金，把空地改成儿童游乐区。",
        "The community group plans to apply for funding to turn the empty lot into a play area.",
    ),
    "basic idea": (
        "这项服务的核心，是让居民只用一个账户就能办理多种业务。",
        "The basic idea of the service is to let residents use one account for several public services.",
    ),
    "lack of": (
        "会议没有做出决定，主要是因为事先没有清楚的议程。",
        "The meeting reached no decision because of the lack of a clear agenda.",
    ),
    "what I mean is": (
        "我的意思不是选择最便宜的供应商，而是选择成本最可预测的。",
        "What I mean is that we should choose the supplier with the most predictable cost, not the lowest price.",
    ),
    "certain about": (
        "出发时间我确定，但列车从哪个站台走还没确认。",
        "I am certain about the departure time, but I have not confirmed the platform.",
    ),
    "impact on": (
        "报告将评估学校关闭对周边小店的影响。",
        "The report will assess the impact of the school closure on nearby shops.",
    ),
    "in the context of": (
        "在乡村急救的背景下，二十分钟的绕行可能造成严重后果。",
        "In the context of rural emergency care, a twenty-minute detour can have serious consequences.",
    ),
    "strong evidence": (
        "三个独立计数系统得到相同结果，为客流增长提供了有力证据。",
        "Matching results from three independent counting systems provide strong evidence of increased foot traffic.",
    ),
}


# Most D0 transfer items reuse the unseen legacy guided prompt.  These
# overrides keep the thirteen D0/D1 overlaps from becoming near-duplicates.
D0_TRANSLATION_OVERRIDES = {
    "give advice": (
        "维修师傅建议我每年入冬前检查一次供暖系统。",
        "The technician gave me useful advice on checking the heating system before each winter.",
    ),
    "to be honest": (
        "说实话，我今晚更想在家休息，不想去拥挤的演唱会。",
        "To be honest, I would rather rest at home tonight than go to a crowded concert.",
    ),
    "interested in": (
        "他对街头摄影感兴趣，但不喜欢拍摆好的姿势。",
        "He is interested in street photography but not in taking posed pictures.",
    ),
    "concern about": (
        "我对菜单最大的担忧，是没有清楚标出过敏原。",
        "My main concern about the menu is that allergens are not clearly marked.",
    ),
    "play a role": (
        "价格会影响选择，但售后服务也起作用。",
        "Price affects the choice, but after-sales support also plays a role.",
    ),
    "key factor": (
        "今年收成好不好，春季降雨是关键因素。",
        "Spring rainfall will be a key factor in this year's harvest.",
    ),
    "rely on": (
        "公司不能只依赖一家海外供应商提供关键零件。",
        "The company cannot rely on one overseas supplier for a critical part.",
    ),
    "a wide range of": (
        "社区诊所提供从疫苗到慢性病管理等多种服务。",
        "The community clinic provides a wide range of services, from vaccines to chronic-care support.",
    ),
    "certain about": (
        "维修费用已经确定，但完成日期还没有。",
        "We are certain about the repair cost but not the completion date.",
    ),
    "care about": (
        "这家餐厅如果真在乎本地社区，就应该公平对待附近供应商。",
        "If the restaurant truly cares about the local community, it should treat nearby suppliers fairly.",
    ),
    "at the same time": (
        "这套房租金更低，但同时离火车站也更远。",
        "The apartment is cheaper, but at the same time it is farther from the station.",
    ),
    "wide range": (
        "这家店有各种尺寸，不过防水款只有两种颜色。",
        "The shop carries a wide range of sizes, but the waterproof model comes in only two colors.",
    ),
    "the point is": (
        "重点不是哪条路最短，而是哪条路晚上更安全。",
        "The point is not which route is shortest but which one is safer at night.",
    ),
    "more or less": (
        "两份预算总额差不多，只是把钱花在了不同项目上。",
        "The two budgets are more or less the same in total, but they spend the money differently.",
    ),
}


D3_TASKS = {
    1: {
        "question": "A volunteer group has one weekend and a small budget to improve a neglected courtyard. Explain how it should choose priorities.",
        "phrases": ["make a decision", "focus on", "in the long run"],
        "model": "The group should make a decision based on safety and likely use, not appearance alone. It should focus on clearing the unsafe path and adding seating because those changes will matter most in the long run.",
    },
    2: {
        "question": "A pipe has leaked three times despite temporary repairs. Explain the next response.",
        "phrases": ["look into", "cause of", "practical solution"],
        "model": "The building manager needs to look into the repeated pressure changes instead of patching the same joint again. Once the cause of the leak is confirmed, replacing the damaged section may be the most practical solution.",
    },
    3: {
        "question": "A one-week shop trial appears successful. Explain what evidence is needed before expansion.",
        "phrases": ["provide evidence", "reliable source", "draw a conclusion"],
        "model": "Sales records should provide evidence from normal weekdays as well as the opening weekend. Customer counts must also come from a reliable source before management can draw a conclusion about expanding the trial.",
    },
    4: {
        "question": "A town plants trees beside several hot bus stops. Explain how the result should be interpreted after one summer.",
        "phrases": ["effect on", "key factor", "this suggests that"],
        "model": "The town should measure the effect on surface temperature and passenger use. If shaded stops attract more riders even on very hot days, shade may be a key factor, and this suggests that the program deserves a wider trial.",
    },
    5: {
        "question": "A team is handing a service to another department. Explain what the handover must clarify.",
        "phrases": ["responsibility for", "meet a requirement", "it is important to note that"],
        "model": "The handover must assign responsibility for monitoring, customer replies, and emergency changes. To meet the support requirement, the new team also needs weekend access. It is important to note that ownership begins before the old team leaves.",
    },
    6: {
        "question": "A tenant and landlord disagree about replacing an old heater. Explain how they could move toward a decision.",
        "phrases": ["have a conversation", "ask for", "reach an agreement"],
        "model": "They should have a conversation about safety, repair history, and total cost. The tenant can ask for an independent inspection, and both sides can use the report to reach an agreement on replacement and payment.",
    },
    7: {
        "question": "A rural clinic loses internet access regularly. Explain how it should prepare without buying an entirely new system.",
        "phrases": ["available resources", "rely on", "take advantage of"],
        "model": "The clinic should list its available resources, including phones, printed forms, and the nearby pharmacy. It should not rely on one connection, and it can take advantage of offline features already included in its software.",
    },
    8: {
        "question": "A colleague thinks a delayed project has completely failed. Give a balanced response with appropriate uncertainty.",
        "phrases": ["to be fair", "as far as I can tell", "positive attitude"],
        "model": "To be fair, the delay has increased cost and frustrated the client. As far as I can tell, the core design still works, so a positive attitude means fixing the schedule honestly rather than pretending there is no problem.",
    },
    9: {
        "question": "A study reports fewer accidents after speed limits changed. Give a cautious academic interpretation.",
        "phrases": ["the relationship between", "as a result of", "it is often argued that"],
        "model": "It is often argued that lower limits improve road safety. The study identifies a relationship between the policy and fewer accidents, but it cannot yet show that the decline occurred solely as a result of the new limit.",
    },
    10: {
        "question": "Clarify why a promising pilot should continue without claiming that success is guaranteed.",
        "phrases": ["the point is", "this may lead to", "further research is needed to"],
        "model": "The point is that the early result justifies a larger test, not a permanent rollout. The change may lead to shorter waits, but further research is needed to determine whether the effect continues during busier months.",
    },
}


D7_TASKS = {
    1: {
        "writing": {
            "situation": "Write a 100-140 word plan for choosing and preparing for a move to a new apartment.",
            "phrases": ["make a decision", "set a goal", "limited time", "available resources", "make progress", "in the long run"],
            "model": "I have limited time before my current lease ends, so I will make a decision using three priorities: total cost, commute, and condition. I will set a goal of viewing four realistic apartments this week. I will use available resources such as official transport times, inspection checklists, and advice from local residents. To make progress, I will score each apartment immediately after the visit instead of relying on memory. I will also reserve one week for paperwork and moving arrangements. In the long run, choosing a well-maintained place near reliable transport matters more than finding the lowest first-month price.",
        },
        "speaking": {
            "situation": "Explain how you would help a small volunteer project deliver one useful result this month.",
            "phrases": ["make an effort", "opportunity for", "able to", "focus on"],
            "model": "I would focus on one result that volunteers can finish, such as repairing the community noticeboard. I would make an effort to divide the work into short jobs so people with limited time can help. The project would create an opportunity for new residents to meet their neighbors. With a clear materials list and one experienced person on site, we should be able to complete it in a single weekend.",
        },
    },
    6: {
        "writing": {
            "situation": "Write a 100-140 word dialogue-style summary of a negotiation between residents and a delivery company.",
            "phrases": ["have a conversation", "raise a question", "ask for", "respond to", "agree on", "reach an agreement"],
            "model": "Residents asked to have a conversation after repeated deliveries woke them before six. They raised a question about why the company ignored the posted hours and asked for a later start. The company responded to the complaint by explaining that drivers were avoiding school traffic. Both sides agreed on a trial window from 9:30 to 16:00, with urgent medical deliveries exempted. They reached an agreement to review noise reports and missed deliveries after one month before making the schedule permanent. A named contact on each side will record exceptions so the review is based on evidence rather than memory alone.",
        },
        "speaking": {
            "situation": "Respond to a colleague who wants a more expensive but more reliable supplier.",
            "phrases": ["agree with", "think about", "I see what you mean", "what I mean is"],
            "model": "I see what you mean about reliability, and I agree with your concern about missed deliveries. We should think about the total cost of delays, not just the quoted price. What I mean is that the expensive supplier may be better value, but I still want references and clear service terms before we switch.",
        },
    },
    7: {
        "writing": {
            "situation": "Write a 100-140 word resource plan for a neighborhood emergency center during a heat wave.",
            "phrases": ["a number of", "access to", "available to", "depend on", "rely on", "take advantage of"],
            "model": "The center can use a number of existing resources: the air-conditioned hall, drinking-water stations, volunteers, and a backup generator. Residents need access to the hall from morning until late evening, and transport support should be available to people with limited mobility. The plan will depend on reliable power, but it should not rely on the main grid alone. Staff can take advantage of the library's phone tree to contact isolated residents. Clear ownership and a daily supply check will keep the service usable throughout the heat wave. The center should publish opening changes through both text messages and paper notices.",
        },
        "speaking": {
            "situation": "Explain how a small organization should choose software without being distracted by endless options.",
            "phrases": ["look for", "a wide range of", "the way in which", "the extent to which"],
            "model": "I would not start with a wide range of features. I would look for the few functions tied to daily work and examine the way in which staff actually complete those tasks. A short trial should measure the extent to which the software saves time and reduces errors. That evidence matters more than a long feature list.",
        },
    },
    8: {
        "writing": {
            "situation": "Write a 100-140 word balanced recommendation after an outdoor event receives mixed feedback.",
            "phrases": ["personal experience", "attitude toward", "to be fair", "as far as I can tell", "it depends", "positive attitude"],
            "model": "From personal experience at the event, the performances were strong but entry queues were poorly managed. To be fair, unexpected security checks increased the delay. As far as I can tell, most negative comments concern access rather than the program itself. It depends on a credible crowd plan and a second entrance whether the event should return. A positive attitude toward the feedback means treating complaints as operational evidence. I recommend another event only after organizers test the revised entry process with residents and security staff. They should also publish expected waiting times and a clear route for visitors with limited mobility.",
        },
        "speaking": {
            "situation": "Answer a friend who asks whether an unfamiliar hiking route is safe this weekend.",
            "phrases": ["certain about", "as far as I know", "if I remember correctly", "let me think"],
            "model": "Let me think. As far as I know, the upper trail reopened on Thursday, but I am not certain about the river crossing after last night's rain. If I remember correctly, the visitor center posts conditions each morning. I would check that update and choose the lower route if the water is high.",
        },
    },
    9: {
        "writing": {
            "situation": "Write a 100-140 word academic-style comparison of two approaches to reducing traffic near schools.",
            "phrases": ["approach to", "the relationship between", "the difference between", "in the context of", "as a result of", "at the same time"],
            "model": "One approach to school traffic is to add short-term parking, while another restricts cars near the gate. In the context of child safety, the difference between the approaches is important: parking may organize vehicles but still attracts them, whereas restrictions reduce direct exposure. Studies of trial streets examine the relationship between vehicle volume and walking rates. Walking often rises as a result of safer space, while congestion may move to nearby roads at the same time. Evaluation should therefore include surrounding streets rather than the school entrance alone. It should also compare normal weeks with bad weather and school holidays.",
        },
        "speaking": {
            "situation": "Give a cautious spoken interpretation of lower energy use after an office renovation.",
            "phrases": ["main reason", "likely to", "in relation to", "there is no doubt that"],
            "model": "There is no doubt that energy use fell after the renovation. Better insulation is likely to be the main reason, but the figure should be judged in relation to the unusually mild winter. I would compare another full year and separate heating from equipment use before claiming the same saving for other buildings.",
        },
    },
    10: {
        "writing": {
            "situation": "Write a 100-140 word formal conclusion about a short trial of later library opening hours.",
            "phrases": ["this highlights the importance of", "this raises the question of", "this is due to", "this is likely to", "this may lead to", "further research is needed to"],
            "model": "Evening visits increased, particularly among students and shift workers. This is likely to reflect unmet demand, although part of the increase is due to publicity around the trial. This highlights the importance of measuring who benefits, not only total visits. This raises the question of whether morning hours could be reduced without excluding other users. A permanent extension may lead to higher staffing costs. Further research is needed to compare seasonal demand and test a revised schedule across a full academic term. The next phase should also record staff workload, safety incidents, and the effect on daytime visitors throughout the year.",
        },
        "speaking": {
            "situation": "Naturally clarify why you prefer a smaller trip rather than canceling a holiday entirely.",
            "phrases": ["kind of", "the thing is", "the point is", "if that makes sense"],
            "model": "The thing is, I still want a break, but the original trip is kind of expensive now. The point is not to cancel everything; I would rather take a shorter train trip and keep some money for later. I want the holiday to feel relaxing instead of financially stressful, if that makes sense.",
        },
    },
}


D7_TASKS.update({
    2: {
        "writing": {
            "situation": "Write a 100-140 word incident response after repeated payment failures affect customers.",
            "phrases": ["make a mistake", "serious issue", "take action", "look into", "solution to", "result in"],
            "model": "We made a mistake by treating the first payment failure as an isolated event. It became a serious issue when retries began charging some customers twice. We took action by disabling automatic retries and contacting affected users. The engineering team will look into the gateway logs and reproduce the fault in a test account. A safe solution to the problem must prevent duplicate charges and preserve valid orders. Re-enabling retries before that work is complete could result in further financial harm and loss of trust. After release, we will monitor charges for forty-eight hours and publish a short incident review.",
        },
        "speaking": {
            "situation": "Describe how a first-time team leader can respond to an unfamiliar deadline problem.",
            "phrases": ["face a challenge", "afraid of", "ready to", "practical solution"],
            "model": "A first-time leader may face the challenge of telling a client that the original date is unrealistic. I would not avoid the conversation because I was afraid of looking inexperienced. A practical solution is to present two smaller delivery options with clear risks. After checking those options with the team, I would be ready to recommend one and explain the trade-off honestly.",
        },
    },
    3: {
        "writing": {
            "situation": "Write a 100-140 word assessment of whether a shop should expand a self-checkout pilot.",
            "phrases": ["look at", "based on", "strong evidence", "there is little evidence that", "this is supported by", "draw a conclusion"],
            "model": "Before expanding the pilot, the shop should look at queue time, error rates, assistance requests, and customer age across several locations. The current recommendation is based on one busy branch. Shorter queues are strong evidence of faster checkout there, and this is supported by transaction timestamps. However, there is little evidence that the system works equally well for large baskets or customers who need assistance. Management should not draw a conclusion about a national rollout until those groups and quieter branches have been tested. Staff workload and equipment failures should also be compared with the existing checkout process in the same stores.",
        },
        "speaking": {
            "situation": "Give a short spoken report on what a customer survey says about a new return process.",
            "phrases": ["valuable information", "example of", "the results show that", "the findings suggest that"],
            "model": "The results show that most customers completed the new return form without calling support. Comments provide valuable information about the remaining problem: people cannot find the order number. One response is a clear example of this confusion because the customer entered a product name instead. The findings suggest that the form itself works, but the instructions before it need one simple example.",
        },
    },
    4: {
        "writing": {
            "situation": "Write a 100-140 word analysis of replacing a neighborhood car park with housing and public space.",
            "phrases": ["impact on", "influence on", "long-term effect", "the impact of", "this implies that", "this has implications for"],
            "model": "The proposal could have an immediate impact on drivers who currently use the car park, but it may also increase housing supply and create a safer public square. The design of nearby bus and bicycle links will have a strong influence on how residents travel. The long-term effect cannot be judged from parking loss alone. Evidence about the impact of similar projects suggests that local shopping may improve when more people walk through an area. This implies that transport alternatives must open before construction. This has implications for how the council phases the work and supports nearby businesses during the transition.",
        },
        "speaking": {
            "situation": "Explain why one small design change could improve access to a public building.",
            "phrases": ["make a difference", "play a role", "the importance of", "this suggests that"],
            "model": "An automatic entrance door would make a difference to wheelchair users, parents with strollers, and people carrying bags. Door weight plays a role in whether an entrance is truly accessible. Repeated complaints show the importance of testing a building with the people who use it. This suggests that the council should install one automatic door and observe its use before renovating every entrance.",
        },
    },
    5: {
        "writing": {
            "situation": "Write a 100-140 word formal handover note for a service moving to another team.",
            "phrases": ["take responsibility", "responsibility for", "responsible for", "meet a requirement", "with respect to", "it is important to note that"],
            "model": "The Operations team will take responsibility for the service on 1 September. It will be responsible for daily monitoring, routine customer requests, and incident coordination. Responsibility for approving emergency changes will remain with Engineering. To meet the response-time requirement, Operations must have access to the alert system before the handover date. With respect to unresolved defects, the attached register identifies an owner and target date for each item. It is important to note that the outgoing team will provide advice for two weeks but will no longer carry the pager. Both teams will test the escalation route before the transfer.",
        },
        "speaking": {
            "situation": "Brief a manager on how you will prepare a public presentation about a construction project.",
            "phrases": ["give a presentation", "involved in", "suitable for", "in terms of"],
            "model": "I will give a presentation to residents before construction begins. Everyone involved in traffic, noise, and safety planning will check the slides. The main hall is suitable for the audience and has step-free access. In terms of content, I will show the timeline and contact process first, then leave enough time for difficult questions instead of filling the session with technical detail.",
        },
    },
})


FINAL_TASK = {
    "writing": {
        "situation": "Write a 160-200 word recommendation to a local council about improving one public service. Define the problem, weigh evidence and constraints, and propose a practical next step.",
        "rules": [
            "Use at least 10 chunks from at least 6 different chapters.",
            "Use at least 2 academic writing chunks and keep the overall register formal.",
            "Connect the chunks in one coherent recommendation; do not list them.",
        ],
        "model": "The council should improve evening bus service before expanding the central car park. The main reason is that hospital, restaurant, and care workers currently have limited access to transport after midnight. Passenger counts provide clear evidence of demand on the last two services, although further research is needed to measure demand after 1:00 a.m. A practical solution is a three-month trial with one additional route connecting major workplaces and residential areas. Available resources should be focused on Friday through Sunday first. The results should be assessed in terms of ridership, missed journeys, operating cost, and passenger safety. It is important to note that low use during the first week would not demonstrate failure because travel habits take time to change. In the long run, reliable service may make a difference to employment access and reduce dependence on private cars. Taken together, these findings suggest that a limited trial is more responsible than either immediate expansion or no action.",
    },
    "speaking": {
        "situation": "Give a 90-second account of a real or imagined problem you helped solve. Explain the decision, one piece of evidence, and what you would do differently next time.",
        "rules": [
            "Use at least 8 chunks from at least 5 different chapters.",
            "Use at least 2 spoken chunks and one evidence/result chunk.",
            "Prepare only 5 keywords; speak from them instead of reading a script.",
        ],
        "model": "The thing is, our event entrance failed during the first busy hour. We had to make a decision quickly, so we focused on opening a second queue and moving ticket checks away from the door. To be honest, I was afraid of confusing people further, but staff reports provided clear evidence that one queue was the real problem. The change made a difference within twenty minutes, and the results show that average entry time fell from eighteen minutes to six. Looking back, we should have predicted it. Next time, I would take responsibility for testing the entrance with a full-size crowd before opening. I would also ask for feedback from security and visitors instead of relying only on the floor plan.",
    },
}
