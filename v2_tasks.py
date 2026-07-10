"""V2 productive tasks and model answers.

Every chapter assigns twelve chunks to guided QA, four different chunks to
speaking, and the remaining four to writing.  The resulting coverage is
exactly 20/20 without forcing near-synonyms into the same answer.
"""


def qa(question, phrases, model):
    return {"question": question, "phrases": phrases, "model": model}


def mode(situation, phrases, model):
    return {"situation": situation, "phrases": phrases, "model": model}


QA_TASKS = {
    1: [
        qa(
            "Two job offers expire tomorrow. Explain how you would choose with little time and incomplete information.",
            ["make a decision", "limited time", "available resources"],
            "With limited time before the offers expire, I would compare the workload, salary, and available resources for development. I would then make a decision based on the two factors that matter most to me.",
        ),
        qa(
            "Your neighborhood has an empty room that could be used for evening classes. Explain why the idea interests you.",
            ["need for", "opportunity for", "interested in"],
            "There is a clear need for affordable evening activities in the neighborhood. The empty room creates an opportunity for residents to teach one another, and I am interested in helping organize the first class.",
        ),
        qa(
            "You are training for a five-kilometer race. Describe a realistic plan and how you will judge improvement.",
            ["make progress", "set a goal", "make an effort"],
            "I will set a goal of running three times a week rather than chasing a fast time immediately. If I make an effort to follow the schedule, I should make progress in both distance and recovery.",
        ),
        qa(
            "A workshop is producing too many faulty parts. Explain a simple improvement strategy.",
            ["pay attention", "effective method", "basic idea"],
            "The basic idea is to find where defects first appear instead of checking only the final product. An effective method is to sample each stage and pay attention to repeated faults.",
        ),
    ],
    2: [
        qa(
            "A hotel booked you into the wrong room. Explain what happened and what the staff should investigate.",
            ["make a mistake", "problem with", "look into"],
            "The receptionist made a mistake when entering the room type. There is also a problem with the confirmation system, so the hotel should look into why the mismatch was not detected.",
        ),
        qa(
            "Workers report that an emergency exit is repeatedly blocked. Explain an appropriate response.",
            ["serious issue", "take action", "deal with"],
            "A blocked emergency exit is a serious issue, not a minor inconvenience. Management must take action immediately and deal with the storage practice that keeps blocking the door.",
        ),
        qa(
            "A small restaurant loses money on food that is thrown away. Diagnose the situation and propose a realistic fix.",
            ["major problem", "cause of", "practical solution"],
            "Food waste is a major problem because the restaurant prepares the same amount every day. The likely cause of the waste is weak demand forecasting, and a practical solution is to prepare smaller batches later in the evening.",
        ),
        qa(
            "You have been asked to lead a project for the first time. Explain what worries you and how you will prepare.",
            ["face a challenge", "afraid of", "ready to"],
            "I will face the challenge of giving clear direction to more experienced colleagues. I am afraid of making rushed decisions, so I will ask for early feedback until I am ready to lead the key meetings alone.",
        ),
    ],
    3: [
        qa(
            "A report quotes a dramatic number from an unknown website. Explain how you would verify it.",
            ["reliable source", "refer to", "based on"],
            "I would refer to the original study rather than repeat the website's summary. Any claim in my report should be based on data from a reliable source with a clear method.",
        ),
        qa(
            "A shop says its new layout increased sales after one busy weekend. Explain what would justify that claim.",
            ["provide evidence", "strong evidence", "draw a conclusion"],
            "The shop should provide evidence from several comparable weeks, not one holiday weekend. A sustained increase would be strong evidence, but I would still avoid drawing a conclusion until seasonal effects were considered.",
        ),
        qa(
            "You are reviewing six months of maintenance records. Explain how they could reveal a recurring fault.",
            ["look at", "the fact that", "evidence of"],
            "I would look at when and where each failure occurred. The fact that five faults followed heavy rain would be evidence of a sealing problem rather than random wear.",
        ),
        qa(
            "A city wants to know whether a trial bus lane worked. Explain what information and comparison would be useful.",
            ["example of", "valuable information", "clear evidence"],
            "Travel times before and after the change would provide valuable information. One unusually fast day is only an example of possible improvement; several months of consistent results would be clear evidence.",
        ),
    ],
    4: [
        qa(
            "A neighborhood is considering a later evening bus. Explain how the change could affect residents.",
            ["make a difference", "have an impact", "significant impact"],
            "One later bus could make a difference to hospital and restaurant workers. It would have an impact on anyone without a car and could have a significant impact on people whose shifts end after midnight.",
        ),
        qa(
            "Explain why two patients with the same treatment may recover at different speeds.",
            ["play a role", "important role", "key factor"],
            "Age and general health play a role in recovery. Sleep also has an important role, while access to follow-up care may be the key factor for some patients.",
        ),
        qa(
            "A company introduces flexible start times. Describe three ways to examine the change.",
            ["effect on", "impact on", "influence on"],
            "The company could measure the effect on late arrivals and the impact on customer coverage. It should also examine whether manager behavior has an influence on who feels able to use the policy.",
        ),
        qa(
            "A town replaces public trees with more parking. Discuss possible consequences over time.",
            ["long-term effect", "negative impact", "result of"],
            "A negative impact may be higher street temperatures in summer. That could become a long-term effect of the policy, while reduced walking may be another result of losing shade.",
        ),
    ],
    5: [
        qa(
            "A client received the wrong version of a report. Explain how ownership should be handled.",
            ["take responsibility", "responsible for", "responsibility for"],
            "I should take responsibility for correcting the report because I sent it. I am responsible for informing the client, although responsibility for the broken approval process belongs to the whole team.",
        ),
        qa(
            "A venue is being considered for a public event. Explain how you would assess it.",
            ["meet a requirement", "suitable for", "essential to"],
            "The venue must meet the requirement for step-free access. It is suitable for a large audience, but clear emergency routes are essential to using it safely.",
        ),
        qa(
            "You are preparing to brief senior managers about a delayed project. Describe the preparation.",
            ["give a presentation", "involved in", "important for"],
            "I will give a presentation explaining the cause, impact, and recovery plan. Everyone involved in the project will check the facts first because accuracy is important for maintaining trust.",
        ),
        qa(
            "A street market requires a permit. Explain the normal process and one broad rule applicants should follow.",
            ["common practice", "general rule", "apply for"],
            "It is common practice to submit a site plan when you apply for a market permit. As a general rule, applications should arrive at least four weeks before the event.",
        ),
    ],
    6: [
        qa(
            "A colleague recommends delaying a launch because testing is incomplete. Respond thoughtfully.",
            ["give advice", "agree with", "concern about"],
            "You are right to give advice before the risk becomes urgent. I agree with your recommendation, and I share your concern about releasing without a complete payment test.",
        ),
        qa(
            "Two teams disagree about who should cover weekend support. Explain how they could settle it.",
            ["have a conversation", "agree on", "reach an agreement"],
            "The team leads should have a conversation about workload and response times. Once they agree on the facts, they can reach an agreement that shares weekend coverage fairly.",
        ),
        qa(
            "Compare renting and buying a work vehicle without claiming they are completely unrelated.",
            ["different from", "similar to", "relationship between"],
            "Renting is different from buying because it avoids a large initial cost. It is similar to buying in that maintenance still matters, and the relationship between usage and total cost should guide the choice.",
        ),
        qa(
            "A sudden increase in complaints appears after a software update. Explain how a meeting should begin.",
            ["raise a question", "ask a question", "connection between"],
            "The timing raises a question about the update. I would ask a question about which users are affected and then test the possible connection between the new version and the complaints.",
        ),
    ],
    7: [
        qa(
            "A community workshop owns expensive tools that sit unused. Explain how local businesses could benefit.",
            ["take advantage of", "access to", "available to"],
            "Local businesses could take advantage of equipment they cannot afford to buy. Members would have access to the tools during booked hours, and basic training would be available to new users.",
        ),
        qa(
            "You are inspecting a machine you have never seen before. Describe a careful approach.",
            ["take notes", "aware of", "capable of"],
            "I would take notes on every warning and change one setting at a time. I need to be aware of the safety limits before deciding what the machine is capable of doing.",
        ),
        qa(
            "A town adds secure bicycle parking at its station. Explain how the value of the change could be assessed.",
            ["benefit of", "increase in", "lack of"],
            "The main benefit of secure parking should be easier bicycle use. An increase in riders would support that claim, while a lack of change might show that road safety is the larger barrier.",
        ),
        qa(
            "A village has one road and one medical clinic. Explain the risk in the system.",
            ["dependent on", "belong to", "consist of"],
            "Emergency access is dependent on a single road. The clinic and ambulance service belong to different agencies, but the response system must consist of a shared plan for road closures.",
        ),
    ],
    8: [
        qa(
            "Your first public event went badly. Explain how you would think about the experience without pretending it was a success.",
            ["attitude toward", "positive attitude", "personal experience"],
            "My attitude toward the failure should be honest rather than defensive. I can keep a positive attitude by using my personal experience to improve the next event, not by ignoring what went wrong.",
        ),
        qa(
            "A dangerous crossing has caused several near misses. Explain the community response you would expect.",
            ["awareness of", "concerned about", "care about"],
            "The incidents should raise awareness of the risk. Residents who care about pedestrian safety are rightly concerned about the missing signals and should ask the council for action.",
        ),
        qa(
            "You suspect two equipment failures have the same cause but do not yet have proof. Explain your position.",
            ["certain about", "familiar with", "related to"],
            "I am familiar with the earlier fault, but I am not certain about the new cause. The symptoms may be related to the cooling system, so I would check the logs before making a claim.",
        ),
        qa(
            "A company known for excellent service receives many complaints after outsourcing support. Assess the situation.",
            ["famous for", "complain about", "believe in"],
            "The company is famous for helpful service, so customers notice the change. They complain about slow, scripted replies because they believe in the standard the company previously set.",
        ),
    ],
    9: [
        qa(
            "A city wants more people to use buses. Explain a plausible strategy and the condition most likely to matter.",
            ["approach to", "likely to", "main reason"],
            "A practical approach to increasing bus use is to make arrivals frequent and predictable. People are likely to switch only if reliability improves, because the main reason many avoid buses is uncertainty.",
        ),
        qa(
            "A report studies heat and hospital visits. Explain how the issue should be framed.",
            ["the degree to which", "the relationship between", "in the context of"],
            "In the context of public health, the report should examine the relationship between extreme heat and emergency visits. It should also measure the degree to which age and housing conditions change that relationship.",
        ),
        qa(
            "A manager is preparing a contract negotiation. Explain what knowledge and preparation matter.",
            ["experience with", "understanding of", "focused on"],
            "Someone with experience with supplier contracts should review the terms. The team needs a clear understanding of its limits and should remain focused on total cost rather than the opening price.",
        ),
        qa(
            "Compare staffing pressure in a rural clinic and a large city hospital.",
            ["suffer from", "the reason why", "the difference between"],
            "Both may suffer from staff shortages, but the reasons differ. The reason why the rural clinic struggles may be recruitment, while the difference between its situation and the city hospital is the lack of nearby backup.",
        ),
    ],
    10: [
        qa(
            "You are stuck in an unproductive meeting. Suggest a pause in a natural spoken style.",
            ["take a break", "you know", "the thing is"],
            "The thing is, we are repeating the same two points, you know. Let us take a break for ten minutes and return with one concrete option each.",
        ),
        qa(
            "A colleague thinks you want to cancel a project, but you only want to reduce its scope. Clarify your position.",
            ["the point is", "what I'm trying to say is", "if that makes sense"],
            "The point is that the deadline cannot move. What I'm trying to say is that we should deliver the essential part now and the rest later, if that makes sense.",
        ),
        qa(
            "Politely ask a local resident whether a walking route is somewhat difficult after rain.",
            ["I was wondering if", "do you happen to know", "sort of"],
            "I was wondering if the riverside path is open today. Do you happen to know whether it gets sort of muddy after heavy rain?",
        ),
        qa(
            "A trial produced different results in two stores. State three cautious academic interpretations.",
            ["this raises the question of", "this is due to", "this is likely to"],
            "The difference may be due to customer age, and this is likely to affect how the new display is used. It also raises the question of whether the two stores provide comparable test conditions.",
        ),
    ],
}


OUTPUT_TASKS = {
    1: {
        "topic": "strengths and limits in a job interview",
        "speaking": mode(
            "A recruiter asks about one strength and one weakness. Give an honest 45-60 second answer with a concrete example.",
            ["good at", "willing to", "concentrate on", "to be honest"],
            "To be honest, I am good at turning a vague request into a clear list of tasks. I can concentrate on detailed work for a long time, which helped me catch a billing error in my last project. My weakness is that I sometimes wait too long before sharing unfinished work. I am willing to ask for feedback earlier, even when the first version is rough.",
        ),
        "writing": mode(
            "Write an 80-120 word proposal for learning a new responsibility at work. Explain priorities, support, and the expected long-term value.",
            ["in the long run", "able to", "focus on", "a lot of"],
            "I would like to spend the next month learning the customer reporting process. At first, I will focus on the two reports used every week rather than trying to master a lot of rare cases. With access to one experienced reviewer, I should be able to prepare the standard reports independently by the end of the month. I will review my first two reports with my manager and correct repeated errors. In the long run, this will reduce pressure on the current specialist and give the team better cover during holidays.",
        ),
    },
    2: {
        "topic": "a repeated operational problem",
        "speaking": mode(
            "Tell a manager about a recurring delivery failure. Separate the symptom from the underlying issue and recommend what to investigate.",
            ["solve a problem", "common mistake", "real problem", "reason for"],
            "We keep resending missing orders, but that does not solve the problem. A common mistake is to blame the driver immediately. The real problem may be that labels are printed before the final address check. We need to find the reason for the mismatch by following several orders from checkout to delivery.",
        ),
        "writing": mode(
            "Write an 80-120 word incident note about a temporary fix that could create another problem. Recommend a lasting response.",
            ["short-term solution", "solution to", "result in", "this can be explained by"],
            "Restarting the server every afternoon is only a short-term solution. The slowdown can be explained by a process that continues using memory after each request. More frequent restarts may result in interrupted customer sessions, so they are not a safe solution to the underlying fault. The engineering team should first reproduce the memory growth in a test environment, identify the process responsible, and then release a monitored fix. Until then, support should warn users before planned restarts and track any interrupted sessions.",
        ),
    },
    3: {
        "topic": "a small evidence-based report",
        "speaking": mode(
            "Brief a team on a pilot queue system. State the claim, evidence, and one limitation in 45-60 seconds.",
            ["the idea that", "the results show that", "there is evidence that", "this is supported by"],
            "We tested the idea that a single visible queue would feel fairer than separate lines. The results show that complaints fell during the two-week pilot. There is evidence that waiting also became more predictable, and this is supported by timestamp data from the service desks. However, the pilot covered only quiet weekdays, so we still need a weekend test.",
        ),
        "writing": mode(
            "Write an 80-120 word cautious summary comparing a new reminder system with the old one.",
            ["the findings suggest that", "there is little evidence that", "this is consistent with", "taken together, these findings suggest that"],
            "The findings suggest that text reminders reduced missed appointments, especially among first-time visitors. There is little evidence that adding a second reminder produced any further improvement. This is consistent with staff reports that one clear message was usually enough. Taken together, these findings suggest that the clinic should keep the first reminder, remove the duplicate message, and test whether sending it at a different time helps the remaining patients. The next test should record appointment type and message timing so the clinic can identify who benefits.",
        ),
    },
    4: {
        "topic": "the consequences of a public-space change",
        "speaking": mode(
            "Explain why removing benches from a station affects more than appearance.",
            ["the impact of", "the role of", "the importance of", "this suggests that"],
            "The impact of removing the benches is greatest for older passengers and people with limited mobility. The role of seating is not decorative; it lets people wait safely. Complaints from these groups show the importance of consulting users before redesigning a station. This suggests that some benches should be restored while access routes remain clear.",
        ),
        "writing": mode(
            "Write an 80-120 word interpretation of a successful four-day workweek pilot without overstating the evidence.",
            ["this indicates that", "this implies that", "this demonstrates that", "this has implications for"],
            "During the pilot, output remained stable while sick days fell. This indicates that fewer office hours did not reduce performance in the participating teams. The smoother handovers provide another useful result. This demonstrates that clearer planning can replace some meeting time. This implies that working hours and productivity are not always directly linked. The trial was small, but this has implications for how the company designs future flexibility policies and measures results. A larger pilot should compare teams with different workloads before the policy becomes company-wide.",
        ),
    },
    5: {
        "topic": "cost and timing in a client conversation",
        "speaking": mode(
            "Explain to a client what is included in a repair quote, what is not, and when work can begin.",
            ["pay for", "wait for", "in terms of", "with regard to"],
            "In terms of labor, the quote covers removal and installation. You would need to pay for any damage we find behind the old unit. With regard to timing, we can reserve Tuesday, but we must wait for the replacement part before confirming. I will update you as soon as the supplier responds.",
        ),
        "writing": mode(
            "Write an 80-120 word formal note comparing two survey results and stating their limitations.",
            ["with respect to", "it is important to note that", "it should be noted that", "in most cases"],
            "With respect to overall satisfaction, the two surveys produced similar results. It is important to note that the second survey included twice as many respondents. It should also be noted that neither survey reached many customers over sixty-five. In most cases, the direction of change is consistent across age groups, but the evidence is not strong enough to support a detailed comparison of older customers. A follow-up survey should deliberately recruit older users before management uses the results to change policy.",
        ),
    },
    6: {
        "topic": "responding to a service complaint",
        "speaking": mode(
            "Role-play a calm response to a hotel guest requesting another room because of noise.",
            ["ask for", "respond to", "I mean", "I see what you mean"],
            "I see what you mean; the music would make it difficult to sleep. You are right to ask for another room. Let me respond to the request by checking the quiet side of the building. I mean, I cannot promise a larger room, but I can make sure it is away from the event space.",
        ),
        "writing": mode(
            "Write an 80-120 word dialogue-style follow-up after two departments disagree about a deadline.",
            ["talk about", "think about", "what I mean is", "I get your point"],
            "I get your point: the sales team has already promised the date to the client. We still need to talk about the testing risk before treating that date as fixed. What I mean is that a smaller release may protect both commitments. Please think about which two features the client needs immediately, and I will ask engineering what can be tested safely by Friday. This would protect the client relationship, give engineering a realistic commitment, and prevent the same disagreement next week.",
        ),
    },
    7: {
        "topic": "choosing resources under uncertainty",
        "speaking": mode(
            "Explain how you would prepare for a long rural trip without depending on one source of information or payment.",
            ["depend on", "rely on", "look for", "one of the most"],
            "The route will depend on the weather, so I will look for official road updates before leaving. I will not rely on mobile data alone because coverage is weak. A paper map is one of the most useful backups, and I will carry both cash and a bank card in case local shops accept only one.",
        ),
        "writing": mode(
            "Write an 80-120 word description of how a public library serves different groups and how its design affects use.",
            ["a number of", "a wide range of", "the way in which", "the extent to which"],
            "The library serves a wide range of residents, including children, job seekers, remote workers, and retirees. A number of small design choices affect whether those groups can use it comfortably. The way in which noisy and quiet areas are separated is especially important. The library should therefore measure the extent to which visitors can find suitable seating, power, assistance, and accessible facilities at different times of day. The final design should reflect observed use rather than sales demonstrations or assumptions about visitors.",
        ),
    },
    8: {
        "topic": "a cautious spoken recommendation",
        "speaking": mode(
            "A friend asks whether a popular restaurant is worth a long trip. Give a balanced, uncertain answer.",
            ["to be fair", "as far as I know", "if I remember correctly", "let me think"],
            "Let me think. As far as I know, the restaurant still has the same chef, and the food was excellent when I went. To be fair, the service was slow and the room was noisy. If I remember correctly, weekday lunch was much quieter, so I would go then rather than wait for hours on Saturday.",
        ),
        "writing": mode(
            "Write an 80-120 word cautious recommendation about whether a company should keep a hybrid-work policy.",
            ["at least", "as far as I can tell", "it depends", "you could say that"],
            "As far as I can tell, the hybrid policy has not reduced output, and it has improved retention in at least two teams. You could say that the trial was successful, but it depends on the type of work and the quality of team planning. I recommend keeping the policy for another six months while collecting comparable data on collaboration, customer response, and employee turnover. Managers should also compare teams doing similar work before extending or ending the arrangement company-wide.",
        ),
    },
    9: {
        "topic": "explaining a policy trade-off aloud",
        "speaking": mode(
            "Discuss a proposed city-center delivery fee. Explain a cause, a trade-off, and your level of confidence.",
            ["in relation to", "as a result of", "at the same time", "there is no doubt that"],
            "There is no doubt that congestion has increased as a result of more daytime deliveries. The fee should be judged in relation to its effect on small shops, not traffic alone. It may reduce unnecessary trips and, at the same time, raise costs for businesses with no alternative. I would support a trial with exemptions and published results.",
        ),
        "writing": mode(
            "Write an 80-120 word academic-style paragraph about remote work and collaboration, including careful attribution and a limitation.",
            ["due to the fact that", "it is widely believed that", "it is generally accepted that", "it is often argued that"],
            "It is widely believed that remote work weakens collaboration, while it is often argued that digital tools can replace informal office contact. It is generally accepted that outcomes depend partly on management and task design. Direct comparison remains difficult due to the fact that studies define both remote work and collaboration differently. Claims about a single universal effect should therefore be treated cautiously. Future studies should report team size, task type, and how often participants actually worked remotely in practice.",
        ),
    },
    10: {
        "topic": "giving an approximate update in conversation",
        "speaking": mode(
            "Give a natural progress update on an apartment renovation and respond when the listener summarizes it.",
            ["kind of", "pretty much", "more or less", "that makes sense"],
            "The kitchen is pretty much finished, and the bathroom is more or less usable. The bedroom is kind of a mess because the new floor arrived late. You think we can move in but should expect another week of work? That makes sense. We just need the water and electricity checked first.",
        ),
        "writing": mode(
            "Write an 80-120 word research-style conclusion about a six-month public-transport pilot.",
            ["wide range", "this highlights the importance of", "this may lead to", "further research is needed to"],
            "The pilot attracted a wide range of passengers and reduced average waiting time, but usage varied substantially by neighborhood. This highlights the importance of examining local service patterns rather than relying only on a citywide average. More frequent buses may lead to higher ridership where existing waits are longest. Further research is needed to determine whether the increase continues after the introductory fare ends. A follow-up should compare regular fares, seasonal demand, and service reliability in each neighborhood before expansion.",
        ),
    },
}
