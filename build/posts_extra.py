# -*- coding: utf-8 -*-
"""追加文章：第一次接外包谈崩的复盘"""

EXTRA_POSTS = [
    {
        "slug": "first-outsourcing-deal-failed",
        "title": "第一次接外包：我把一单报价 12000 的活谈崩了",
        "date": "2026-12-11",
        "tags": ["复盘", "外包", "沟通"],
        "summary": "客户从问需求到问配置、问合规，聊了三天，最后一句「你没时间就算了」。这不是技术问题，是我在报价时说错了三句话。",
        "body": """
<p>这周接了一个私活：客户做 AI 语音打印机，单卡 4090 跑 FLUX，用户一多就排队，想做一个「语义缓存」——同样的意思只生成一次，后面直接返回旧图。</p>

<p>需求聊得很细，架构图、容量估算、延迟预算我都给了，报价也报了。最后他说：<strong>「你没时间就算了，谢谢。」</strong></p>

<p>这篇文章不复盘技术，只复盘我是怎么把单谈崩的。</p>

<h2>一、我做了什么</h2>
<ul>
  <li>梳理需求：ASR → 翻译 → 文生图 → 语义缓存，拆成 A（检索服务）和 B（部署联调）两档</li>
  <li>给了架构图：embedding 模型、向量库、阈值判断、任务队列、对象存储</li>
  <li>给了容量估算：bge-small int8 在 CPU 上约 300 QPS，4090 只能串行，一张图 5~15 秒</li>
  <li>给了延迟预算：命中 2~3 秒，未命中 10~20 秒</li>
  <li>列了交付物、验收标准、不含项、付款方式（3-4-3）</li>
</ul>

<p>从准备角度看，我觉得已经够专业了。问题出在报价那一段。</p>

<h2>二、崩在哪：三句「想显得实在」的话</h2>

<h3>第一句：说「三个人参与开发」</h3>
<p>我的想法是：12000 是三个人分的，每人不多，想证明价格不贵。</p>
<p>客户的读法完全不同：<strong>三个人 = 成本高 = 管理复杂 = 不专心。</strong>他直接问：「现在测试就要三个开发？」</p>

<h3>第二句：说「如果全是我一个人做，工期会变长」</h3>
<p>我想表达的是「人多是为了快」，但他听到的是<strong>「风险」</strong>——还没开始就说工期会拖。</p>

<h3>第三句：在报价前把方案全给完了</h3>
<p>两张架构图、一份容量与合规说明、一份延迟预算。这些东西帮他建立了信任，但也让他觉得「事情已经清楚了」，剩下的只是价格问题。</p>

<h2>三、真正的根因</h2>
<ul>
  <li><strong>预算差距</strong>：他说过「找河南当地是为了省费用」，心理价位可能在 3000~5000，而 A+B 报价 12000</li>
  <li><strong>信任不足</strong>：学生团队，本来就需要更多证明；一句「工期变长」就触发了不信任</li>
  <li><strong>我的沟通</strong>：「三个人」是导火索，但不是根因</li>
</ul>

<p>一个真想找你做的人，不会因为一句话就消失，他会砍价、会问「能不能保证工期」。直接说「算了」，说明他在报价前就已经在犹豫。</p>

<h2>四、如果重来，我会怎么做</h2>
<ul>
  <li><strong>报价只说工期和交付物</strong>：「A 档 8000，约 10 个工作日」——人数是内部的事，客户只关心「多少钱、多久、谁负责」</li>
  <li><strong>不主动说工期风险</strong>：客户不需要知道你的排期难处，他需要的是承诺</li>
  <li><strong>先收 30% 再给方案</strong>：方案是交付物的一部分，不该在收钱前全部给完</li>
  <li><strong>把「成本视角」换成「价值视角」</strong>：不说「三个人分不多」，说「这个价格包含 8 项交付物」</li>
  <li><strong>重要话术先给别人看</strong>：报价、拒绝、承诺、解释成本，这四类话发出去之前，先找人过一遍</li>
</ul>

<h2>五、这单没成，我得到了什么</h2>
<ul>
  <li>一套可复用的方案材料：架构图、容量估算、延迟预算，以后接类似项目能直接用</li>
  <li>一次完整的商务流程体验：需求 → 方案 → 报价 → 谈崩</li>
  <li>三条以后不会再犯的错：报价别写人数、别主动说工期变长、别在收钱前把方案给完</li>
</ul>

<h2>六、写在最后</h2>
<p>第一次接单失败很正常，难受的是「明明准备得很充分」。但准备充分和技术能力这次都展示出来了，谈崩的是价格和信任——这两样不完全由我控制。</p>

<p>把它写下来，是为了下次遇到同样的场景时，我能脱口而出：</p>

<blockquote>「这个价格包含这些交付物，工期 15 个工作日，您看哪档合适？」</blockquote>

<p>而不是：「我们三个人分，每人不多。」</p>
""",
    },
]

# 行业热点采集 Agent · 七天连载（7 篇）
EXTRA_POSTS += [
    {
        "slug": "hotspot-agent-1-minimal-loop",
        "title": "行业热点采集 Agent（1/7）：从一句需求到最小闭环",
        "date": "2026-12-18",
        "tags": ["AI Agent", "行业热点", "项目复盘"],
        "summary": "从朋友的真实需求出发，我先没有追求全自动，而是搭了一条可查、可停、可审核的本地闭环：RSS/链接 → 正文 → 清洗草稿 → 人工确认 → Markdown → git → 模拟仓库。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 1 天 / 共 7 篇</p></blockquote>
<h2>起因</h2>
<p>一位做算力基础设施的朋友在研究行业热点采集 Agent。聊下来，我对他每天面对的问题有了一个具体印象：</p>
<ul>
<li>行业信息很多，但真正有用的文章散落在不同来源里；</li>
<li>“把文章抓下来”只是开始，后面还要抽正文、整理摘要和标签、判断是否有价值；</li>
<li>进入知识库之前，最好有人确认；</li>
<li>而公司里的网络边界，又让“抓取”和“入库”不能随便在同一个环境里完成。</li>
</ul>
<p>我没有一上来就去追求“AI 自动运营整个知识库”。我先做了一个很小的本地闭环：</p>
<pre><code>RSS / 链接
  → SQLite
  → HTTP API
  → 抽取文章正文
  → 生成摘要、标签、正文草稿
  → 人确认
  → Markdown 文件
  → 本地 git commit
  → 推送到模拟的 CodeHub 远端
</code></pre>
<p>这个顺序看起来朴素，但它让每一步都留下了可以检查的东西。</p>
<h2>我一步步补了哪些能力</h2>
<p><strong>第 1 步：先让数据有地方放。</strong> 从 RSS 抓资讯，解析标题、链接、来源、时间，存进 SQLite。同一链接重复抓取时，要能认出来，不重复入库。</p>
<p><strong>第 2 步：给数据开一个入口。</strong> 用 Python 的 HTTP 服务提供查询接口，例如 <code>/api/articles</code>。后来做审核页和飞书机器人时，也都复用同一套 API。</p>
<p><strong>第 3 步：把 RSS 摘要升级成真正要看的正文。</strong> 用 trafilatura 从文章网页里抽正文。只有正文才能让后面的清洗有价值，否则就是拿 RSS 的几十字摘要硬凑。</p>
<p><strong>第 4 步：让模型或规则生成结构化草稿。</strong> 一份草稿包括标题、摘要、标签、所属维度和正文，并用一个 <code>draft_hash</code> 绑定“这一版草稿”。没有真实内网模型之前，先用确定性的模拟模型验证格式和流程；接口方式按真实模型准备。</p>
<p><strong>第 5 步：加一道人工审核。</strong> 审核人必须在白名单里。点“确认入库”时还要核对草稿指纹，防止别人确认的其实是一份已经被改过的内容。审核记录会保存谁、什么时候、确认了哪一版。</p>
<p><strong>第 6 步：确认之后才写文件、提交 git。</strong> Markdown 的路径由稳定内容 ID 生成，内容来自确认的草稿。推送前，先把远端设成本地的 CodeHub 模拟仓库，验证 <code>push</code> 和默认分支保护，而不是直接拿正式知识库试手。</p>
<p><strong>第 7 步：做一个模拟飞书审核页。</strong> 网页直接复用草稿、卡片和审核动作，提前把“审核卡片长什么样”“按钮点下去发生什么”想清楚。真实飞书接入后，卡片和按钮的逻辑几乎不用重写。</p>
<h2>这一阶段最大的收获</h2>
<p><strong>最小闭环不等于功能少，而是每一段都能被看见。</strong></p>
<ul>
<li>文章和正文在 SQLite 里能查到；</li>
<li>草稿有稳定的指纹，不是散落的临时文本；</li>
<li>审核动作有记录；</li>
<li>入库会留下 commit；</li>
<li>哪里失败，错误信息会说出来。</li>
</ul>
<p>正是这些看似“跑得慢”的东西，让后面接队列、接飞书、接 Agent 时，不是在一个黑盒里叠黑盒。</p>
<h2>这一阶段没做什么</h2>
<ul>
<li>没接真实内网模型；</li>
<li>没接真实 xGate；</li>
<li>没把权限、审核、失败重试一次做全；</li>
<li>更没做“模型自动决定一切”。</li>
</ul>
<p>这些都不是遗漏，而是留到后面一层一层加。下一篇要讲的就是：为什么到了网络切换那一步，单纯让 Agent 一直等着是行不通的。</p>""",
    },
    {
        "slug": "hotspot-agent-2-plan-b",
        "title": "行业热点采集 Agent（2/7）：为什么最后选了方案 B",
        "date": "2026-12-19",
        "tags": ["方案设计", "任务队列", "AI Agent"],
        "summary": "为什么单机切网时不能让 Agent 一直等？这篇讲方案 A/B/C 的取舍，以及持久化任务队列、独立 worker、故障注入和重试是怎么设计的。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 2 天 / 共 7 篇</p></blockquote>
<h2>背景：一个“整机切网”的难题</h2>
<p>当时我听到的真实约束是：外网环境可以抓文章，内网环境才能用内网模型和提交仓库。如果为了抓一篇文章，让整台机器在 public 和 intranet 之间切来切去，那么正在运行的 Agent 连接本身就可能断掉。</p>
<p>如果 Agent 的任务是“帮我抓一篇文章”，它一入队就返回，自然没事；但我希望把流程换成更可靠的做法：<strong>Agent 只负责创建任务，真正耗时、需要切网的工作交给独立后台进程。</strong></p>
<h2>三个方案</h2>
<ul>
<li><strong>方案 A：给 Agent 留独立的管理通道。</strong> 让管理流量不受切网影响。但这需要额外的管理入口或机器，对只有一台机器、要整机切网的场景不现实。</li>
</ul>
<ul>
<li><strong>方案 B：持久化队列 + 独立 worker。</strong> Agent 把 URL 写进 SQLite 的任务队列，立刻拿到 job_id；worker 独立领取任务，按阶段完成“public 抓正文 → intranet 清洗”。页面关了、Agent 这一轮结束了，任务还在。</li>
</ul>
<ul>
<li><strong>方案 C：不整机切网。</strong> 用双网卡、代理或双 worker 分区处理，这需要 IT 配网络条件，当前没有落地。</li>
</ul>
<p>最后选的是 <strong>方案 B</strong>。</p>
<h2>方案 B 跑起来是什么样</h2>
<pre><code>DSH 行业热点 Agent
  → hotspot_ingest_url
  → POST /api/jobs/ingest
  → ingest_jobs（queued）
  → worker 领取
  → 切到 public（当前为本地模拟）
  → 健康检查
  → 抓取正文
  → 切回 intranet（当前为本地模拟）
  → 健康检查
  → 调用内网模型清洗（当前为“内网模型（模拟）”）
  → ingest_jobs（done）
  → 待审核草稿
  → 人点“确认入库”
  → 本地 commit → push 到 CodeHub 模拟远端
</code></pre>
<p>几个关键设计：</p>
<ul>
<li><code>ingest_jobs</code> 表记录 <code>queued / running / done / failed / uncertain</code>，以及 <code>stage</code>、尝试次数、文章 ID 等；</li>
<li>worker 是独立进程，顺序领取任务；有文件锁，避免同一台机器同时跑两个 worker；</li>
<li>worker 启动时，会把上次中断留下的 <code>running</code> 任务重新放回队列，可以续跑；</li>
<li>同一 URL 还在排队或运行时再次提交，会复用同一个任务；</li>
<li>worker 在切换、抓取、清洗等阶段都有状态记录，页面只需读状态，不用自己执行任务。</li>
</ul>
<h2>我还做了故障注入</h2>
<p>如果只演示“成功路径”，很容易给人一种“流程已经稳了”的错觉。所以我给 worker 加了只在测试中使用的故障参数：</p>
<ul>
<li>模拟切 public 失败；</li>
<li>模拟抓正文失败；</li>
<li>模拟切回 intranet 失败；</li>
<li>模拟内网清洗失败；</li>
<li>模拟每个阶段慢 2 秒，方便在审核页看清中间状态。</li>
</ul>
<p>有的失败会让任务进入 <code>failed</code>，有的会让网络状态进入 <code>uncertain</code>，有的已经保存了正文、只差草稿。重试时要先恢复 profile，再用不带故障参数的 worker 启动，否则重试还会继续失败。</p>
<h2>我一直提醒自己的边界</h2>
<p>方案 B 目前验证的是<strong>状态机、持久化、重试和自动切网的模拟编排</strong>。本地 profile 是 SQLite 里的一个字段，“切网”只是修改它并做健康检查，不是真实 xGate；worker 正常跑过，不代表真实的网络切换和长连接重连都已经验证。</p>
<p>但即使这样，它仍然是这个项目里我最喜欢的一层：把长篇大论交给 Agent，把需要等待和重试的脏活交给 worker。</p>""",
    },
    {
        "slug": "hotspot-agent-3-feishu",
        "title": "行业热点采集 Agent（3/7）：把机器人接进真实飞书",
        "date": "2026-12-20",
        "tags": ["飞书机器人", "权限配置", "踩坑"],
        "summary": "真实飞书企业自建应用：权限、长连接、事件与卡片回调。还记了一次 token 21001 的排查——问题不在代码，而在本地凭据和后台应用不是同一个。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 3 天 / 共 7 篇</p></blockquote>
<p>本地审核页是模拟的。真正让这个项目“活起来”的一步，是把机器人接进飞书测试群。</p>
<h2>要打开哪些开关</h2>
<p>在飞书开放平台创建一个<strong>企业自建应用</strong>，然后：</p>
<ol>
<li>添加“机器人”应用能力；</li>
<li>在“权限管理”里开通：</li>
</ol>
<ul>
<li><code>im:message:send_as_bot</code>：以应用身份发消息；</li>
<li><code>im:message.group_at_msg:readonly</code>：接收群里 @ 机器人的消息；</li>
<li><code>im:message.p2p_msg:readonly</code>：读取用户发给机器人的单聊消息；</li>
</ul>
<ol>
<li>在“事件与回调”里：</li>
</ol>
<ul>
<li>事件订阅添加 <code>im.message.receive_v1</code>；</li>
<li>回调添加“卡片回传交互” <code>card.action.trigger</code>；</li>
<li>订阅方式选“使用长连接接收事件/回调”；</li>
</ul>
<ol>
<li>创建版本并发布，确认应用状态是“已启用”或“已上线”；</li>
<li>在凭证页把 App ID 和应用密钥写进本地的 <code>.env</code>。<strong>应用密钥不要发到聊天里。</strong></li>
</ol>
<p>长连接的好处是不需要公网回调地址：本机的 <code>app.feishu_bot</code> 进程连上飞书，就能收消息和卡片回调。</p>
<h2>第一个大坑：21001</h2>
<p>配置看上去都已完成，但拿飞书 <code>tenant_access_token</code> 时一直返回：</p>
<pre><code>code: 21001
msg: Access denied due to platform policy.
</code></pre>
<p>我一度以为是租户被平台限制了。后来检查发现：浏览器里登录的应用，和本地 <code>.env</code> 里保存的 App ID <strong>不是同一个</strong>。凭据不匹配，是很容易出现的低级错误。</p>
<p>排查时不去看、也不打印密钥，只核对几个安全信息：</p>
<ul>
<li>本地 App ID 的尾号；</li>
<li><code>.env</code> 的最近修改时间；</li>
<li>当前开发者后台地址里的 App ID；</li>
<li>用当前 <code>.env</code> 重新调用一次 token 接口。</li>
</ul>
<p>换成当前测试应用的凭据后，返回 <code>code=0</code>，说明 token 终于通了。然后启动：</p>
<pre><code>.\.venv\Scripts\python.exe -m app.feishu_bot
</code></pre>
<p>日志里出现 <code>connected to wss://...</code>，机器人上线。</p>
<h2>第一条真实消息</h2>
<p>启动后，我给自己创建的测试群加上机器人，在群里 @ 它。控制台打印出类似：</p>
<pre><code>[feishu] 收到消息 event=... chat=oc_... user=ou_...: @_user_1 你好
</code></pre>
<p>这说明长连接真的收到了事件。程序按 <code>event_id</code> 做幂等，收到消息后调用业务层回复，再把审核卡片发出来。</p>
<p>刚接通时，它只会用固定规则回话：没链接就回复“请在消息里带上一个文章链接”；有链接就走采集、发审核卡片。后来我才把它接入 DSH Agent，让聊天气质从“规则提示”变成“模型回复”。</p>
<h2>审核人 open_id 与 chat_id</h2>
<p>从日志里拿到 <code>chat</code> 和 <code>user</code> 后：</p>
<ul>
<li><code>chat</code> 是发起会话的 ID；</li>
<li><code>user</code> 是发消息人的 open_id。</li>
</ul>
<p>我把审核人的 open_id 写进 <code>config/reviewers.json</code> 的 <code>feishu_open_ids</code>，以及 <code>.env</code> 的审核白名单。这样就算群里有人 @ 机器人，也不是谁都能点“确认入库”。<code>HOTSPOT_FEISHU_CHAT_ID</code> 可以先留空，用来同时测试群聊和单聊；确认只服务一个群后再限定。</p>
<h2>这一篇的收获</h2>
<ul>
<li><strong>“配置好了”不能只靠看页面。</strong> 要拿实际接口返回验证；</li>
<li>凭据不要发给对话或写进文档，只核对键名、尾号、时间等安全信息；</li>
<li>事件订阅、回调订阅、版本发布、机器人进群，是四个不同步骤；</li>
<li>长连接不是“网页开着就行”，它背后必须有一个常驻的 <code>app.feishu_bot</code> 进程。</li>
</ul>
<p>最后补上了一个重要缺口：<strong>真实飞书群里的链接消息现在也会进入方案 B 的 <code>ingest_jobs</code> 队列</strong>。机器人会先回一句“已加入后台队列”，worker 完成后，通知线程再把审核卡片发回原会话。旧的 <code>bot.handle_message_text()</code> 同步入口保留作调试，但飞书不再调用它。</p>""",
    },
    {
        "slug": "hotspot-agent-4-dsh-agent",
        "title": "行业热点采集 Agent（4/7）：让机器人接入 DSH Agent",
        "date": "2026-12-21",
        "tags": ["DSH", "Agent", "飞书机器人"],
        "summary": "飞书机器人一开始只会回固定话术。接入 DSH headless Agent 后，它能按 chat_id 延续会话、回答方案问题，也让我想清楚哪些事仍应由确定性流程处理。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 4 天 / 共 7 篇</p></blockquote>
<p>真实飞书接通以后，我很快遇到了一个新问题：我问机器人“你好”“你是谁”，它都回同一句：</p>
<blockquote><p>请在消息里带上一个文章链接……</p></blockquote>
<p>它没有坏，只是它当时的业务逻辑全是固定规则：有链接就入流程，没链接就提示。它还不是一个会对话的 Agent。</p>
<h2>我想要的“接入 Agent”</h2>
<p>不是让飞书机器人多几个提示词模板，而是：</p>
<ul>
<li>它能用大模型理解用户真正问的是什么；</li>
<li>它知道项目是什么、方案是什么、哪些是模拟；</li>
<li>同一个群或单聊，它能记住上一轮；</li>
<li>之后还能调用工具、查资料。</li>
</ul>
<p>所以我没有另写一套模型调用，而是把消息交给了本机已经装好的 <strong>DeepSeek Harness（DSH）headless Agent</strong>。</p>
<h2>实现方式：每一条消息起一次 Agent 运行</h2>
<p>流程大概是：</p>
<pre><code>飞书消息（没有链接的文本）
  → app.feishu_bot
  → app.dsh_agent_bridge
  → 启动 DSH headless Agent
  → 把「团队知识库 + 当前本地状态 + 用户消息」作为任务
  → 解析最终文本回复
  → 发回飞书
</code></pre>
<p>这里用到了 DSH 的 <code>headless</code> profile：一个任务运行完，打印最终答案后退出。它和桌面端共享本机的 DSH 登录凭据，默认模型用的是 <code>deepseek-account</code> 路由下的 <code>deepseek-flash</code>。</p>
<p>为了沿用同一段对话，我在桥接层保存了 <code>chat_id → DSH sessionId</code> 的映射。第一次问的时候新建会话；之后再问，就用 <code>--session-id</code> 接续。实测问“你好”，再问“我刚才向你打了什么招呼？”，它能答出“你好”。</p>
<h2>为什么用 DSH Agent，而不是直接调一个“聊天接口”</h2>
<p>因为真实的任务不只需要生成一句话。后面的需求是：</p>
<ul>
<li>能联网搜索；</li>
<li>能抓网页；</li>
<li>能读本地文件和查数据库；</li>
<li>能把新查到的事实存起来。</li>
</ul>
<p>DSH Agent 已经有一整套工具和运行时。如果我自己拼一个“聊天接口”，最后还是要补工具调度、会话、安全边界；不如直接把飞书接到已有的 Agent 上，再由它去使用工具。</p>
<h2>这件事的成本和限制</h2>
<ul>
<li>它是真实的模型调用，每次回答会消耗 DSH 账号的模型用量，通常要几秒；</li>
<li>对话回复和“带链接的业务流程”是两条路：无链接走 DSH Agent，带链接走方案 B 队列，由 worker 处理；</li>
<li>我把知识库全文和本地状态塞进提示词，答案质量明显好了，但提示词也变长了；</li>
<li>所有会话都在本地文件里延续，不是“飞书官方机器人自带的长期记忆”。</li>
</ul>
<h2>这一篇的收获</h2>
<p><strong>“接上 Agent”不是换个聊天接口，而是想清楚：</strong></p>
<ol>
<li>用户消息从哪里来；</li>
<li>哪段交给 Agent，哪段继续由确定性程序处理；</li>
<li>对话如何延续；</li>
<li>工具能用什么、不能做什么；</li>
<li>真的失败时，用户看到什么。</li>
</ol>
<p>在这些问题想清楚之前，我宁可让机器人只回固定话术，也不会假装它什么都能做。</p>""",
    },
    {
        "slug": "hotspot-agent-5-knowledge-search",
        "title": "行业热点采集 Agent（5/7）：从知识库到联网搜索和自动记笔记",
        "date": "2026-12-22",
        "tags": ["知识库", "联网搜索", "Agent"],
        "summary": "把团队知识库、演示链接池放进上下文，让 Agent 能解释方案 B、从已核验链接里选演示链接；再打开联网搜索，把查证的新知识写进 agent_knowledge。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 5 天 / 共 7 篇</p></blockquote>
<h2>它一开始为什么“不知道方案 B”</h2>
<p>机器人接入 DSH Agent 之后，我问它：“解释一下方案 B。”它的回答是：不知道你指哪个方案 B，当前对话没有上下文。</p>
<p>这不是模型不行，而是我没给它资料。当时只塞了系统提示和当前状态，它没有项目的“长期知识”。</p>
<p>于是我把自己和助手的对话、项目文档整理成了一份《飞书 Agent 知识库》，内容包括：</p>
<ul>
<li>项目的一句话说明；</li>
<li>方案 A / B / C 的取舍；</li>
<li>方案 B 的完整流程；</li>
<li>哪些是真实接入，哪些是本地模拟；</li>
<li>演示步骤、常见问答、来源白名单。</li>
</ul>
<p>桥接层每次提问时，都会把这份知识库全文放进 DSH Agent 的上下文。之后让它“解释一下方案 B”，它就能说清楚：Agent 只入队，worker 独立处理，人工审核不能跳过，xGate / 内网模型 / CodeHub 都是本地模拟。</p>
<h2>“能思考”不等于“什么都知道”</h2>
<p>后来又遇到一个问题：我让机器人给一条微信公众号的演示链接。它回答：</p>
<blockquote><p>知识库里没有现成的微信公众号演示链接，我不能编造具体 URL。</p></blockquote>
<p>这次回答其实是对的。模型不会凭空知道一个真实存在的链接；如果它随便编一个，就只是把幻觉包装成“思考结果”。</p>
<p>我做了两件事：</p>
<ol>
<li><strong>维护一个演示链接池</strong>：只放已经用浏览器 UA 实测能提取正文、且还没有入库的公众号链接。每次用户消息把当前可用链接放进上下文，模型只能从池里选。</li>
<li><strong>让 Agent 可以联网查证</strong>：开启 DSH 的 <code>web_search</code> 和 <code>web_fetch</code> 工具。本地文章和 Agent 知识没有答案时，它可以先搜索，再核实来源，然后回答。</li>
</ol>
<h2>新知识怎么“加进去”</h2>
<p>我在 SQLite 里新增了一张单独的表 <code>agent_knowledge</code>，不是直接改业务文章，也不是跳过审核。流程是：</p>
<pre><code>用户问题
  → 查本地 articles 和 agent_knowledge
  → 本地没有
  → web_search 找来源
  → web_fetch 核实
  → 把简短事实 + 来源写进 agent_knowledge
  → 回答并附出处
</code></pre>
<p>为了让 Agent 能查、能写，我在本地 API 上加了两个入口：</p>
<ul>
<li><code>GET /api/agent/search?q=...</code>：同时查文章和 Agent 知识；</li>
<li><code>GET/POST /api/agent/knowledge/add</code>：新增或更新一条 Agent 知识。</li>
</ul>
<p>为什么不用命令行？因为实测发现，飞书桥接里套 DSH headless 时，Agent 的 PowerShell 沙箱会报 Windows 权限错误。于是我把“查询 / 记笔记”改成通过本机 HTTP API 完成。这不算优雅，但它稳定，也更容易看到每次调用的结果。</p>
<h2>一次真实测试</h2>
<p>我问机器人：</p>
<blockquote><p>最近 DeepSeek Harness 有什么值得关注的新闻？如果本地数据库没有，请联网查证，并把事实记到知识库后再回答。</p></blockquote>
<p>它联网搜索了公开报道，核实后把摘要写进了 <code>agent_knowledge</code>，再给出带来源的回答。后来再用同一句问，它能从本地知识里找到。</p>
<h2>两个边界</h2>
<ul>
<li><strong>查证过的知识，不等于已经审核入库。</strong> 它写的是 Agent 数据，不影响正式草稿流程；</li>
<li><strong>动态网页随时会变。</strong> 搜索到的链接、微信反爬、页面结构，都可能让“上次能用”变成“这次不行”。所以我们保留来源 URL，也保留“未核验”的说明。</li>
</ul>
<p>这一篇最想说的是：给 Agent 工具只是第一步；更关键的是给它<strong>可靠的资料源、明确的写入口，以及敢说“不知道”的边界。</strong></p>""",
    },
    {
        "slug": "hotspot-agent-6-pitfalls",
        "title": "行业热点采集 Agent（6/7）：这些坑我都踩过",
        "date": "2026-12-23",
        "tags": ["踩坑", "微信", "Windows"],
        "summary": "凭据不一致、旧机器人、微信环境异常、Markdown 链接不可复制、Windows 沙箱报错、同名搜索……这些坑我是怎么遇到和处理的。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 6 天 / 共 7 篇</p></blockquote>
<p>这篇把过程中比较有代表性的坑集中记一下。</p>
<h2>1. 飞书 token 21001：不是代码，是凭据不对</h2>
<p>第一反应是“平台策略限制”。实际排查发现，本地 <code>.env</code> 里的 App ID 和浏览器当前登录的应用不是同一个。</p>
<p>后来养成了习惯：先核对<strong>本地 App ID 尾号、<code>.env</code> 修改时间、当前页面地址里的 App ID</strong>，再打一次 token 接口。换成新凭据后返回 <code>code=0</code>。应用密钥全程不打印、不放进聊天。</p>
<p>教训：<strong>配置页面“看起来都对”，不等于程序真正加载到了那套凭据。</strong></p>
<h2>2. 群里 @ 错机器人</h2>
<p>测试群里出现过旧机器人和新机器人同时存在的局面。消息虽然 @ 了，但 @ 的不是当前自建应用对应的机器人，当然不会按预期应答。</p>
<p>教训：应用发布之后，要确认<strong>新机器人真的被拉进群</strong>，并且 @ 的是准确名称；同时留意旧机器人是否还在群里。</p>
<h2>3. 域名白名单：只看域名还不够</h2>
<p>来源白名单最初是从 RSS 源域名自动生成的。一个微信公众号链接直接失败：“这个域名不在来源白名单里”。</p>
<p>我加了额外域名白名单，又把微信公众号域名加进去。结果还是失败：微信对普通爬虫 UA 返回“当前环境异常，完成验证后即可继续访问”。</p>
<p>最后对 <code>mp.weixin.qq.com</code> 单独使用浏览器 UA，重新抓取后成功提取标题和约 4070 字正文。这里并没有绕过登录，只是让请求看起来像正常浏览器；而且微信风控会变，不能保证每条公众号链接都成功。</p>
<h2>4. 同一个问题，两种链接样式</h2>
<p>同一个问题在两个聊天里问，一个回复给了可复制的 URL，另一个只显示了一排蓝色标题。查日志发现：</p>
<ul>
<li>一条回复写的是原始 URL，飞书文本会自动识别并生成可点击链接、预览卡片；</li>
<li>另一条用了 Markdown 的 <code>[标题](URL)</code> 语法，而飞书普通文本消息不解析这种语法，所以没有可复制的 URL。</li>
</ul>
<p>两个聊天各自是独立的 DSH 会话，模型每次的措辞、搜索结果都可能有差异，于是出现了这种不一致。</p>
<p>修复做了两层：提示词要求每条链接必须写“标题：https://...”的原始 URL；代码发送前也会把 Markdown 链接自动转成可见的原始 URL。</p>
<h2>5. DSH 里套 DSH：Windows 沙箱权限报错</h2>
<p>飞书桥接调用 DSH headless Agent 后，Agent 的 <code>pwsh</code> 工具经常报：</p>
<pre><code>sandbox-local: windows-acl workspace grant failed ...
</code></pre>
<p>这不是 Agent 不会用命令，而是外层沙箱里再起一层 Windows 沙箱，权限过不去。我试过让它自己修复，结果只会浪费几十秒。</p>
<p>最终把“查本地数据库”和“写入 Agent 知识”做成 HTTP API，用已经验证可用的 <code>web_fetch</code> 去调用。Agent 的联网搜索和读文件仍然可用，数据库操作用专门的入口。</p>
<h2>6. 同名搜索：问一个名字，搜出一堆陌生人</h2>
<p>我让机器人回答“项目里这位朋友是谁”，它认真联网搜了几个同名的人，完全答错。</p>
<p>原因是我之前只在和助手的对话里纠正了名字，<strong>没有把这条信息写进机器人知识库</strong>。模型查不到本地背景，就只能去搜公开同名信息。</p>
<p>补上项目人物背景后，它在本地就能答出：“这是 Jerry 的朋友，从事行业热点采集 Agent 相关工作；本项目的业务背景和插件资料来自他。”并明确不再用同名人物来混淆。</p>
<p>教训：<strong>私有背景要写进它真正能读到的知识源；不要指望模型猜。</strong></p>
<h2>7. 以为“重启一下服务”就够了</h2>
<p>改代码、改 <code>.env</code> 或改白名单以后，运行中的进程不会自动加载。要分别重启对应的服务：API、worker、飞书 bot；如果是提示词/知识库改动，要重启进程或让它每次重新读取。</p>
<p>还有，当前电脑重启之后，这些后台进程不会自己回来。重新开机后，需要打开 DSH，让我重新启动 API、CodeHub 模拟远端、worker 和飞书 bot。</p>""",
    },
    {
        "slug": "hotspot-agent-7-testing-boundaries",
        "title": "行业热点采集 Agent（7/7）：怎么测试、边界与下一步",
        "date": "2026-12-24",
        "tags": ["测试", "项目复盘", "边界"],
        "summary": "不只演示成功路径：延迟、故障注入、重试、中断续跑和 worker 锁。最后分清哪些是真实接入，哪些仍是本地模拟，以及下一步还要做什么。",
        "body": r"""<p style="color:#777;font-size:.9em">作者：Jerry（zjerry-dev）</p>
<blockquote><p>七天连载 · 第 7 天 / 共 7 篇</p></blockquote>
<p>一个本地演示最怕什么？不是报错，而是<strong>只有一切顺利时才能跑</strong>。</p>
<p>这个项目里，我特意把“失败”也做成了可重复的测试场景。</p>
<h2>正常的演示顺序</h2>
<ol>
<li>启动热点 API（8787）、CodeHub 模拟远端（3001）、worker；</li>
<li>在审核页或 DSH 的“行业热点 Agent”里提交一个未入库的链接；</li>
<li>拿到 <code>job_id</code>，页面顶部出现“后台任务 #N”；</li>
<li>worker 经历 <code>public 切网 → 抓正文 → intranet 切网 → 清洗</code>；</li>
<li>状态变成 <code>done</code>，审核卡片出现；</li>
<li>人工确认入库，出现 commit，CodeHub 首页看到新提交和文章标题。</li>
</ol>
<p>为了在页面上看清中间阶段，我加了 <code>--sim-delay-ms 2000</code> 的延迟模式。它只影响演示观感，不改变业务逻辑；演示完要恢复普通 worker。</p>
<h2>已经验证过的异常和恢复</h2>
<table>
<thead>
<tr><th>想验证什么</th><th>怎么做</th><th>预期</th></tr>
</thead>
<tbody>
<tr><td>重复提交</td><td>同一链接再提交一次</td><td>复用已有任务，或提示已有草稿，不重复新建</td></tr>
<tr><td>页面关闭后继续</td><td>提交后关闭审核页，稍后重开</td><td>worker 仍会完成任务，页面重新读出结果</td></tr>
<tr><td>第二个 worker</td><td>已有 worker 时再执行 <code>python -m app.worker --once</code></td><td>第二个提示“已有另一个 worker 正在运行”并退出</td></tr>
<tr><td>worker 中途退出</td><td>延迟模式下杀掉再启动</td><td>启动时把 <code>running</code> 任务放回队列，<code>attempts</code> 递增，继续跑</td></tr>
<tr><td>抓取失败</td><td>worker 带 <code>--sim-fail-stage fetch</code> 启动</td><td>任务变成 <code>failed</code>，页面出现“重试任务”按钮</td></tr>
<tr><td>切回内网失败</td><td>worker 带 <code>--sim-fail-stage switch_intranet</code></td><td>profile 和任务变成 <code>uncertain</code>，正文其实已经保存</td></tr>
<tr><td>清洗失败</td><td>worker 带 <code>--sim-fail-stage clean</code></td><td>任务失败，没有草稿，原正文还在</td></tr>
<tr><td>失败后重试</td><td>去掉故障参数，恢复 profile 后点重试</td><td>复用同一 job，最终 <code>done</code></td></tr>
<tr><td>已完成任务再重试</td><td>对 <code>done</code> 的任务调用重试</td><td>返回 409，不允许重试</td></tr>
<tr><td>非白名单域名</td><td>提交 example.com</td><td>校验失败，不创建任务</td></tr>
</tbody>
</table>
<p>我把这些设计成了 28 个模拟测试场景，分 A/B/C/D 几类，记录在 <code>docs/方案B-模拟测试场景.md</code> 里，区分“已实测”和“待补测”。</p>
<h2>测试的一个重要原则：用临时数据</h2>
<p>故障注入、重试这些测试，最好在一个<strong>临时 SQLite / 临时 git 仓库</strong>里跑。这样即使试到一半出错，也不会污染演示用的正式本地库。</p>
<p>我验证过四种故障阶段、重试、已完成任务拒绝重试、延迟模式，以及 worker 文件锁。临时库用完就删，不留在正式数据里。</p>
<h2>演示时的口播</h2>
<blockquote><p>这不是让 Agent 从头等到尾的流程。Agent 只负责入队，worker 在后台执行；任务状态存在 SQLite，页面或 Agent 这一轮断开了，任务还在。完成后也只是待审核草稿，必须由人在审核页确认才会入库。</p></blockquote>
<p>同时也要把另一句说出来：</p>
<blockquote><p>目前切网、内网模型和 CodeHub 远端都是本地模拟；真实 xGate、真实内网模型和公司正式 CodeHub 还没有接入。</p></blockquote>
<h2>还有哪些“尚未验证”</h2>
<ul>
<li>真实卡片的每个人都能点——按钮有审核人白名单，但生产级的权限、审计仍需加强；</li>
<li>真实 xGate 下的断网/重连；</li>
<li>真实飞书链接入口的新队列链路：成功路径已在真实飞书测试中通过；失败、重试、bot 重启后的通知补发做过临时库验证，还没有做完整的真实异常回归。</li>
</ul>
<p>能演示的是“这些流程和状态机已经想过并测过”；不能说的，是“已经能上生产”。</p>
<hr>
<h2>做完以后：什么是真的，什么是模拟，下一步做什么</h2>
<p>项目做到这里，我已经可以拿它做一场本地演示：在飞书群里问机器人“解释方案 B”，它可以从知识库回答；问“最近有什么行业新闻”，它可以联网查证，并把新事实写进自己的知识表；在 DSH 的行业热点 Agent、审核页或真实飞书群里提交链接，可以看到队列、worker、审核卡片和模拟仓库提交。</p>
<p>但我最想留下的是这一张“边界表”。</p>
<h3>哪些是真实配置</h3>
<ul>
<li><strong>飞书</strong>：真实的企业自建测试应用，长连接已能收发消息；</li>
<li><strong>DSH Agent</strong>：真实的 DeepSeek Harness 运行时和 <code>deepseek-account</code> / <code>deepseek-flash</code> 模型，会消耗账号的模型用量；</li>
<li><strong>联网搜索与网页抓取</strong>：通过 DSH 的 <code>web_search</code> / <code>web_fetch</code> 发起；</li>
<li><strong>SQLite、队列、worker</strong>：都是本机真实运行的程序和数据；</li>
<li><strong>人工审核</strong>：审核人白名单与确认逻辑真实生效。</li>
</ul>
<h3>哪些仍然是本地模拟</h3>
<ul>
<li><strong>xGate / 网络切换</strong>：只是修改 SQLite 里的 <code>public</code> / <code>intranet</code> profile，并做健康检查，不是真的切换网络；</li>
<li><strong>内网模型</strong>：清洗用的是“内网模型（模拟）”，本质是确定性的规则模拟；</li>
<li><strong>CodeHub 远端</strong>：本机 3001 端口上的模拟 Git 远端，不是公司正式仓库；</li>
<li><strong>真实断网后的长连接恢复</strong>：没有在真实 xGate 下验证。</li>
</ul>
<h3>现在还不能说的话</h3>
<ul>
<li>“飞书链接入口在所有异常下都已经稳定”——成功路径已通过真实测试，但失败、重试和通知补发主要是临时库验证，不能提前说所有场景都已经稳；</li>
<li>“Agent 可以自动确认入库”——不能，人工审核是硬闸门；</li>
<li>“这套系统已经可以在公司真实网络里运行”——还不能，需要接公司的 xGate、真实内网模型、正式 CodeHub 和更完整的安全审计；</li>
<li>“只要给 Agent 工具，它就能做所有事”——它的命令行在嵌套 Windows 沙箱里还有权限问题；本地数据库操作是通过明确的 HTTP API 走通的。</li>
</ul>
<h3>下一步想做的</h3>
<ol>
<li>继续补齐飞书新入口的异常回归：失败、重试、bot 重启后的通知补发（成功路径已通过）；</li>
<li>把模拟的 xGate 换成公司提供的固定切换动作，并验证切换后的重连；</li>
<li>接上真实内网模型，保留当前的“清洗 → 待审核草稿”边界；</li>
<li>用正式 CodeHub 的测试仓库替换模拟远端，验证权限、分支保护和冲突；</li>
<li>给 Agent 的知识写入加更稳的审计和去重，避免重复或过期的知识越积越多；</li>
<li>做开机启动 / 一键启动，让演示不用手动开四个服务。</li>
</ol>
<h3>最后一个体会</h3>
<p>这次做下来，最大的收获不是“写了几千行代码”，而是逐渐接受了一个原则：</p>
<blockquote><p><strong>模型可以负责理解、提问和查证；但涉及事实、流程和权限的地方，要有工具、要有数据、要有日志、要有人负责按最后那一下。</strong></p></blockquote>
<p>把一个 AI Agent 接进真实工作流，不是让它变得更“敢说”，而是让它更清楚地知道：什么能说、什么要去查、什么必须停下来问人。</p>""",
    },
]
