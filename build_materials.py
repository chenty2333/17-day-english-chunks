from pathlib import Path
import hashlib
import random
import re
from difflib import SequenceMatcher

from curated_extras import CURATED_EXTRAS
from v2_content import (
    CHAPTER_CONTRASTS,
    COLLOCATION_OVERRIDES,
    CORE_OVERRIDES,
    REGISTER_OVERRIDES,
    USAGE_NOTES,
    V2_EXTRAS,
)
from v2_reviews import (
    D0_TRANSLATION_OVERRIDES,
    D3_TASKS,
    D3_TRANSLATIONS,
    D7_TASKS,
    FINAL_TASK,
    FINAL_TRANSLATIONS,
)
from v2_tasks import OUTPUT_TASKS as V2_OUTPUT_TASKS
from v2_tasks import QA_TASKS as V2_QA_TASKS


ROOT = Path(__file__).resolve().parent


ENTRIES = [
    ("make a decision", "做决定", "make a decision about sth / make a decision to do sth", "I need to make a decision about my study plan.", "我需要对我的学习计划做一个决定。"),
    ("make progress", "取得进步", "make progress in sth / make steady progress", "I have made steady progress in English writing.", "我在英语写作方面取得了稳定进步。"),
    ("make an effort", "努力", "make an effort to do sth", "I will make an effort to speak English every day.", "我会努力每天说英语。"),
    ("make a mistake", "犯错误", "make a mistake in sth / make a common mistake", "Many learners make a mistake when they translate word by word.", "很多学习者逐字翻译时会犯错误。"),
    ("make a difference", "产生影响；起作用", "make a difference to sb/sth", "Small daily practice can make a difference to your speaking.", "每天的小练习能对你的口语产生影响。"),
    ("take action", "采取行动", "take action to do sth", "We need to take action before the problem gets worse.", "我们需要在问题变得更糟之前采取行动。"),
    ("take responsibility", "承担责任", "take responsibility for sth", "A good team member should take responsibility for their work.", "好的团队成员应该对自己的工作承担责任。"),
    ("take notes", "做笔记", "take notes during sth", "I take notes during lectures so that I can review them later.", "我上课时做笔记，这样之后可以复习。"),
    ("take a break", "休息一下", "take a short break", "You should take a break after studying for an hour.", "学习一个小时后你应该休息一下。"),
    ("take advantage of", "利用", "take advantage of sth", "You should take advantage of online resources.", "你应该利用在线资源。"),
    ("give advice", "给建议", "give advice on sth", "My teacher gave me useful advice on writing.", "老师给了我有用的写作建议。"),
    ("give a presentation", "做展示；做报告", "give a presentation about/on sth", "I have to give a presentation about my research next week.", "我下周要做一个关于研究的展示。"),
    ("have a conversation", "交谈", "have a conversation with sb about sth", "I had a conversation with my tutor about my plan.", "我和导师谈了谈我的计划。"),
    ("have an impact", "有影响", "have an impact on sth", "Sleep can have an impact on learning efficiency.", "睡眠会影响学习效率。"),
    ("pay attention", "注意", "pay attention to sth", "You should pay attention to common mistakes in your writing.", "你应该注意写作中的常见错误。"),
    ("solve a problem", "解决问题", "solve a problem with sth", "We need to solve a problem with time management.", "我们需要解决时间管理方面的问题。"),
    ("face a challenge", "面对挑战", "face a serious challenge", "Many students face a challenge when they speak in public.", "很多学生公开发言时会面对挑战。"),
    ("raise a question", "提出问题", "raise a question about sth", "This result raises a question about the old method.", "这个结果对旧方法提出了一个问题。"),
    ("ask a question", "问问题", "ask a question about sth", "Do not be afraid to ask a question in class.", "不要害怕在课堂上问问题。"),
    ("reach an agreement", "达成一致", "reach an agreement on sth", "The group reached an agreement on the final topic.", "小组就最终主题达成了一致。"),
    ("draw a conclusion", "得出结论", "draw a conclusion from evidence", "We should draw a conclusion from the data, not from feelings.", "我们应该从数据而不是感觉中得出结论。"),
    ("provide evidence", "提供证据", "provide evidence for sth", "The article provides evidence for this argument.", "这篇文章为这个论点提供了证据。"),
    ("meet a requirement", "满足要求", "meet a requirement for sth", "This report does not meet the requirement for the course.", "这份报告没有满足课程要求。"),
    ("set a goal", "设定目标", "set a clear goal", "You should set a clear goal before you start.", "开始之前你应该设定一个清晰的目标。"),
    ("play a role", "发挥作用", "play an important role in sth", "Motivation plays an important role in language learning.", "动机在语言学习中发挥重要作用。"),
    ("strong evidence", "有力证据", "strong evidence for/of sth", "The study gives strong evidence for the new method.", "这项研究为新方法提供了有力证据。"),
    ("clear evidence", "清楚证据", "clear evidence of sth", "There is clear evidence of improvement in your writing.", "有清楚证据表明你的写作有进步。"),
    ("significant impact", "显著影响", "a significant impact on sth", "Regular sleep has a significant impact on memory.", "规律睡眠对记忆有显著影响。"),
    ("major problem", "主要问题", "a major problem with sth", "A major problem with this plan is the limited time.", "这个计划的主要问题是时间有限。"),
    ("serious issue", "严重问题", "a serious issue for sb/sth", "Air pollution is a serious issue in many cities.", "空气污染是很多城市的严重问题。"),
    ("common mistake", "常见错误", "a common mistake in sth", "A common mistake is to use long sentences without control.", "一个常见错误是无节制地使用长句。"),
    ("common practice", "常见做法", "a common practice in sth", "Peer review is a common practice in academic writing.", "同伴评审是学术写作中的常见做法。"),
    ("practical solution", "实用解决方案", "a practical solution to sth", "We need a practical solution to this problem.", "我们需要一个解决这个问题的实用方案。"),
    ("effective method", "有效方法", "an effective method for/of doing sth", "Writing short paragraphs is an effective method for practice.", "写短段落是一种有效的练习方法。"),
    ("important role", "重要作用", "play an important role in sth", "Feedback plays an important role in improving writing.", "反馈在提高写作中发挥重要作用。"),
    ("key factor", "关键因素", "a key factor in sth", "Consistency is a key factor in language learning.", "坚持是语言学习中的关键因素。"),
    ("main reason", "主要原因", "the main reason for sth / the main reason why", "The main reason for my delay was poor planning.", "我拖延的主要原因是计划不好。"),
    ("basic idea", "基本想法", "the basic idea of sth", "The basic idea is to use chunks in real sentences.", "基本想法是在真实句子中使用语块。"),
    ("general rule", "一般规则", "as a general rule", "As a general rule, short sentences are easier to control.", "一般来说，短句更容易控制。"),
    ("long-term effect", "长期影响", "a long-term effect on sth", "Daily reading has a long-term effect on vocabulary growth.", "每天阅读对词汇增长有长期影响。"),
    ("short-term solution", "短期解决方案", "a short-term solution to sth", "Memorizing answers is only a short-term solution.", "背答案只是一个短期解决方案。"),
    ("positive attitude", "积极态度", "a positive attitude toward sth", "A positive attitude can help you keep practicing.", "积极的态度能帮助你坚持练习。"),
    ("negative impact", "负面影响", "a negative impact on sth", "Too much screen time can have a negative impact on sleep.", "过多屏幕时间会对睡眠产生负面影响。"),
    ("valuable information", "有价值的信息", "valuable information about/on sth", "The survey provides valuable information about student habits.", "这项调查提供了关于学生习惯的有价值信息。"),
    ("reliable source", "可靠来源", "a reliable source of information", "A dictionary is a reliable source for checking usage.", "词典是查用法的可靠来源。"),
    ("personal experience", "个人经历", "from personal experience", "I know from personal experience that speaking practice is hard at first.", "我从个人经历知道，口语练习一开始很难。"),
    ("real problem", "真实问题", "a real problem for sb/sth", "The real problem is not vocabulary but lack of practice.", "真正的问题不是词汇，而是缺少练习。"),
    ("available resources", "可用资源", "available resources for sth", "We should make better use of the available resources.", "我们应该更好地利用可用资源。"),
    ("limited time", "有限时间", "with limited time", "With limited time, you should focus on the most useful phrases.", "时间有限时，你应该专注最有用的短语。"),
    ("wide range", "广泛范围", "a wide range of sth", "The course covers a wide range of topics.", "这门课涵盖了广泛的话题。"),
    ("access to", "获得；使用……的机会", "access to sth", "Students need access to reliable learning materials.", "学生需要获得可靠学习材料的机会。"),
    ("approach to", "处理……的方法", "an approach to sth/doing sth", "This is a useful approach to vocabulary learning.", "这是学习词汇的一种有用方法。"),
    ("attitude toward", "对……的态度", "attitude toward sth", "Your attitude toward mistakes affects your progress.", "你对错误的态度会影响你的进步。"),
    ("awareness of", "对……的意识", "awareness of sth", "Awareness of common errors can improve your writing.", "对常见错误的意识能提高你的写作。"),
    ("benefit of", "……的好处", "the benefit of sth/doing sth", "One benefit of reading aloud is better pronunciation.", "大声朗读的一个好处是发音更好。"),
    ("cause of", "……的原因", "the cause of sth", "Stress is a common cause of poor sleep.", "压力是睡眠不好的常见原因。"),
    ("concern about", "对……的担忧", "concern about sth", "There is growing concern about students' mental health.", "人们越来越担心学生的心理健康。"),
    ("connection between", "……之间的联系", "the connection between A and B", "There is a connection between sleep and memory.", "睡眠和记忆之间存在联系。"),
    ("effect on", "对……的影响", "the effect of A on B / the effect on B", "We need to study the effect on student motivation.", "我们需要研究对学生动机的影响。"),
    ("evidence of", "……的证据", "evidence of sth", "The test gives evidence of real improvement.", "测试提供了真正进步的证据。"),
    ("example of", "……的例子", "an example of sth", "This sentence is an example of natural English.", "这个句子是自然英语的一个例子。"),
    ("experience with", "……方面的经验", "experience with sth", "I have some experience with online learning.", "我有一些在线学习的经验。"),
    ("impact on", "对……的影响", "the impact of A on B / an impact on B", "Technology has a strong impact on education.", "技术对教育有很大影响。"),
    ("increase in", "……的增加", "an increase in sth", "There was an increase in student participation.", "学生参与度有所增加。"),
    ("influence on", "对……的影响", "the influence of A on B / an influence on B", "Parents can have a strong influence on study habits.", "父母会对学习习惯产生很大影响。"),
    ("lack of", "缺乏", "lack of sth", "A lack of practice is the main reason for slow progress.", "缺少练习是进步慢的主要原因。"),
    ("need for", "对……的需要", "a need for sth", "There is a clear need for regular speaking practice.", "显然需要规律的口语练习。"),
    ("opportunity for", "……的机会", "an opportunity for sth / for sb to do sth", "Group work gives students an opportunity for real communication.", "小组活动给学生真实交流的机会。"),
    ("problem with", "……的问题", "a problem with sth", "There is a problem with this translation.", "这个翻译有问题。"),
    ("reason for", "……的原因", "the reason for sth", "What is the reason for your answer?", "你的答案的原因是什么？"),
    ("relationship between", "……之间的关系", "the relationship between A and B", "The article studies the relationship between effort and progress.", "这篇文章研究努力和进步之间的关系。"),
    ("responsibility for", "对……的责任", "responsibility for sth", "Students should take responsibility for their own learning.", "学生应该对自己的学习负责。"),
    ("result of", "……的结果", "the result of sth", "This improvement is the result of daily practice.", "这种进步是每天练习的结果。"),
    ("solution to", "……的解决方案", "a solution to sth", "We need a better solution to this problem.", "我们需要一个更好的问题解决方案。"),
    ("understanding of", "对……的理解", "an understanding of sth", "A deeper understanding of grammar can support writing.", "对语法更深入的理解能支持写作。"),
    ("afraid of", "害怕", "be afraid of sth/doing sth", "Many students are afraid of making mistakes.", "很多学生害怕犯错。"),
    ("aware of", "意识到", "be aware of sth", "You should be aware of your common mistakes.", "你应该意识到自己的常见错误。"),
    ("capable of", "有能力", "be capable of doing sth", "You are capable of writing a clear paragraph.", "你有能力写出清楚的段落。"),
    ("certain about", "对……确定", "be certain about sth", "I am not certain about the answer.", "我对答案不确定。"),
    ("concerned about", "担心", "be concerned about sth", "Teachers are concerned about students' reading habits.", "老师担心学生的阅读习惯。"),
    ("different from", "与……不同", "be different from sth", "Spoken English is different from written English.", "英语口语和书面语不同。"),
    ("familiar with", "熟悉", "be familiar with sth", "I am familiar with the basic grammar rules.", "我熟悉基本语法规则。"),
    ("famous for", "因……出名", "be famous for sth", "This university is famous for engineering.", "这所大学因工程学而出名。"),
    ("good at", "擅长", "be good at sth/doing sth", "She is good at explaining difficult ideas.", "她擅长解释困难的想法。"),
    ("interested in", "对……感兴趣", "be interested in sth/doing sth", "I am interested in improving my spoken English.", "我对提高英语口语感兴趣。"),
    ("involved in", "参与", "be involved in sth", "More students should be involved in class discussions.", "更多学生应该参与课堂讨论。"),
    ("likely to", "可能", "be likely to do sth", "Students are likely to forget phrases they never use.", "学生可能会忘记从不用的短语。"),
    ("responsible for", "负责", "be responsible for sth", "Each member is responsible for one part of the project.", "每个成员负责项目的一部分。"),
    ("similar to", "与……相似", "be similar to sth", "This method is similar to shadowing.", "这种方法和跟读相似。"),
    ("suitable for", "适合", "be suitable for sb/sth", "This exercise is suitable for beginners.", "这个练习适合初学者。"),
    ("willing to", "愿意", "be willing to do sth", "I am willing to practice speaking every day.", "我愿意每天练口语。"),
    ("able to", "能够", "be able to do sth", "After practice, you will be able to use these chunks naturally.", "练习之后，你将能够自然地使用这些语块。"),
    ("ready to", "准备好", "be ready to do sth", "I am ready to try a harder exercise.", "我准备好尝试更难的练习。"),
    ("related to", "与……相关", "be related to sth", "This problem is related to time management.", "这个问题和时间管理有关。"),
    ("based on", "基于", "be based on sth", "Your answer should be based on evidence.", "你的答案应该基于证据。"),
    ("focused on", "专注于", "be focused on sth", "The lesson is focused on useful writing chunks.", "这节课专注于有用的写作语块。"),
    ("dependent on", "依赖", "be dependent on sth", "Success is dependent on regular practice.", "成功依赖规律练习。"),
    ("essential to", "对……必不可少", "be essential to sth", "Clear structure is essential to academic writing.", "清晰结构对学术写作必不可少。"),
    ("important for", "对……重要", "be important for sth/sb", "Feedback is important for language learners.", "反馈对语言学习者很重要。"),
    ("available to", "可供……使用", "be available to sb", "The materials are available to all students.", "这些材料可供所有学生使用。"),
    ("agree with", "同意某人/观点", "agree with sb/sth", "I agree with your main point.", "我同意你的主要观点。"),
    ("agree on", "就……达成一致", "agree on sth", "We need to agree on a clear plan.", "我们需要就一个清晰计划达成一致。"),
    ("apply for", "申请", "apply for sth", "She wants to apply for a summer program.", "她想申请一个暑期项目。"),
    ("ask for", "请求", "ask for sth", "You can ask for feedback after class.", "你可以课后请求反馈。"),
    ("believe in", "相信", "believe in sth/sb", "I believe in the value of daily practice.", "我相信每日练习的价值。"),
    ("belong to", "属于", "belong to sb/sth", "This file belongs to the review section.", "这个文件属于复习部分。"),
    ("care about", "关心", "care about sth", "Good teachers care about student progress.", "好的老师关心学生进步。"),
    ("complain about", "抱怨", "complain about sth", "It is easy to complain about homework.", "抱怨作业很容易。"),
    ("concentrate on", "集中注意力于", "concentrate on sth", "Try to concentrate on one skill at a time.", "试着一次专注一项技能。"),
    ("consist of", "由……组成", "consist of sth", "The course consists of ten new-content chapters.", "这门课程由十个新内容章节组成。"),
    ("depend on", "取决于；依赖", "depend on sth", "Your result will depend on regular review.", "你的结果将取决于规律复习。"),
    ("deal with", "处理", "deal with sth", "We need to deal with this problem step by step.", "我们需要一步步处理这个问题。"),
    ("focus on", "专注于", "focus on sth", "Focus on accuracy before speed.", "先专注准确性，再追求速度。"),
    ("look at", "看；研究", "look at sth", "Let's look at the example first.", "我们先看这个例子。"),
    ("look for", "寻找", "look for sth", "I am looking for a better way to review.", "我正在寻找更好的复习方法。"),
    ("look into", "调查", "look into sth", "The teacher will look into the cause of the mistake.", "老师会调查这个错误的原因。"),
    ("pay for", "支付", "pay for sth", "Students should not have to pay for every learning resource.", "学生不应该为每种学习资源付费。"),
    ("rely on", "依赖", "rely on sth/sb", "Do not rely on translation alone.", "不要只依赖翻译。"),
    ("respond to", "回应", "respond to sth", "Please respond to the question in English.", "请用英语回答这个问题。"),
    ("refer to", "指的是；参考", "refer to sth", "This phrase refers to a formal situation.", "这个短语指的是正式场景。"),
    ("result in", "导致", "result in sth", "Poor planning can result in wasted time.", "计划不好会导致时间浪费。"),
    ("suffer from", "遭受", "suffer from sth", "Some students suffer from test anxiety.", "一些学生受考试焦虑困扰。"),
    ("talk about", "谈论", "talk about sth", "Today I want to talk about my study plan.", "今天我想谈谈我的学习计划。"),
    ("think about", "思考", "think about sth", "Think about how you can use this phrase.", "想想你如何使用这个短语。"),
    ("wait for", "等待", "wait for sth/sb", "Do not wait for perfect grammar before speaking.", "不要等语法完美了才开口说。"),
    ("a lot of", "许多", "a lot of + plural/uncountable noun", "A lot of students know words but cannot use them.", "很多学生认识单词但不会使用。"),
    ("a number of", "若干；许多", "a number of + plural noun", "A number of students improved after regular review.", "许多学生在规律复习后提高了。"),
    ("a wide range of", "广泛的", "a wide range of + plural noun", "The activity covers a wide range of useful expressions.", "这个活动涵盖广泛的有用表达。"),
    ("one of the most", "最……之一", "one of the most + adjective + plural noun", "This is one of the most useful methods for beginners.", "这是对初学者最有用的方法之一。"),
    ("the fact that", "……这一事实", "the fact that + clause", "The fact that you can understand it does not mean you can use it.", "你能理解它这一事实并不意味着你能使用它。"),
    ("the idea that", "……这个想法", "the idea that + clause", "The idea that grammar alone is enough is misleading.", "只靠语法就够了这个想法是误导性的。"),
    ("the reason why", "……的原因", "the reason why + clause", "The reason why I practice daily is simple.", "我每天练习的原因很简单。"),
    ("the way in which", "……的方式", "the way in which + clause", "The way in which you review affects your memory.", "你复习的方式会影响记忆。"),
    ("the extent to which", "……的程度", "the extent to which + clause", "We need to measure the extent to which practice improves fluency.", "我们需要衡量练习提高流利度的程度。"),
    ("the degree to which", "……的程度", "the degree to which + clause", "The degree to which feedback helps depends on timing.", "反馈有多大帮助取决于时机。"),
    ("the relationship between", "……之间的关系", "the relationship between A and B", "The relationship between practice and fluency is clear.", "练习和流利度之间的关系很清楚。"),
    ("the difference between", "……之间的区别", "the difference between A and B", "The difference between knowing and using a phrase is important.", "认识短语和会用短语之间的区别很重要。"),
    ("the impact of", "……的影响", "the impact of sth on sth", "The impact of sleep on learning is often underestimated.", "睡眠对学习的影响常被低估。"),
    ("the role of", "……的作用", "the role of sth in sth", "The role of review in learning is essential.", "复习在学习中的作用非常关键。"),
    ("the importance of", "……的重要性", "the importance of sth", "This exercise shows the importance of active recall.", "这个练习显示了主动回忆的重要性。"),
    ("in terms of", "就……而言", "in terms of sth", "In terms of writing, accuracy matters more than speed at first.", "就写作而言，初期准确性比速度更重要。"),
    ("in the context of", "在……背景下", "in the context of sth", "This phrase is common in the context of academic writing.", "这个短语在学术写作语境中很常见。"),
    ("in relation to", "关于；相对于", "in relation to sth", "The issue should be discussed in relation to student needs.", "这个问题应该结合学生需求来讨论。"),
    ("with respect to", "关于；就……而言", "with respect to sth", "With respect to grammar, your sentence is correct.", "就语法而言，你的句子是正确的。"),
    ("with regard to", "关于", "with regard to sth", "With regard to speaking, confidence is important.", "关于口语，自信很重要。"),
    ("as a result of", "由于；作为……的结果", "as a result of sth", "As a result of daily practice, her writing became clearer.", "由于每天练习，她的写作变得更清楚。"),
    ("due to the fact that", "由于……这一事实", "due to the fact that + clause", "The plan failed due to the fact that no one reviewed it.", "计划失败是因为没有人复习它。"),
    ("at the same time", "同时", "at the same time", "You need accuracy, but at the same time you need fluency.", "你需要准确性，但同时也需要流利度。"),
    ("in the long run", "从长远来看", "in the long run", "In the long run, regular review is more useful than cramming.", "从长远来看，规律复习比临时抱佛脚更有用。"),
    ("in most cases", "在大多数情况下", "in most cases", "In most cases, simple sentences are clearer.", "在大多数情况下，简单句更清楚。"),
    ("I mean", "我的意思是", "I mean, + clarification", "I mean, you should practice the phrase in a real sentence.", "我的意思是，你应该在真实句子中练这个短语。"),
    ("you know", "你知道；口语填充", "you know, + shared idea", "Speaking practice is hard at first, you know.", "你知道，口语练习一开始很难。"),
    ("kind of", "有点；某种程度上", "kind of + adjective", "This exercise is kind of difficult at first.", "这个练习一开始有点难。"),
    ("sort of", "有点；某种程度上", "sort of + adjective", "The answer is sort of correct, but it sounds unnatural.", "这个答案有点对，但听起来不自然。"),
    ("pretty much", "差不多；基本上", "pretty much + verb/adjective / pretty much the same", "I pretty much understand the idea now.", "我现在基本上理解这个想法了。"),
    ("more or less", "差不多", "more or less", "The two methods are more or less the same.", "这两种方法差不多。"),
    ("at least", "至少", "at least + number/clause", "You should review the phrase at least once tomorrow.", "你明天至少应该复习这个短语一次。"),
    ("to be honest", "说实话", "to be honest, + clause", "To be honest, I need more speaking practice.", "说实话，我需要更多口语练习。"),
    ("to be fair", "公平地说", "to be fair, + clause", "To be fair, the task is difficult but useful.", "公平地说，这个任务很难但有用。"),
    ("as far as I know", "据我所知", "as far as I know, + clause", "As far as I know, this is a common expression.", "据我所知，这是一个常见表达。"),
    ("as far as I can tell", "据我判断", "as far as I can tell, + clause", "As far as I can tell, your answer is natural.", "据我判断，你的答案很自然。"),
    ("if I remember correctly", "如果我没记错", "if I remember correctly, + clause", "If I remember correctly, we learned this phrase yesterday.", "如果我没记错，我们昨天学过这个短语。"),
    ("if that makes sense", "如果这样说得通", "if that makes sense", "I try to learn phrases in groups, if that makes sense.", "我试着按组学习短语，如果这样说得通的话。"),
    ("the thing is", "问题是；关键是", "the thing is, + clause", "The thing is, I understand the phrase but forget to use it.", "问题是，我理解这个短语但忘了使用它。"),
    ("the point is", "重点是", "the point is that + clause", "The point is that you need active recall.", "重点是你需要主动回忆。"),
    ("what I mean is", "我的意思是", "what I mean is that + clause", "What I mean is that examples are not enough.", "我的意思是，只有例句还不够。"),
    ("what I'm trying to say is", "我想说的是", "what I'm trying to say is that + clause", "What I'm trying to say is that output matters.", "我想说的是，输出很重要。"),
    ("you could say that", "可以说", "you could say that + clause", "You could say that review is the real test.", "可以说，复习才是真正的测试。"),
    ("I was wondering if", "我想知道是否", "I was wondering if + clause", "I was wondering if you could give me feedback.", "我想知道你是否能给我反馈。"),
    ("do you happen to know", "你是否碰巧知道", "do you happen to know + wh-/if clause", "Do you happen to know how to use this phrase?", "你是否碰巧知道怎么使用这个短语？"),
    ("that makes sense", "说得通；有道理", "that makes sense", "That makes sense because review strengthens memory.", "这说得通，因为复习会加强记忆。"),
    ("I see what you mean", "我明白你的意思", "I see what you mean", "I see what you mean, but I need more examples.", "我明白你的意思，但我需要更多例子。"),
    ("I get your point", "我明白你的观点", "I get your point", "I get your point, and I agree with your suggestion.", "我明白你的观点，也同意你的建议。"),
    ("let me think", "让我想想", "let me think", "Let me think; I need a better example.", "让我想想，我需要一个更好的例子。"),
    ("it depends", "看情况", "it depends on sth", "It depends on how much time you have.", "这取决于你有多少时间。"),
    ("it is important to note that", "需要注意的是", "it is important to note that + clause", "It is important to note that fluency takes time.", "需要注意的是，流利度需要时间。"),
    ("it should be noted that", "应该指出的是", "it should be noted that + clause", "It should be noted that the sample size is small.", "应该指出的是，样本量很小。"),
    ("it is widely believed that", "人们普遍认为", "it is widely believed that + clause", "It is widely believed that practice improves fluency.", "人们普遍认为练习会提高流利度。"),
    ("it is generally accepted that", "普遍认为", "it is generally accepted that + clause", "It is generally accepted that feedback helps learners.", "普遍认为反馈能帮助学习者。"),
    ("it is often argued that", "人们经常认为", "it is often argued that + clause", "It is often argued that grammar should be taught in context.", "人们经常认为语法应该在语境中教学。"),
    ("there is evidence that", "有证据表明", "there is evidence that + clause", "There is evidence that active recall improves memory.", "有证据表明主动回忆能提高记忆。"),
    ("there is no doubt that", "毫无疑问", "there is no doubt that + clause", "There is no doubt that regular practice is useful.", "毫无疑问，规律练习是有用的。"),
    ("there is little evidence that", "几乎没有证据表明", "there is little evidence that + clause", "There is little evidence that cramming leads to long-term learning.", "几乎没有证据表明突击学习能带来长期学习效果。"),
    ("this suggests that", "这表明", "this suggests that + clause", "This suggests that review should be part of the plan.", "这表明复习应该成为计划的一部分。"),
    ("this indicates that", "这说明", "this indicates that + clause", "This indicates that the method is working.", "这说明这个方法正在起作用。"),
    ("this implies that", "这意味着", "this implies that + clause", "This implies that students need more output practice.", "这意味着学生需要更多输出练习。"),
    ("this demonstrates that", "这证明", "this demonstrates that + clause", "This demonstrates that small habits can change results.", "这证明小习惯能改变结果。"),
    ("this highlights the importance of", "这凸显了……的重要性", "this highlights the importance of sth", "This highlights the importance of spaced review.", "这凸显了间隔复习的重要性。"),
    ("this raises the question of", "这提出了……的问题", "this raises the question of sth/wh-clause", "This raises the question of how often students should review.", "这提出了学生应该多久复习一次的问题。"),
    ("this can be explained by", "这可以由……解释", "this can be explained by sth", "This can be explained by a lack of practice.", "这可以由缺少练习来解释。"),
    ("this is consistent with", "这与……一致", "this is consistent with sth", "This is consistent with previous research on memory.", "这与之前关于记忆的研究一致。"),
    ("this is supported by", "这得到了……支持", "this is supported by sth", "This is supported by the survey results.", "这得到了调查结果的支持。"),
    ("this is due to", "这是由于", "this is due to sth", "This is due to poor planning.", "这是由于计划不好。"),
    ("this is likely to", "这很可能", "this is likely to do sth", "This is likely to improve your confidence.", "这很可能会提高你的自信。"),
    ("this may lead to", "这可能导致", "this may lead to sth", "This may lead to better long-term memory.", "这可能带来更好的长期记忆。"),
    ("this has implications for", "这对……有启示", "this has implications for sth", "This has implications for classroom teaching.", "这对课堂教学有启示。"),
    ("the results show that", "结果表明", "the results show that + clause", "The results show that students improved after review.", "结果表明学生在复习后提高了。"),
    ("the findings suggest that", "研究发现表明", "the findings suggest that + clause", "The findings suggest that output practice is necessary.", "研究发现表明输出练习是必要的。"),
    ("further research is needed to", "需要进一步研究来", "further research is needed to do sth", "Further research is needed to test this method.", "需要进一步研究来测试这个方法。"),
    ("taken together, these findings suggest that", "综合来看，这些发现表明", "taken together, these findings suggest that + clause", "Taken together, these findings suggest that active recall is effective.", "综合来看，这些发现表明主动回忆是有效的。"),
]


CHAPTERS = [
    ("学习计划与进步", [
        "make a decision", "make progress", "make an effort", "set a goal", "pay attention",
        "effective method", "basic idea", "limited time", "available resources", "in the long run",
        "need for", "opportunity for", "good at", "interested in", "willing to",
        "able to", "focus on", "concentrate on", "a lot of", "to be honest",
    ]),
    ("问题、挑战与解决", [
        "make a mistake", "solve a problem", "face a challenge", "take action", "practical solution",
        "major problem", "serious issue", "common mistake", "real problem", "short-term solution",
        "cause of", "problem with", "reason for", "solution to", "afraid of",
        "ready to", "deal with", "look into", "result in", "this can be explained by",
    ]),
    ("证据、信息与结论", [
        "draw a conclusion", "provide evidence", "strong evidence", "clear evidence", "valuable information",
        "reliable source", "evidence of", "example of", "based on", "refer to",
        "look at", "the fact that", "the idea that", "the results show that", "the findings suggest that",
        "there is evidence that", "there is little evidence that", "this is supported by", "this is consistent with",
        "taken together, these findings suggest that",
    ]),
    ("影响、作用与结果", [
        "make a difference", "have an impact", "play a role", "significant impact", "important role",
        "key factor", "long-term effect", "negative impact", "effect on", "impact on",
        "influence on", "result of", "the impact of", "the role of", "the importance of",
        "this suggests that", "this indicates that", "this implies that", "this demonstrates that",
        "this has implications for",
    ]),
    ("责任、要求与正式表达", [
        "take responsibility", "meet a requirement", "give a presentation", "common practice", "general rule",
        "responsibility for", "responsible for", "involved in", "suitable for", "essential to",
        "important for", "apply for", "pay for", "wait for", "in terms of",
        "with respect to", "with regard to", "it is important to note that", "it should be noted that",
        "in most cases",
    ]),
    ("讨论、提问与协商", [
        "give advice", "have a conversation", "raise a question", "ask a question", "reach an agreement",
        "concern about", "connection between", "relationship between", "different from", "similar to",
        "agree with", "agree on", "ask for", "respond to", "talk about",
        "think about", "I mean", "what I mean is", "I see what you mean", "I get your point",
    ]),
    ("资源、机会与依赖", [
        "take advantage of", "take notes", "access to", "benefit of", "increase in",
        "lack of", "aware of", "capable of", "available to", "dependent on",
        "belong to", "consist of", "depend on", "rely on", "look for",
        "a number of", "a wide range of", "one of the most", "the way in which", "the extent to which",
    ]),
    ("态度、观点与不确定表达", [
        "attitude toward", "awareness of", "personal experience", "positive attitude", "certain about",
        "concerned about", "familiar with", "famous for", "care about", "complain about",
        "believe in", "related to", "at least", "to be fair", "as far as I know",
        "as far as I can tell", "if I remember correctly", "it depends", "you could say that", "let me think",
    ]),
    ("原因、比较与学术背景", [
        "main reason", "approach to", "experience with", "understanding of", "likely to",
        "focused on", "suffer from", "the reason why", "the degree to which", "the relationship between",
        "the difference between", "in the context of", "in relation to", "as a result of", "due to the fact that",
        "at the same time", "it is widely believed that", "it is generally accepted that",
        "it is often argued that", "there is no doubt that",
    ]),
    ("口语衔接与最终总结", [
        "take a break", "wide range", "you know", "kind of", "sort of",
        "pretty much", "more or less", "if that makes sense", "the thing is", "the point is",
        "what I'm trying to say is", "I was wondering if", "do you happen to know", "that makes sense",
        "this highlights the importance of", "this raises the question of", "this is due to",
        "this is likely to", "this may lead to", "further research is needed to",
    ]),
]


SCHEDULE = {
    1: [("new", 1)],
    2: [("new", 2), ("D1", 1)],
    3: [("new", 3), ("D1", 2)],
    4: [("new", 4), ("D1", 3), ("D3", 1)],
    5: [("new", 5), ("D1", 4), ("D3", 2)],
    6: [("new", 6), ("D1", 5), ("D3", 3)],
    7: [("new", 7), ("D1", 6), ("D3", 4)],
    8: [("new", 8), ("D1", 7), ("D3", 5), ("D7", 1)],
    9: [("new", 9), ("D1", 8), ("D3", 6), ("D7", 2)],
    10: [("new", 10), ("D1", 9), ("D3", 7), ("D7", 3)],
    11: [("D1", 10), ("D3", 8), ("D7", 4)],
    12: [("D3", 9), ("D7", 5)],
    13: [("D3", 10), ("D7", 6)],
    14: [("D7", 7)],
    15: [("D7", 8)],
    16: [("D7", 9)],
    17: [("D7", 10), ("final", 0)],
}


DATA = {
    phrase: {
        "phrase": phrase,
        "cn": cn,
        "pattern": pattern,
        "en": en,
        "zh": zh,
    }
    for phrase, cn, pattern, en, zh in ENTRIES
}


EXTRAS = {
    "make a decision": {
        "collocations": ["make a difficult decision", "make a final decision", "make a decision about sth", "make a decision to do sth"],
        "core_en": "I need to make a decision about my study plan before Sunday.",
        "core_zh": "我需要在周日前决定我的学习计划。",
        "natural_en": "I keep collecting advice, but at some point I have to make a decision and follow one plan.",
        "natural_zh": "我一直在收集建议，但总得找个时间做决定，然后执行一个计划。",
        "guided_zh": "这周我不能一直犹豫，得先定下来学习计划。",
        "guided_en": "I need to make a decision about my study plan this week.",
    },
    "make progress": {
        "collocations": ["make steady progress", "make real progress", "make significant progress", "make progress in/with sth"],
        "core_en": "I have made steady progress in English writing this month.",
        "core_zh": "这个月我在英语写作方面取得了稳定进步。",
        "natural_en": "The change is not dramatic, but I can tell I am making progress because I pause less when I speak.",
        "natural_zh": "变化没有那么夸张，但我能感觉到自己在进步，因为说话时停顿少了。",
        "guided_zh": "现在变化还不大，但我写英文时比以前顺了。",
        "guided_en": "I have made real progress in English writing.",
    },
    "make an effort": {
        "collocations": ["make a real effort", "make a serious effort", "make a conscious effort", "make an effort to do sth"],
        "core_en": "I will make a conscious effort to use new chunks when I speak.",
        "core_zh": "说英语时，我会刻意使用新的语块。",
        "natural_en": "If I only read examples, nothing changes; I need to make an effort to use them in my own sentences.",
        "natural_zh": "如果我只是看例句，什么都不会变；我得努力把它们用进自己的句子里。",
        "guided_zh": "只看例句不够，我得刻意把新表达说出来。",
        "guided_en": "I need to make an effort to use new expressions when I speak.",
    },
    "set a goal": {
        "collocations": ["set a clear goal", "set a realistic goal", "set a specific goal", "set a goal for sth"],
        "core_en": "I want to set a clear goal for this week's speaking practice.",
        "core_zh": "我想为这周的口语练习设定一个清晰目标。",
        "natural_en": "Instead of saying 'study more English,' I set a goal: record one short answer every night.",
        "natural_zh": "我不说“多学英语”这种空话，而是设了一个目标：每晚录一个简短回答。",
        "guided_zh": "别只说多学英语，我想把这周的口语目标定具体。",
        "guided_en": "I want to set a specific goal for my speaking practice this week.",
    },
    "pay attention": {
        "collocations": ["pay close attention to sth", "pay special attention to sth", "pay attention in class", "pay attention to mistakes/details"],
        "core_en": "You should pay attention to the mistakes you repeat most often.",
        "core_zh": "你应该注意那些最常重复的错误。",
        "natural_en": "When I review my writing, I pay special attention to verbs and prepositions.",
        "natural_zh": "复盘写作时，我会特别注意动词和介词。",
        "guided_zh": "复盘作文时，我最该盯住那些反复出现的小错。",
        "guided_en": "When I review my writing, I should pay attention to the mistakes I keep making.",
    },
    "effective method": {
        "collocations": ["an effective method for sth", "an effective method of doing sth", "a highly effective method", "the most effective method"],
        "core_en": "Writing one short paragraph a day is an effective method for improving fluency.",
        "core_zh": "每天写一个短段落是提高流利度的有效方法。",
        "natural_en": "For me, the most effective method is not memorizing lists but reusing phrases in real answers.",
        "natural_zh": "对我来说，最有效的方法不是背清单，而是在真实回答里反复使用短语。",
        "guided_zh": "对我来说，最管用的不是背清单，而是在回答里反复用这些表达。",
        "guided_en": "For me, the most effective method is to reuse these chunks in real answers.",
    },
    "basic idea": {
        "collocations": ["the basic idea of sth", "the basic idea behind sth", "understand the basic idea", "the basic idea is that ..."],
        "core_en": "The basic idea is to learn chunks through output, not just recognition.",
        "core_zh": "基本想法是通过输出来学习语块，而不是只做到认识。",
        "natural_en": "Once you understand the basic idea, the daily routine is simple: read, use, recall, and review.",
        "natural_zh": "一旦理解了基本想法，每天的流程就很简单：读、用、回忆、复习。",
        "guided_zh": "这个方法的核心很简单：别只认识短语，要把它用出来。",
        "guided_en": "The basic idea is to use chunks actively, not just recognize them.",
    },
    "limited time": {
        "collocations": ["with limited time", "have limited time", "limited time available", "limited time to do sth"],
        "core_en": "With limited time, I should focus on the phrases I can actually use.",
        "core_zh": "时间有限时，我应该专注于真正能用的短语。",
        "natural_en": "I have limited time after work, so the exercises need to be short but demanding.",
        "natural_zh": "下班后我的时间有限，所以练习必须短但有强度。",
        "guided_zh": "我每天能学的时间不多，所以练习必须短但有效。",
        "guided_en": "I have limited time each day, so the exercises need to be short but effective.",
    },
    "available resources": {
        "collocations": ["use available resources", "make use of available resources", "take advantage of available resources", "available online resources"],
        "core_en": "I should make better use of the available resources instead of looking for more.",
        "core_zh": "我应该更好地利用现有资源，而不是一直找更多资料。",
        "natural_en": "Before buying another course, I should check whether I am using the available resources well.",
        "natural_zh": "买另一门课之前，我应该先看看自己有没有用好手头资源。",
        "guided_zh": "先别急着找新课，我应该把手头资料用好。",
        "guided_en": "Before looking for another course, I should make better use of the available resources.",
    },
    "in the long run": {
        "collocations": ["in the long run", "help in the long run", "matter in the long run", "pay off in the long run"],
        "core_en": "In the long run, active recall is more useful than rereading.",
        "core_zh": "从长远来看，主动回忆比反复阅读更有用。",
        "natural_en": "The daily work feels slow, but in the long run it should make my English more automatic.",
        "natural_zh": "每天这样练感觉很慢，但长期看应该会让我的英语表达更自动。",
        "guided_zh": "这种练习短期看慢，但长期会让表达更自动。",
        "guided_en": "This practice feels slow at first, but it will help me in the long run.",
    },
    "need for": {
        "collocations": ["a clear need for sth", "a growing need for sth", "an urgent need for sth", "the need for regular practice"],
        "core_en": "There is a clear need for more speaking practice.",
        "core_zh": "显然需要更多口语练习。",
        "natural_en": "My hesitation in conversation shows the need for regular, low-pressure speaking tasks.",
        "natural_zh": "我对话时会犹豫，这说明我需要规律且压力较低的口语任务。",
        "guided_zh": "我一开口就卡，说明我确实需要更稳定的口语练习。",
        "guided_en": "My hesitation shows a clear need for regular speaking practice.",
    },
    "opportunity for": {
        "collocations": ["an opportunity for practice", "an opportunity for growth", "an opportunity for real communication", "give/provide an opportunity for sth"],
        "core_en": "Group work gives students an opportunity for real communication.",
        "core_zh": "小组活动给学生真实交流的机会。",
        "natural_en": "A short voice message can be an opportunity for speaking practice if I use it deliberately.",
        "natural_zh": "如果我有意识地使用，一段短语音也可以变成口语练习机会。",
        "guided_zh": "哪怕是一段语音消息，也可以拿来练真实表达。",
        "guided_en": "Even a short voice message can be an opportunity for real speaking practice.",
    },
    "good at": {
        "collocations": ["be good at sth", "be good at doing sth", "not very good at sth", "get good at sth"],
        "core_en": "She is good at explaining difficult ideas in simple language.",
        "core_zh": "她擅长用简单语言解释困难概念。",
        "natural_en": "I am not very good at speaking yet, but I know what I need to practice.",
        "natural_zh": "我现在口语还不太好，但我知道自己需要练什么。",
        "guided_zh": "我现在口语还不算强，但知道问题在哪。",
        "guided_en": "I am not very good at speaking yet, but I know what I need to practice.",
    },
    "interested in": {
        "collocations": ["be interested in sth", "be interested in doing sth", "be especially interested in sth", "be genuinely interested in sth"],
        "core_en": "I am interested in improving my spoken English.",
        "core_zh": "我对提高英语口语感兴趣。",
        "natural_en": "I am especially interested in phrases that I can use in both writing and speaking.",
        "natural_zh": "我尤其想学那些写作和口语都能用的表达。",
        "guided_zh": "我最想学那种写作和口语都能用的表达。",
        "guided_en": "I am especially interested in expressions that I can use in both writing and speaking.",
    },
    "willing to": {
        "collocations": ["be willing to try", "be willing to change", "be willing to spend time", "be willing to sound awkward"],
        "core_en": "I am willing to practice speaking for ten minutes every day.",
        "core_zh": "我愿意每天练十分钟口语。",
        "natural_en": "I am willing to sound awkward for a while if that helps me become more fluent.",
        "natural_zh": "如果这能让我说得更流利，我愿意先别扭一段时间。",
        "guided_zh": "为了说得更顺，我可以接受一开始说得别扭一点。",
        "guided_en": "I am willing to sound awkward at first if it helps me become more fluent.",
    },
    "able to": {
        "collocations": ["be able to do sth", "eventually be able to do sth", "be able to use sth naturally", "be able to explain sth clearly"],
        "core_en": "After enough practice, I will be able to use these chunks naturally.",
        "core_zh": "经过足够练习后，我将能够自然地使用这些语块。",
        "natural_en": "The goal is not to recite the list; the goal is to be able to use the phrases under pressure.",
        "natural_zh": "目标不是背出清单，而是在有压力时也能用出这些短语。",
        "guided_zh": "目标不是背出清单，而是在需要表达时能用出来。",
        "guided_en": "The goal is not to recite the list, but to be able to use the phrases when I need them.",
    },
    "focus on": {
        "collocations": ["focus on accuracy", "focus on fluency", "focus on the details", "focus on doing sth"],
        "core_en": "At first, I should focus on accuracy before speed.",
        "core_zh": "一开始，我应该先关注准确性，再关注速度。",
        "natural_en": "If I try to fix every weakness at once, I cannot focus on the phrases that matter most.",
        "natural_zh": "如果我想一次解决所有弱点，就没法专注最重要的表达。",
        "guided_zh": "我不能一次改所有问题，得先抓最重要的表达。",
        "guided_en": "I cannot fix everything at once, so I need to focus on the most useful expressions.",
    },
    "concentrate on": {
        "collocations": ["concentrate on one task", "concentrate on one skill", "concentrate on doing sth", "fully concentrate on sth"],
        "core_en": "Try to concentrate on one skill at a time.",
        "core_zh": "试着一次只专注一项技能。",
        "natural_en": "During the recall test, I need to concentrate on meaning, not just spelling.",
        "natural_zh": "做回忆测试时，我需要关注意思，而不只是拼写。",
        "guided_zh": "做默写时，我不该只盯拼写，也要想清楚意思。",
        "guided_en": "During recall, I need to concentrate on meaning, not just spelling.",
    },
    "a lot of": {
        "collocations": ["a lot of students", "a lot of time", "a lot of practice", "a lot of new material"],
        "core_en": "A lot of students know many words but cannot use them.",
        "core_zh": "很多学生认识很多单词，但不会使用它们。",
        "natural_en": "I do not need a lot of new material; I need more practice with the material I already have.",
        "natural_zh": "我不需要大量新材料；我需要把已有材料练得更熟。",
        "guided_zh": "我缺的不是更多资料，而是把已有资料练熟。",
        "guided_en": "I do not need a lot of new material; I need more practice with what I already have.",
    },
    "to be honest": {
        "collocations": ["to be honest, I think ...", "to be honest, I feel ...", "to be honest, I need ...", "to be completely honest"],
        "core_en": "To be honest, I need more speaking practice.",
        "core_zh": "说实话，我需要更多口语练习。",
        "natural_en": "To be honest, I understand most examples, but I still forget the phrases when I speak.",
        "natural_zh": "说实话，我能看懂大多数例句，但一开口还是会忘这些短语。",
        "guided_zh": "老实说，我看得懂例句，但一开口还是想不起来。",
        "guided_en": "To be honest, I understand the examples, but I still forget the phrases when I speak.",
    },
}
EXTRAS.update(CURATED_EXTRAS)
LEGACY_EXTRAS = {phrase: dict(details) for phrase, details in EXTRAS.items()}
for phrase, details in V2_EXTRAS.items():
    EXTRAS.setdefault(phrase, {}).update(details)
for phrase, (core_example, core_translation) in CORE_OVERRIDES.items():
    EXTRAS[phrase].update({"core_en": core_example, "core_zh": core_translation})
for phrase, items in COLLOCATION_OVERRIDES.items():
    EXTRAS[phrase]["collocations"] = items


CATEGORY_LABELS = [
    (25, "动词+名词"),
    (50, "形容词+名词"),
    (75, "名词+介词"),
    (100, "形容词+介词"),
    (125, "动词+介词"),
    (150, "写作固定搭配"),
    (175, "口语块"),
    (200, "学术写作块"),
]

CATEGORY = {}
for index, (phrase, *_rest) in enumerate(ENTRIES, 1):
    for upper, label in CATEGORY_LABELS:
        if index <= upper:
            CATEGORY[phrase] = label
            break

CATEGORY.update({
    "willing to": "形容词+不定式",
    "able to": "形容词+不定式",
    "ready to": "形容词+不定式",
    "likely to": "形容词+不定式",
})


CUE_OVERRIDES = {
    "effect on": "对……的效果/作用",
    "impact on": "对……的影响",
    "influence on": "对……的影响力",
    "the impact of": "……的影响（the impact of）",
    "kind of": "有点；某种程度上（kind-of 口语弱化）",
    "sort of": "有点；某种程度上（sort-of 口语弱化）",
    "pretty much": "差不多；基本上",
    "more or less": "差不多；大体上",
}


CLOZE_PATTERNS = {
    "give advice": r"\b(?:give|gives|gave|given|giving)(?:\s+\w+){0,4}\s+advice\b",
    "have a conversation": r"\b(?:have|has|had|having)(?:\s+\w+){0,4}\s+conversation\b",
    "make a difference": r"\b(?:make|makes|made|making)(?:\s+\w+){0,4}\s+difference\b",
    "make progress": r"\b(?:make|makes|made|making)(?:\s+\w+){0,3}\s+progress\b",
    "make an effort": r"\b(?:make|makes|made|making)(?:\s+\w+){0,4}\s+effort\b",
    "set a goal": r"\b(?:set|sets|setting)(?:\s+\w+){0,4}\s+goal\b",
    "consist of": r"\bconsist(?:s|ed|ing)?\s+of\b",
    "look for": r"\blook(?:s|ed|ing)?\s+for\b",
}


def chapter_items(chapter_no):
    return [DATA[p] for p in CHAPTERS[chapter_no - 1][1]]


def chapter_title(chapter_no):
    return CHAPTERS[chapter_no - 1][0]


def blank_phrase(sentence, phrase):
    pattern = CLOZE_PATTERNS.get(phrase, re.escape(phrase))
    result, count = re.subn(pattern, "_____", sentence, count=1, flags=re.IGNORECASE)
    if count:
        return result
    return f"{sentence} [chunk: _____]"


def recall_cue(item):
    cue = CUE_OVERRIDES.get(item["phrase"], item["cn"])
    return f"{cue}（{CATEGORY[item['phrase']]}）"


def shuffled(items, key):
    result = list(items)
    seed = int.from_bytes(hashlib.sha256(key.encode("utf-8")).digest()[:8], "big")
    random.Random(seed).shuffle(result)
    return result


def guided_cn_en_items(day):
    return shuffled(chapter_items(day), f"ch{day:02d}:guided-cn-en")


def qa_tasks(day):
    tasks = shuffled(V2_QA_TASKS[day], f"ch{day:02d}:guided-qa")
    result = []
    for index, task in enumerate(tasks, 1):
        rendered = dict(task)
        rendered["phrases"] = shuffled(
            task["phrases"], f"ch{day:02d}:guided-qa:{index}:phrases"
        )
        result.append(rendered)
    return result


def recall_part_a_items(day):
    return shuffled(chapter_items(day), f"ch{day:02d}:recall:a")


def recall_part_b_items(day):
    return shuffled(chapter_items(day), f"ch{day:02d}:recall:b")[:10]


def recall_part_c_items(day):
    return shuffled(chapter_items(day), f"ch{day:02d}:recall:c")[:8]


def output_task(day, mode):
    task = dict(V2_OUTPUT_TASKS[day][mode])
    task["phrases"] = shuffled(task["phrases"], f"ch{day:02d}:output:{mode}")
    return task


def d1_part_a_items(ch):
    return shuffled(chapter_items(ch), f"ch{ch:02d}:d1:a")


def d1_part_b_items(ch):
    return shuffled(chapter_items(ch), f"ch{ch:02d}:d1:b")[:6]


def d3_part_a_items(ch):
    return shuffled(chapter_items(ch), f"ch{ch:02d}:d3:a")[:10]


def d3_part_b_phrases(ch):
    return shuffled(D3_TASKS[ch]["phrases"], f"ch{ch:02d}:d3:b")


def d7_part_a_items(ch):
    return shuffled(chapter_items(ch), f"ch{ch:02d}:d7:a")[:10]


def d7_suggested_phrases(ch, mode):
    return shuffled(D7_TASKS[ch][mode]["phrases"], f"ch{ch:02d}:d7:{mode}")


def final_part_a_items():
    selected = []
    for ch in range(1, 11):
        selected.extend(shuffled(chapter_items(ch), f"final:a:select:{ch:02d}")[:3])
    return shuffled(selected, "final:a:order")


def final_part_b_items():
    selected = []
    for ch in range(1, 11):
        selected.append(shuffled(chapter_items(ch), f"final:b:select:{ch:02d}")[0])
    return shuffled(selected, "final:b:order")


def extra(item, field, fallback):
    return EXTRAS.get(item["phrase"], {}).get(field, fallback)


def collocations(item):
    return extra(item, "collocations", [item["pattern"]])


def core_en(item):
    return extra(item, "core_en", item["en"])


def core_zh(item):
    return extra(item, "core_zh", item["zh"])


def natural_en(item):
    return extra(item, "natural_en", item["en"])


def natural_zh(item):
    return extra(item, "natural_zh", item["zh"])


def guided_zh(item):
    return extra(item, "guided_zh", item["zh"])


def guided_en(item):
    return extra(item, "guided_en", item["en"])


def d1_review_zh(item):
    return LEGACY_EXTRAS[item["phrase"]]["natural_zh"]


def d1_review_en(item):
    return LEGACY_EXTRAS[item["phrase"]]["natural_en"]


def d0_review_zh(item):
    override = D0_TRANSLATION_OVERRIDES.get(item["phrase"])
    if override:
        return override[0]
    return LEGACY_EXTRAS[item["phrase"]]["guided_zh"]


def d0_review_en(item):
    override = D0_TRANSLATION_OVERRIDES.get(item["phrase"])
    if override:
        return override[1]
    return LEGACY_EXTRAS[item["phrase"]]["guided_en"]


def d3_review_zh(item):
    return D3_TRANSLATIONS[item["phrase"]][0]


def d3_review_en(item):
    return D3_TRANSLATIONS[item["phrase"]][1]


def final_translation_zh(item):
    return FINAL_TRANSLATIONS[item["phrase"]][0]


def final_translation_en(item):
    return FINAL_TRANSLATIONS[item["phrase"]][1]


def register_label(item):
    phrase = item["phrase"]
    if phrase in REGISTER_OVERRIDES:
        return REGISTER_OVERRIDES[phrase]
    category = CATEGORY[phrase]
    if category == "口语块":
        return "Spoken; usually informal or conversational."
    if category == "学术写作块":
        return "Academic/formal."
    if category == "写作固定搭配":
        return "Neutral-formal; common in organized writing."
    return "Neutral; usable in speech and writing."


VERB_FORMS = {
    "agree": "agree(?:s|d|ing)?",
    "apply": "appl(?:y|ies|ied|ying)",
    "ask": "ask(?:s|ed|ing)?",
    "believe": "believ(?:e|es|ed|ing)",
    "belong": "belong(?:s|ed|ing)?",
    "care": "car(?:e|es|ed|ing)",
    "complain": "complain(?:s|ed|ing)?",
    "concentrate": "concentrat(?:e|es|ed|ing)",
    "consist": "consist(?:s|ed|ing)?",
    "deal": "(?:deal|deals|dealt|dealing)",
    "depend": "depend(?:s|ed|ing)?",
    "draw": "(?:draw|draws|drew|drawn|drawing)",
    "face": "fac(?:e|es|ed|ing)",
    "focus": "focus(?:es|ed|ing)?",
    "give": "(?:give|gives|gave|given|giving)",
    "have": "(?:have|has|had|having)",
    "look": "look(?:s|ed|ing)?",
    "make": "(?:make|makes|made|making)",
    "meet": "(?:meet|meets|met|meeting)",
    "pay": "(?:pay|pays|paid|paying)",
    "play": "play(?:s|ed|ing)?",
    "provide": "provid(?:e|es|ed|ing)",
    "raise": "rais(?:e|es|ed|ing)",
    "reach": "reach(?:es|ed|ing)?",
    "refer": "refer(?:s|red|ring)?",
    "rely": "(?:rely|relies|relied|relying)",
    "respond": "respond(?:s|ed|ing)?",
    "result": "result(?:s|ed|ing)?",
    "set": "(?:set|sets|setting)",
    "solve": "solv(?:e|es|ed|ing)",
    "suffer": "suffer(?:s|ed|ing)?",
    "take": "(?:take|takes|took|taken|taking)",
    "talk": "talk(?:s|ed|ing)?",
    "think": "(?:think|thinks|thought|thinking)",
    "wait": "wait(?:s|ed|ing)?",
}


CHUNK_MATCH_OVERRIDES = {
    "pay attention": r"\b(?:pay|pays|paid|paying)(?:\s+\w+){0,2}\s+attention\b",
    "solve a problem": r"\bsolv(?:e|es|ed|ing)\s+(?:a|the|this|that|\w+'s)\s+(?:\w+\s+){0,2}problem\b",
    "face a challenge": r"\bfac(?:e|es|ed|ing)\s+(?:a|the)\s+(?:\w+\s+){0,2}challenge\b",
    "take action": r"\b(?:take|takes|took|taken|taking)(?:\s+\w+){0,2}\s+action\b",
    "meet a requirement": r"\b(?:meet|meets|met|meeting)\s+(?:a|the|this|that|[\w'-]+)\s+(?:[\w'-]+\s+){0,3}requirement\b",
    "give a presentation": r"\b(?:give|gives|gave|given|giving)\s+(?:a|the)\s+(?:[\w'-]+\s+){0,2}presentation\b",
    "play a role": r"\bplay(?:s|ed|ing)?\s+(?:a|an|the)\s+(?:[\w'-]+\s+){0,2}role\b",
    "rely on": r"\b(?:rely|relies|relied|relying)(?:\s+\w+){0,3}\s+on\b",
    "take a break": r"\b(?:take|takes|took|taken|taking)(?:\s+[\w-]+){0,2}\s+break\b",
    "strong evidence": r"\bstrong(?:er)?\s+evidence\b",
    "serious issue": r"\bserious(?:\s+\w+){0,2}\s+issue\b",
    "effect on": r"\beffect(?:\s+of(?:\s+\w+){1,5})?\s+on\b",
    "impact on": r"\b(?:impact(?:\s+of(?:\s+\w+){1,5})?\s+on|impact\b.{1,60}\bhave\s+on)\b",
    "relationship between": r"\b(?:the|a)\s+(?:\w+\s+){0,2}relationship\s+between\b",
    "the relationship between": r"\b(?:the|a)\s+(?:\w+\s+){0,2}relationship\s+between\b",
    "the difference between": r"\b(?:the|a|an)\s+(?:\w+\s+){0,2}difference\s+between\b",
    "available to": r"\bavailable(?:\s+\w+){0,2}\s+to\b",
    "the results show that": r"\b(?:the|trial|survey|pilot)\s+results\s+show\s+that\b",
    "the findings suggest that": r"\b(?:the|these|interview|survey)\s+findings\s+suggest\s+that\b",
    "this can be explained by": r"\bcan\s+be\s+explained\s+by\b",
    "this is supported by": r"\bis\s+supported\s+by\b",
    "this is consistent with": r"\bis\s+consistent\s+with\b",
    "this suggests that": r"\bsuggests\s+that\b",
    "this indicates that": r"\bindicate(?:s)?\s+that\b",
    "this implies that": r"\bimplies\s+that\b",
    "this demonstrates that": r"\bdemonstrates\s+that\b",
    "this has implications for": r"\bhas(?:\s+important|\s+practical)?\s+implications\s+for\b",
    "this highlights the importance of": r"\bhighlights\s+the\s+importance\s+of\b",
    "this raises the question of": r"\braise(?:s)?\s+the\s+question\s+of\b",
    "this is due to": r"\b(?:is|may\s+be)(?:\s+mainly|\s+partly)?\s+due\s+to\b",
    "this is likely to": r"\bis\s+likely\s+to\b",
    "this may lead to": r"\bmay\s+lead\s+to\b",
    "it should be noted that": r"\bit\s+should(?:\s+also)?\s+be\s+noted\s+that\b",
}


def chunk_pattern(phrase):
    if phrase in CHUNK_MATCH_OVERRIDES:
        return CHUNK_MATCH_OVERRIDES[phrase]
    if phrase in CLOZE_PATTERNS:
        return CLOZE_PATTERNS[phrase]
    first, separator, rest = phrase.partition(" ")
    if separator and first.lower() in VERB_FORMS:
        return rf"\b{VERB_FORMS[first.lower()]}\s+{re.escape(rest)}\b"
    return re.escape(phrase)


def contains_chunk(text, phrase):
    return re.search(chunk_pattern(phrase), text, flags=re.IGNORECASE) is not None


def highlight_chunks(text, phrases):
    result = text
    for phrase in sorted(phrases, key=len, reverse=True):
        result = re.sub(
            chunk_pattern(phrase),
            lambda match: f"**{match.group(0)}**",
            result,
            count=1,
            flags=re.IGNORECASE,
        )
    return result


def md_list(items):
    return "\n".join(f"- `{item}`" for item in items)


def md_text_list(items):
    return "\n".join(f"- {item}" for item in items)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def no_new_file(day, filename):
    return (
        f"# ch{day:02d} {filename}\n\n"
        "今天没有新内容。直接做 `06-review.md`，最后用 `99-answer-key.md` 核对。\n"
    )


def render_new_list(day):
    if day > 10:
        return no_new_file(day, "00-new-list")
    lines = [
        f"# ch{day:02d} New List - {chapter_title(day)}",
        "",
        "Use this file only for preview. Do not treat it as the main exercise.",
        "",
        "| No. | Chunk | 中文 | Main pattern |",
        "| --- | --- | --- | --- |",
    ]
    for i, item in enumerate(chapter_items(day), 1):
        lines.append(f"| {i} | `{item['phrase']}` | {item['cn']} | {item['pattern']} |")
    if day == 7:
        lines.append("\nNote: the original list has `take advantage`; in real use, train it as `take advantage of`.")
    return "\n".join(lines)


def render_examples(day):
    if day > 10:
        return no_new_file(day, "01-examples")
    lines = [
        f"# ch{day:02d} Examples - {chapter_title(day)}",
        "",
        "Read each example aloud. Then change one noun or verb phrase and say the sentence again.",
        "",
    ]
    for i, item in enumerate(chapter_items(day), 1):
        lines.extend([
            f"## {i}. {item['phrase']}",
            "",
            f"**Meaning:** {item['cn']}",
            "",
            f"**Pattern:** `{item['pattern']}`",
            "",
            f"**Register:** {register_label(item)}",
            "",
            "**Useful collocations**",
            "",
            md_list(collocations(item)),
            "",
            "**Core example**",
            "",
            core_en(item),
            "",
            f"中文：{core_zh(item)}",
            "",
            "**Natural example**",
            "",
            natural_en(item),
            "",
            f"中文：{natural_zh(item)}",
            "",
        ])
        if item["phrase"] in USAGE_NOTES:
            lines.extend([
                "**Usage note**",
                "",
                USAGE_NOTES[item["phrase"]],
                "",
            ])
    contrasts = CHAPTER_CONTRASTS.get(day, [])
    if contrasts:
        lines.extend([
            "## Contrast notes",
            "",
            md_text_list(contrasts),
            "",
        ])
    return "\n".join(lines)


def render_guided_cn_en(day):
    if day > 10:
        return no_new_file(day, "02-guided-cn-en")
    items = guided_cn_en_items(day)
    lines = [
        f"# ch{day:02d} Guided CN-EN - {chapter_title(day)}",
        "",
        "Translate the meaning, not the Chinese wording. You are told which chunk to use, so the goal is accurate, natural English.",
        "",
    ]
    for i, item in enumerate(items, 1):
        lines.extend([
            f"{i}. Use `{item['phrase']}`.",
            f"   - 中文: {guided_zh(item)}",
            "   - English:",
            "",
        ])
    return "\n".join(lines)


def render_guided_qa(day):
    if day > 10:
        return no_new_file(day, "03-guided-qa")
    lines = [
        f"# ch{day:02d} Guided QA - {chapter_title(day)}",
        "",
        "Answer each question in 2-4 sentences. Use every required chunk.",
        "",
    ]
    for i, task in enumerate(qa_tasks(day), 1):
        lines.extend([
            f"## Task {i}",
            f"Question: {task['question']}",
            "",
            "Required chunks:",
            md_list(task["phrases"]),
            "",
            "Your answer:",
            "",
            "",
        ])
    return "\n".join(lines)


def render_recall(day):
    if day > 10:
        return no_new_file(day, "04-end-of-day-recall")
    lines = [
        f"# ch{day:02d} End-of-Day Recall - {chapter_title(day)}",
        "",
        "Do this several hours after the main lesson. Do not look at `00-new-list.md` or `01-examples.md`.",
        "",
        "## Part A - Chinese cue to English chunk",
        "",
    ]
    for i, item in enumerate(recall_part_a_items(day), 1):
        lines.append(f"{i}. {recall_cue(item)}:")
    lines.extend(["", "## Part B - Complete the sentence", ""])
    for i, item in enumerate(recall_part_b_items(day), 1):
        lines.append(f"{i}. {blank_phrase(core_en(item), item['phrase'])}")
    lines.extend(["", "## Part C - Translate without chunk hints", ""])
    for i, item in enumerate(recall_part_c_items(day), 1):
        lines.append(f"{i}. {d0_review_zh(item)}")
    return "\n".join(lines)


def render_output(day):
    if day > 10:
        return no_new_file(day, "05-speaking-writing-output")
    topic = V2_OUTPUT_TASKS[day]["topic"]
    speaking = output_task(day, "speaking")
    writing = output_task(day, "writing")
    lines = [
        f"# ch{day:02d} Speaking and Writing Output - {chapter_title(day)}",
        "",
        "Speaking and writing use different chunks because they train different registers and decisions.",
        "",
        "## Speaking",
        f"Topic: {topic}.",
        f"Situation: {speaking['situation']}",
        "",
        "Rules:",
        "- Give a first take of 45-60 seconds from 3 keywords, not a script.",
        "- Listen once and note one wording or fluency problem.",
        "- Give a second take without restarting for small mistakes.",
        "- Use every required chunk naturally.",
        "",
        "Required chunks:",
        md_list(speaking["phrases"]),
        "",
        "## Writing",
        f"Situation: {writing['situation']}",
        "",
        "Rules:",
        "- Write 80-120 words for the stated audience and purpose.",
        "- Use every required chunk naturally.",
        "- Mark the chunks, then revise one sentence for clarity or register.",
        "",
        "Required chunks:",
        md_list(writing["phrases"]),
    ]
    return "\n".join(lines)


def render_d1_review(ch):
    lines = [
        f"## D1 Review - ch{ch:02d} {chapter_title(ch)}",
        "",
        "### Part A - Chinese cue to English chunk",
        "",
    ]
    for i, item in enumerate(d1_part_a_items(ch), 1):
        lines.append(f"{i}. {recall_cue(item)}:")
    lines.extend(["", "### Part B - Quick translation with no chunk hint", ""])
    for i, item in enumerate(d1_part_b_items(ch), 1):
        lines.append(f"{i}. {d1_review_zh(item)}")
    return "\n".join(lines)


def render_d3_review(ch):
    phrases = d3_part_b_phrases(ch)
    task = D3_TASKS[ch]
    lines = [
        f"## D3 Review - ch{ch:02d} {chapter_title(ch)}",
        "",
        "### Part A - Mixed translation, no chunk hint",
        "",
        "Translate the meaning naturally. Do not try to remember the original English sentence.",
        "",
    ]
    for i, item in enumerate(d3_part_a_items(ch), 1):
        lines.append(f"{i}. {d3_review_zh(item)}")
    lines.extend([
        "",
        "### Part B - Timed synthesis",
        "",
        f"Question: {task['question']}",
        "",
        "Rules:",
        "- Write 2-4 connected sentences.",
        "- Use every required chunk once.",
        "- Do not write three separate definitions.",
        "",
        "Required chunks:",
        md_list(phrases),
        "",
        "Your answer:",
        "",
    ])
    return "\n".join(lines)


def render_d7_review(ch):
    writing = D7_TASKS[ch]["writing"]
    speaking = D7_TASKS[ch]["speaking"]
    lines = [
        f"## D7 Review - ch{ch:02d} {chapter_title(ch)}",
        "",
        "### Part A - Fast recall",
        "",
        "Write the English chunk. Spend no more than 5 minutes.",
        "",
    ]
    for i, item in enumerate(d7_part_a_items(ch), 1):
        lines.append(f"{i}. {recall_cue(item)}:")
    writing_phrases = d7_suggested_phrases(ch, "writing")
    speaking_phrases = d7_suggested_phrases(ch, "speaking")
    lines.extend([
        "",
        "### Part B - Writing output",
        f"Situation: {writing['situation']}",
        "",
        "Rules:",
        "- Use every required chunk.",
        "- Connect the chunks naturally; do not list separate sentences.",
        "- Mark the chunks and revise one sentence after checking the model.",
        "",
        "Required chunks:",
        md_list(writing_phrases),
        "",
        "### Part C - Speaking output",
        f"Situation: {speaking['situation']}",
        "",
        "Rules:",
        "- Speak for about 60 seconds.",
        "- Prepare only 3 keywords, not a full script.",
        "- Use every required chunk.",
        "- If you pause, continue naturally instead of restarting.",
        "",
        "Required chunks:",
        md_list(speaking_phrases),
    ])
    return "\n".join(lines)


def render_final_review():
    writing = FINAL_TASK["writing"]
    speaking = FINAL_TASK["speaking"]
    lines = [
        "## Final Mixed Test",
        "",
        "### Part A - Phrase recall",
        "",
        "Write the English chunk.",
        "",
    ]
    for i, item in enumerate(final_part_a_items(), 1):
        lines.append(f"{i}. {recall_cue(item)}:")
    lines.extend([
        "",
        "### Part B - Translation",
        "",
        "Translate without chunk hints.",
        "",
    ])
    for i, item in enumerate(final_part_b_items(), 1):
        lines.append(f"{i}. {final_translation_zh(item)}")
    lines.extend([
        "",
        "### Part C - Final writing",
        "",
        f"Situation: {writing['situation']}",
        "",
        "Rules:",
        md_text_list(writing["rules"]),
        "",
        "### Part D - Final speaking",
        "",
        f"Situation: {speaking['situation']}",
        "",
        "Rules:",
        md_text_list(speaking["rules"]),
        "",
        "### Part E - Error audit",
        "",
        "Choose 5 items you missed in this final test. For each one, write a new sentence that is different from the answer key.",
    ])
    return "\n".join(lines)


def render_review(day):
    sections = [f"# ch{day:02d} Review"]
    review_items = [item for item in SCHEDULE[day] if item[0] != "new"]
    if not review_items:
        sections.append("\nNo old-content review today. Start with the new lesson.")
        return "\n\n".join(sections)
    sections.append("\nDo this before today's new lesson when possible.")
    for kind, ch in review_items:
        if kind == "D1":
            sections.append(render_d1_review(ch))
        elif kind == "D3":
            sections.append(render_d3_review(ch))
        elif kind == "D7":
            sections.append(render_d7_review(ch))
        elif kind == "final":
            sections.append(render_final_review())
    return "\n\n".join(sections)


def render_answer_key(day):
    lines = [f"# ch{day:02d} Answer Key", ""]
    if day <= 10:
        lines.extend([
            "## 02-guided-cn-en",
            "",
            "These are model answers, not the only possible translations.",
            "",
        ])
        for i, item in enumerate(guided_cn_en_items(day), 1):
            lines.append(f"{i}. {highlight_chunks(guided_en(item), [item['phrase']])}")
        lines.extend(["", "## 03-guided-qa", ""])
        for i, task in enumerate(qa_tasks(day), 1):
            lines.extend([
                f"### Task {i}",
                "",
                "**Model answer**",
                "",
                highlight_chunks(task["model"], task["phrases"]),
                "",
                "**Check**",
                "",
                f"- Directly answers: {task['question']}",
                f"- Uses all required chunks: {', '.join(task['phrases'])}.",
                "- Connects the ideas instead of giving three separate definitions.",
                "",
            ])
        lines.extend(["## 04-end-of-day-recall", "", "### Part A", ""])
        for i, item in enumerate(recall_part_a_items(day), 1):
            lines.append(f"{i}. {item['phrase']}")
        lines.extend(["", "### Part B", ""])
        for i, item in enumerate(recall_part_b_items(day), 1):
            lines.append(f"{i}. {highlight_chunks(core_en(item), [item['phrase']])}")
        lines.extend(["", "### Part C", ""])
        for i, item in enumerate(recall_part_c_items(day), 1):
            lines.append(f"{i}. {highlight_chunks(d0_review_en(item), [item['phrase']])}")
        lines.extend([
            "",
            "## 05-speaking-writing-output",
            "",
            "### Speaking model",
            "",
            highlight_chunks(
                V2_OUTPUT_TASKS[day]["speaking"]["model"],
                V2_OUTPUT_TASKS[day]["speaking"]["phrases"],
            ),
            "",
            "### Writing model",
            "",
            highlight_chunks(
                V2_OUTPUT_TASKS[day]["writing"]["model"],
                V2_OUTPUT_TASKS[day]["writing"]["phrases"],
            ),
            "",
            "### Self-check",
            "",
            "- The answer fits the stated audience, purpose, and register.",
            "- Every required chunk is grammatical and contributes real meaning.",
            "- The speaking second take improves one problem without becoming a memorized script.",
            "- The writing revision improves clarity rather than merely adding another chunk.",
            "",
        ])
    review_items = [item for item in SCHEDULE[day] if item[0] != "new"]
    if review_items:
        lines.extend(["## 06-review", ""])
        for kind, ch in review_items:
            if kind == "D1":
                lines.extend([f"### D1 ch{ch:02d} Part A", ""])
                for i, item in enumerate(d1_part_a_items(ch), 1):
                    lines.append(f"{i}. {item['phrase']}")
                lines.extend(["", f"### D1 ch{ch:02d} Part B", ""])
                for i, item in enumerate(d1_part_b_items(ch), 1):
                    lines.append(f"{i}. {highlight_chunks(d1_review_en(item), [item['phrase']])}")
                lines.append("")
            elif kind == "D3":
                phrases = d3_part_b_phrases(ch)
                task = D3_TASKS[ch]
                lines.extend([f"### D3 ch{ch:02d} Part A", ""])
                for i, item in enumerate(d3_part_a_items(ch), 1):
                    lines.append(f"{i}. {highlight_chunks(d3_review_en(item), [item['phrase']])}")
                lines.extend([
                    "",
                    f"### D3 ch{ch:02d} Part B",
                    "",
                    "**Model answer**",
                    "",
                    highlight_chunks(task["model"], phrases),
                    "",
                    "**Check**",
                    "",
                    f"- Directly answers: {task['question']}",
                    f"- Uses all required chunks: {', '.join(phrases)}.",
                    "- Forms one short argument rather than three definitions.",
                    "",
                ])
            elif kind == "D7":
                writing = D7_TASKS[ch]["writing"]
                speaking = D7_TASKS[ch]["speaking"]
                lines.extend([f"### D7 ch{ch:02d} Part A", ""])
                for i, item in enumerate(d7_part_a_items(ch), 1):
                    lines.append(f"{i}. {item['phrase']}")
                lines.extend([
                    "",
                    f"### D7 ch{ch:02d} Part B - Writing model",
                    "",
                    highlight_chunks(writing["model"], writing["phrases"]),
                    "",
                    f"### D7 ch{ch:02d} Part C - Speaking model",
                    "",
                    highlight_chunks(speaking["model"], speaking["phrases"]),
                    "",
                    "**Check**",
                    "",
                    "- Both answers fit their different situations and registers.",
                    "- Every required chunk contributes to a connected answer.",
                    "- The spoken answer is delivered from keywords rather than read from the model.",
                    "",
                ])
            elif kind == "final":
                lines.extend(["### Final Part A", ""])
                for i, item in enumerate(final_part_a_items(), 1):
                    lines.append(f"{i}. {item['phrase']}")
                lines.extend(["", "### Final Part B", ""])
                for i, item in enumerate(final_part_b_items(), 1):
                    lines.append(f"{i}. {highlight_chunks(final_translation_en(item), [item['phrase']])}")
                lines.extend([
                    "",
                    "### Final Part C - Writing model",
                    "",
                    FINAL_TASK["writing"]["model"],
                    "",
                    "### Final Part D - Speaking model",
                    "",
                    FINAL_TASK["speaking"]["model"],
                    "",
                    "### Final Part E - Error audit check",
                    "",
                    "- Error audit includes 5 missed items with new original sentences.",
                    "- Each new sentence uses a different context from the test and model answer.",
                    "",
                ])
    return "\n".join(lines)


def render_readme():
    lines = [
        "# 17-Day Chunk Practice",
        "",
        "This set trains the 200 chunks through four active recalls: D0, D1, D3, and D7.",
        "",
        "Daily order:",
        "",
        "1. Do `06-review.md` first if it exists.",
        "2. Preview `00-new-list.md`.",
        "3. Read aloud from `01-examples.md`.",
        "4. Do `02-guided-cn-en.md` with the required chunk given.",
        "5. Do `03-guided-qa.md` with required chunks.",
        "6. Do `05-speaking-writing-output.md` for connected output.",
        "7. Several hours later, do `04-end-of-day-recall.md` without looking.",
        "8. Check `99-answer-key.md` and copy mistakes into `wrong-list.md`.",
        "",
        "File roles:",
        "",
        "- `01-examples.md`: core frame, natural example, register, collocations, and selected usage warnings.",
        "- `02-guided-cn-en.md`: a fresh context with the required chunk given.",
        "- `03-guided-qa.md`: scenario answers; 12 different chunks enter open production.",
        "- `04-end-of-day-recall.md`: phrase recall, cloze, and a new D0 transfer sentence without hints.",
        "- `05-speaking-writing-output.md`: separate speaking and writing contexts with different chunk sets.",
        "- `06-review.md`: D1 transfer, D3 synthesis, and D7 writing/speaking transfer.",
        "- `99-answer-key.md`: model answers with target chunks marked; open it only after attempting the work.",
        "",
        "Ordering:",
        "",
        "- `00-new-list.md` and `01-examples.md` keep the chapter learning order.",
        "- Exercise and review files use stable shuffled order, so answer keys still match after regeneration.",
        "",
        "Quality status:",
        "",
        "- Natural examples, D0 prompts, D1 prompts, and D3 prompts use independent contexts.",
        "- Every one of the 200 chunks is explicitly assigned to guided QA, speaking, or writing.",
        "- Speaking and writing use different required chunks and register-appropriate situations.",
        "- QA, connected output, D3, D7, and final tasks include model answers and self-check criteria.",
        "- The generator rejects duplicate prompts, near-duplicate contexts, missing target chunks, incomplete productive coverage, and model answers outside the required writing length.",
        "",
        "Source files:",
        "",
        "- `curated_extras.py`: original collocations and core examples.",
        "- `v2_content.py`: V2 natural/guided contexts, usage notes, register notes, and targeted core fixes.",
        "- `v2_tasks.py`: D0 guided QA plus separate speaking and writing tasks and models.",
        "- `v2_reviews.py`: independent review translations, D3/D7 tasks, and final transfer test.",
        "- `build_materials.py`: schedule, shuffling, rendering, answer synchronization, and quality gates.",
        "",
        "Regenerate and validate with `python3 build_materials.py`.",
        "",
        "Note: `take advantage` is trained as `take advantage of`, because that is the usable pattern.",
    ]
    return "\n".join(lines)


def render_schedule():
    lines = [
        "# Schedule",
        "",
        "| Day | New content | Review |",
        "| --- | --- | --- |",
    ]
    for day in range(1, 18):
        new = []
        review = []
        for kind, ch in SCHEDULE[day]:
            if kind == "new":
                new.append(f"ch{ch:02d} {chapter_title(ch)}")
            elif kind == "final":
                review.append("final mixed test")
            else:
                review.append(f"{kind} ch{ch:02d}")
        lines.append(f"| ch{day:02d} | {'; '.join(new) if new else 'none'} | {'; '.join(review) if review else 'none'} |")
    return "\n".join(lines)


def validate():
    errors = []
    all_chapter_phrases = [phrase for _, phrases in CHAPTERS for phrase in phrases]
    all_phrase_set = set(all_chapter_phrases)

    missing = sorted(all_phrase_set - DATA.keys())
    if missing:
        errors.append(f"Missing base entries: {missing}")
    if len(all_chapter_phrases) != 200:
        errors.append(f"Expected 200 chapter phrases, got {len(all_chapter_phrases)}")
    duplicates = sorted({p for p in all_chapter_phrases if all_chapter_phrases.count(p) > 1})
    if duplicates:
        errors.append(f"Duplicate chapter phrases: {duplicates}")

    missing_v2 = sorted(all_phrase_set - V2_EXTRAS.keys())
    extra_v2 = sorted(V2_EXTRAS.keys() - all_phrase_set)
    if missing_v2 or extra_v2:
        errors.append(f"V2 content mismatch; missing={missing_v2}, extra={extra_v2}")

    required_fields = {"natural_en", "natural_zh", "guided_zh", "guided_en"}
    for phrase, details in V2_EXTRAS.items():
        absent = required_fields - details.keys()
        if absent:
            errors.append(f"{phrase}: missing V2 fields {sorted(absent)}")

    seen_prompts = {}
    meta_words = (
        "study", "learn", "english", "chunk", "phrase", "review", "recall",
        "practice", "exercise", "writing", "speaking", "output",
    )
    meta_natural_examples = 0

    for ch in range(1, 11):
        chapter = chapter_items(ch)
        chapter_phrases = {item["phrase"] for item in chapter}

        qa_phrases = [phrase for task in V2_QA_TASKS[ch] for phrase in task["phrases"]]
        speaking_phrases = V2_OUTPUT_TASKS[ch]["speaking"]["phrases"]
        writing_phrases = V2_OUTPUT_TASKS[ch]["writing"]["phrases"]
        productive = qa_phrases + speaking_phrases + writing_phrases
        if len(qa_phrases) != 12 or len(set(qa_phrases)) != 12:
            errors.append(f"ch{ch:02d}: guided QA must cover 12 unique chunks")
        if len(speaking_phrases) != 4 or len(writing_phrases) != 4:
            errors.append(f"ch{ch:02d}: speaking and writing must each use 4 chunks")
        if len(productive) != len(set(productive)):
            errors.append(f"ch{ch:02d}: productive chunk lists overlap")
        if set(productive) != chapter_phrases:
            errors.append(f"ch{ch:02d}: productive coverage is not 20/20")

        for item in chapter:
            phrase = item["phrase"]
            if any(word in natural_en(item).lower() for word in meta_words):
                meta_natural_examples += 1
            stages = [
                ("core", core_en(item), core_zh(item)),
                ("natural", natural_en(item), natural_zh(item)),
                ("guided", guided_en(item), guided_zh(item)),
            ]
            if item in recall_part_c_items(ch):
                stages.append(("d0", d0_review_en(item), d0_review_zh(item)))
            if item in d1_part_b_items(ch):
                stages.append(("d1", d1_review_en(item), d1_review_zh(item)))
            if item in d3_part_a_items(ch):
                stages.append(("d3", d3_review_en(item), d3_review_zh(item)))

            for stage, english, chinese in stages:
                if not contains_chunk(english, phrase):
                    errors.append(f"ch{ch:02d} {phrase}: target missing from {stage} answer")
                previous = seen_prompts.get(chinese)
                if previous:
                    errors.append(
                        f"Duplicate Chinese prompt for {previous} and ch{ch:02d} {phrase} {stage}"
                    )
                seen_prompts[chinese] = f"ch{ch:02d} {phrase} {stage}"

            for index, (stage_a, english_a, _zh_a) in enumerate(stages):
                for stage_b, english_b, _zh_b in stages[index + 1:]:
                    context_a = re.sub(chunk_pattern(phrase), "", english_a, flags=re.IGNORECASE)
                    context_b = re.sub(chunk_pattern(phrase), "", english_b, flags=re.IGNORECASE)
                    similarity = SequenceMatcher(
                        None, context_a.lower(), context_b.lower()
                    ).ratio()
                    if similarity >= 0.70:
                        errors.append(
                            f"ch{ch:02d} {phrase}: {stage_a}/{stage_b} contexts too similar ({similarity:.2f})"
                        )

        for task in V2_QA_TASKS[ch]:
            for phrase in task["phrases"]:
                if phrase not in chapter_phrases:
                    errors.append(f"ch{ch:02d}: QA uses out-of-chapter chunk {phrase}")
                if not contains_chunk(task["model"], phrase):
                    errors.append(f"ch{ch:02d}: QA model misses {phrase}")

        for mode in ("speaking", "writing"):
            task = V2_OUTPUT_TASKS[ch][mode]
            for phrase in task["phrases"]:
                if not contains_chunk(task["model"], phrase):
                    errors.append(f"ch{ch:02d}: {mode} model misses {phrase}")

        writing_words = len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?::\d+)?", V2_OUTPUT_TASKS[ch]["writing"]["model"]))
        if not 80 <= writing_words <= 120:
            errors.append(f"ch{ch:02d}: D0 writing model has {writing_words} words")

        d3_task = D3_TASKS[ch]
        for phrase in d3_task["phrases"]:
            if not contains_chunk(d3_task["model"], phrase):
                errors.append(f"ch{ch:02d}: D3 model misses {phrase}")
        for item in d3_part_a_items(ch):
            if item["phrase"] not in D3_TRANSLATIONS:
                errors.append(f"ch{ch:02d}: missing D3 translation for {item['phrase']}")

        for mode in ("writing", "speaking"):
            task = D7_TASKS[ch][mode]
            for phrase in task["phrases"]:
                if phrase not in chapter_phrases:
                    errors.append(f"ch{ch:02d}: D7 {mode} uses out-of-chapter chunk {phrase}")
                if not contains_chunk(task["model"], phrase):
                    errors.append(f"ch{ch:02d}: D7 {mode} model misses {phrase}")
        d7_writing_words = len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?::\d+)?", D7_TASKS[ch]["writing"]["model"]))
        if not 100 <= d7_writing_words <= 140:
            errors.append(f"ch{ch:02d}: D7 writing model has {d7_writing_words} words")

    if meta_natural_examples > 40:
        errors.append(
            f"Natural examples are too concentrated on language study ({meta_natural_examples}/200)"
        )

    expected_d3 = {
        item["phrase"] for ch in range(1, 11) for item in d3_part_a_items(ch)
    }
    if set(D3_TRANSLATIONS) != expected_d3:
        errors.append("D3 translation pool does not match the scheduled 100 items")

    expected_d0 = {
        item["phrase"] for ch in range(1, 11) for item in recall_part_c_items(ch)
    }
    if not set(D0_TRANSLATION_OVERRIDES) <= expected_d0:
        errors.append("D0 override pool contains an unscheduled item")

    expected_final = {item["phrase"] for item in final_part_b_items()}
    if set(FINAL_TRANSLATIONS) != expected_final:
        errors.append("Final translation pool does not match the selected 10 items")
    for item in final_part_b_items():
        if not contains_chunk(final_translation_en(item), item["phrase"]):
            errors.append(f"Final translation misses {item['phrase']}")

    final_writing_words = len(re.findall(
        r"[A-Za-z]+(?:'[A-Za-z]+)?|\d+(?::\d+)?", FINAL_TASK["writing"]["model"]
    ))
    if not 160 <= final_writing_words <= 200:
        errors.append(f"Final writing model has {final_writing_words} words")

    ch10_spoken = set(V2_OUTPUT_TASKS[10]["speaking"]["phrases"])
    ch10_written = set(V2_OUTPUT_TASKS[10]["writing"]["phrases"])
    if ch10_spoken & ch10_written:
        errors.append("ch10 speaking and writing registers overlap")

    if errors:
        raise SystemExit("Quality validation failed:\n- " + "\n- ".join(errors))

    print(
        "Quality validation passed: 200/200 curated, 200/200 productive coverage, "
        f"{meta_natural_examples}/200 meta-learning natural examples."
    )


def main():
    validate()
    write(ROOT / "README.md", render_readme())
    write(ROOT / "schedule.md", render_schedule())
    write(ROOT / "wrong-list.md", "# Wrong List\n\nCopy missed chunks here after each day.\n\n| Date | Source | Chinese cue | Your answer | Correct answer | New sentence |\n| --- | --- | --- | --- | --- | --- |\n")
    write(ROOT / "progress-tracker.md", "# Progress Tracker\n\n| Day | Review done | New lesson done | End recall done | Speaking done | Writing done | Notes |\n| --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(f"| ch{i:02d} |  |  |  |  |  |  |" for i in range(1, 18)))
    for day in range(1, 18):
        ch_dir = ROOT / f"ch{day:02d}"
        write(ch_dir / "00-new-list.md", render_new_list(day))
        write(ch_dir / "01-examples.md", render_examples(day))
        write(ch_dir / "02-guided-cn-en.md", render_guided_cn_en(day))
        write(ch_dir / "03-guided-qa.md", render_guided_qa(day))
        write(ch_dir / "04-end-of-day-recall.md", render_recall(day))
        write(ch_dir / "05-speaking-writing-output.md", render_output(day))
        write(ch_dir / "06-review.md", render_review(day))
        write(ch_dir / "99-answer-key.md", render_answer_key(day))


if __name__ == "__main__":
    main()
