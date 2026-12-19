# -*- coding: utf-8 -*-
"""生成个人博客静态站点（无需 Node，双击 index.html 即可查看）"""
import os
import shutil
import sys

ROOT = r"D:\develop\blog"

# 是否展示文章：False = 只建框架，首页显示“整理中”，不生成文章页
SHOW_POSTS = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from posts_javase import JAVASE_POSTS  # noqa: E402
from posts_springboot import SPRINGBOOT_POSTS  # noqa: E402
from posts_extra import EXTRA_POSTS  # noqa: E402

SITE = {
    "name": "Jerry 的技术笔记",
    "brand": "Jerry<span>.</span>dev",
    "desc": "Java 后端 / Spring 生态 / 数据库 / 小程序联调 —— 一个在校生的项目复盘与踩坑记录",
    "author": "Jerry",
    "email": "3313173753@qq.com",
    "github": "https://github.com/zjerry-dev",
}

NAV = """
<nav class="nav">
  <div class="nav-inner">
    <a class="brand" href="index.html">Jerry<span>.</span>dev</a>
    <div class="nav-links">
      <a href="index.html#posts">文章</a>
      <a href="index.html#projects">项目</a>
      <a href="about.html">关于</a>
    </div>
  </div>
</nav>
"""

FOOTER = """
<footer class="footer">
  <div class="wrap">
    <span>© 2026 Jerry · 记录学习与项目复盘</span>
    <span>Built with plain HTML / CSS</span>
  </div>
</footer>
"""

POSTS = []

POSTS.append({
    "slug": "mysql-index-and-slow-query",
    "title": "MySQL 从建表到索引：两个课程项目里踩过的坑",
    "date": "2026-11-18",
    "tags": ["MySQL", "数据库", "SQL 优化"],
    "summary": "建表规范、B+ 树索引、最左前缀、EXPLAIN 慢查询，以及在菜品/订单查询里真实遇到的问题。",
    "body": """
<p>这两个学期写了两个带数据库的课程项目（员工管理、商品库存），加上外卖项目里的菜品、套餐、订单查询，MySQL 是绕不开的一环。这篇把踩过的坑按「建表 → 索引 → 查询 → 排查」整理一遍。</p>

<h2>一、建表：先把该有的规范立住</h2>
<ul>
  <li><code>id</code> 用 <code>bigint</code> 自增主键，不用业务字段当主键；</li>
  <li><code>create_time</code> / <code>update_time</code> 用 <code>datetime</code>，不要用字符串；</li>
  <li>金额用 <code>decimal(10,2)</code>，绝不用 <code>double</code>（浮点误差在对账时会要命）；</li>
  <li>状态字段用 <code>tinyint</code> 或 <code>int</code> 存枚举，注释写清楚 0/1/2 分别代表什么；</li>
  <li>需要唯一约束的地方（如套餐名、手机号）直接建 <code>UNIQUE</code>，别只靠代码判断。</li>
</ul>

<pre><code>CREATE TABLE `setmeal` (
  `id`          bigint       NOT NULL AUTO_INCREMENT,
  `category_id` bigint       NOT NULL,
  `name`        varchar(32)  NOT NULL,
  `price`       decimal(10,2) NOT NULL,
  `status`      int          DEFAULT 1 COMMENT '0停售 1起售',
  `create_time` datetime     DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `idx_name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;</code></pre>

<h2>二、索引：为什么加了索引还是慢</h2>
<p>InnoDB 的索引是 B+ 树，叶子节点存数据（聚簇索引）或主键（二级索引）。几个关键结论：</p>
<ul>
  <li><strong>最左前缀</strong>：联合索引 <code>(a, b, c)</code> 能命中 <code>a</code>、<code>a,b</code>、<code>a,b,c</code>，单独查 <code>b</code> 用不上；</li>
  <li><strong>区分度低的列</strong>（如 status 只有 0/1）单独建索引意义不大；</li>
  <li>索引列上<strong>做函数或运算会失效</strong>，例如 <code>where date(create_time) = '2026-01-01'</code>；</li>
  <li><code>like '%xx'</code> 前置通配符用不上索引。</li>
</ul>

<blockquote>外卖项目里按名称模糊搜菜品：<code>name like concat('%', #{name}, '%')</code> 就是典型的前置通配，数据量大时会全表扫。课程数据只有二十几条看不出来，生产环境要换成全文索引或搜索引擎。</blockquote>

<h2>三、用 EXPLAIN 定位，而不是猜</h2>
<pre><code>EXPLAIN SELECT * FROM dish
WHERE category_id = 16 AND status = 1
ORDER BY create_time DESC;</code></pre>

<table>
  <thead><tr><th>字段</th><th>关注点</th></tr></thead>
  <tbody>
    <tr><td><code>type</code></td><td>最好到 <code>ref</code>/<code>range</code>，出现 <code>ALL</code> 就是全表扫</td></tr>
    <tr><td><code>key</code></td><td>实际用了哪个索引，NULL 表示没用索引</td></tr>
    <tr><td><code>rows</code></td><td>预估扫描行数，越小越好</td></tr>
    <tr><td><code>Extra</code></td><td>出现 <code>Using filesort</code>、<code>Using temporary</code> 要警惕</td></tr>
  </tbody>
</table>

<h2>四、实践：分页和条件查询</h2>
<p>菜品分页用了 PageHelper，本质是拦截 SQL 自动拼 <code>limit</code> 并额外查一次 <code>count</code>：</p>
<pre><code>PageHelper.startPage(page, pageSize);
Page&lt;DishVO&gt; page = dishMapper.pageQuery(dto);
return new PageResult(page.getTotal(), page.getResult());</code></pre>
<p>深分页（<code>limit 100000, 10</code>）会越翻越慢，常见优化是<strong>游标分页</strong>：<code>where id &gt; lastId order by id limit 10</code>。</p>

<h2>五、几条能直接用的清单</h2>
<ul>
  <li>写 SQL 前先想清楚「走哪个索引」，别等慢了再补；</li>
  <li>联合索引把区分度高、等值查询的列放左边；</li>
  <li>金额、时间、状态这三个字段的类型最容易埋雷，建表时就要定死；</li>
  <li>每个列表接口都该有 <code>order by</code>，否则分页结果可能重复或乱序。</li>
</ul>
""",
})

POSTS.append({
    "slug": "mybatis-dynamic-sql",
    "title": "MyBatis 动态 SQL：从手写 CRUD 到分页与批量",
    "date": "2026-11-20",
    "tags": ["MyBatis", "Java", "持久层"],
    "summary": "#{} 与 ${}、where/set/foreach、useGeneratedKeys、批量插入，以及 namespace 和 id 重复导致启动失败的坑。",
    "body": """
<p>MyBatis 是我第一个系统学的持久层框架。它把 SQL 写在 XML 里，Java 只管方法和参数，调试时 SQL 一眼能看懂，这点比全自动 ORM 更直观。</p>

<h2>一、先分清 #{} 和 ${}</h2>
<table>
  <thead><tr><th>写法</th><th>原理</th><th>用途</th></tr></thead>
  <tbody>
    <tr><td><code>#{}</code></td><td>预编译占位符 <code>?</code></td><td>所有参数值，能防 SQL 注入</td></tr>
    <tr><td><code>${}</code></td><td>字符串直接拼接</td><td>表名、排序字段等无法预编译的场景</td></tr>
  </tbody>
</table>
<blockquote>能不用 <code>${}</code> 就不用。前端传 <code>order by ${sort}</code> 是经典注入点。</blockquote>

<h2>二、动态 SQL 四件套</h2>
<pre><code>&lt;select id="pageQuery" parameterType="com.sky.dto.DishPageQueryDTO"
        resultType="com.sky.entity.Dish"&gt;
  select * from dish
  &lt;where&gt;
    &lt;if test="name != null and name != ''"&gt;
      and name like concat('%', #{name}, '%')
    &lt;/if&gt;
    &lt;if test="categoryId != null"&gt;
      and category_id = #{categoryId}
    &lt;/if&gt;
    &lt;if test="status != null"&gt;
      and status = #{status}
    &lt;/if&gt;
  &lt;/where&gt;
  order by create_time desc
&lt;/select&gt;</code></pre>

<ul>
  <li><code>&lt;where&gt;</code> 自动去掉开头多余的 <code>and</code>；</li>
  <li><code>&lt;set&gt;</code> 自动去掉结尾多余的逗号，配合 <code>&lt;if&gt;</code> 做「只更新非空字段」；</li>
  <li><code>&lt;foreach&gt;</code> 拼 <code>in (...)</code> 或批量 <code>values</code>；</li>
  <li><code>&lt;if&gt;</code> 是最常用的，本质就是字符串拼接。</li>
</ul>

<h2>三、批量插入与主键回填</h2>
<pre><code>&lt;insert id="insertBatch"&gt;
  insert into setmeal_dish (setmeal_id, dish_id, name, price, copies)
  values
  &lt;foreach collection="setmealDishes" item="sd" separator=","&gt;
    (#{sd.setmealId}, #{sd.dishId}, #{sd.name}, #{sd.price}, #{sd.copies})
  &lt;/foreach&gt;
&lt;/insert&gt;</code></pre>
<p>需要拿到自增主键时，加两个属性：</p>
<pre><code>&lt;insert id="insert" useGeneratedKeys="true" keyProperty="id"&gt;</code></pre>

<h2>四、启动就崩的两个坑</h2>
<p><strong>坑 1：XML 的 namespace 或 id 写错</strong>，调用时报 <code>Invalid bound statement (not found)</code>。三件套必须对齐：</p>
<pre><code>接口方法名 list  ==  XML &lt;select id="list"&gt;  ==  namespace com.sky.mapper.DishMapper</code></pre>

<p><strong>坑 2：同一个 namespace 下有重复 id</strong>，启动直接失败：</p>
<pre><code>Mapped Statements collection already contains value for com.sky.mapper.SetmealMapper.list</code></pre>
<p>我遇到过两次：一次是 XML 里留了个空的 <code>&lt;select id="list"&gt;</code>，一次是复制粘贴把整段 SQL 贴进了另一个文件。教训是<strong>复制 SQL 段落时先搜一遍 id 有没有重复</strong>。</p>

<h2>五、分页：PageHelper 怎么工作的</h2>
<pre><code>PageHelper.startPage(page, pageSize);
Page&lt;DishVO&gt; page = dishMapper.pageQuery(dto);</code></pre>
<p>它用拦截器在 SQL 执行前改写语句：先查 <code>count(*)</code>，再拼 <code>limit offset, size</code>。所以：</p>
<ul>
  <li><code>startPage</code> 必须紧挨着查询方法，中间不能插别的查询；</li>
  <li>返回类型写成 <code>Page&lt;T&gt;</code> 才能拿到 <code>total</code>。</li>
</ul>

<h2>六、和 JPA 的选择</h2>
<p>MyBatis 适合「SQL 复杂、要精细控制」的场景；JPA 适合「实体关系清晰、CRUD 为主」的场景。下一篇会拿两个真实作业做对比。</p>
""",
})

POSTS.append({
    "slug": "mybatis-vs-jpa",
    "title": "MyBatis 还是 JPA？用两个课程作业做对比",
    "date": "2026-11-22",
    "tags": ["MyBatis", "JPA", "选型"],
    "summary": "同一个校园管理系统，分别用 MyBatis 和 Spring Data JPA 实现，比较开发效率、可维护性和 SQL 可控性。",
    "body": """
<p>为了搞清楚「到底该用哪个」，我把同一个校园管理需求写了两遍：一个用 MyBatis（XML 手写 SQL），一个用 Spring Data JPA（实体 + Repository）。下面是真实感受。</p>

<h2>一、代码量对比</h2>
<table>
  <thead><tr><th>维度</th><th>MyBatis</th><th>Spring Data JPA</th></tr></thead>
  <tbody>
    <tr><td>基础 CRUD</td><td>接口 + XML，每个方法都要写 SQL</td><td>继承 <code>JpaRepository</code>，零 SQL</td></tr>
    <tr><td>条件查询</td><td>动态 SQL 灵活，但 XML 长</td><td>方法名派生 / <code>@Query</code> / Specification</td></tr>
    <tr><td>关联查询</td><td>自己写 join，结果映射清晰</td><td><code>@OneToMany</code> 等注解，但有 N+1 风险</td></tr>
    <tr><td>分页</td><td>PageHelper 插件</td><td><code>Pageable</code> 原生支持</td></tr>
  </tbody>
</table>

<h2>二、JPA 用起来最爽的地方</h2>
<pre><code>public interface ProductRepository extends JpaRepository&lt;Product, Long&gt; {
    List&lt;Product&gt; findByCategoryAndPriceLessThan(String category, BigDecimal price);
    Page&lt;Product&gt; findByNameContaining(String name, Pageable pageable);
}</code></pre>
<p>方法名即查询，简单条件查询几乎不用写 SQL，开发速度明显快。</p>

<h2>三、JPA 让人头疼的地方</h2>
<ul>
  <li><strong>N+1 查询</strong>：<code>@OneToMany</code> 懒加载时，查 10 个订单会额外发 10 条 SQL；</li>
  <li><strong>复杂 SQL 很难表达</strong>：多表聚合、窗口函数，写起来还不如直接 SQL；</li>
  <li><strong>「魔法」太多</strong>：脏检查、级联、延迟加载，出问题时排查成本高。</li>
</ul>
<blockquote>课程作业里 <code>@ManyToOne</code> 默认是 EAGER，一不留神就把整张关联表拉出来，接口慢到几百毫秒。</blockquote>

<h2>四、MyBatis 的取舍</h2>
<p>SQL 完全自己控制，复杂查询和性能优化更直接；代价是<strong>每个查询都要写 SQL、维护 XML</strong>，字段一改要同步改 XML，容易漏。</p>

<h2>五、我的结论</h2>
<ul>
  <li><strong>业务简单、实体关系清晰</strong>（后台管理、课程作业）→ JPA 更省事；</li>
  <li><strong>报表、多表统计、性能敏感</strong> → MyBatis 更可控；</li>
  <li>公司里常见组合：<strong>JPA 做基础 CRUD + MyBatis 写复杂查询</strong>，两者并不冲突。</li>
</ul>
<p>写进简历时我会这么描述：<em>「同时具备 MyBatis 手写 SQL 与 Spring Data JPA 实体映射的实践经验，能根据业务复杂度选型」</em>。</p>
""",
})

POSTS.append({
    "slug": "redis-and-spring-cache",
    "title": "Redis 在项目里的四种用法：缓存、分布式锁、定时任务、消息推送",
    "date": "2026-11-25",
    "tags": ["Redis", "Spring Cache", "WebSocket"],
    "summary": "从 RedisTemplate 配置到 Spring Cache 注解，再到缓存一致性和定时任务，记录外卖项目里的真实用法。",
    "body": """
<p>Redis 我一开始只当成「存个 key 拿个 value」，真正在项目里用起来才发现，难点不在命令，而在<strong>什么时候清缓存、清哪些</strong>。</p>

<h2>一、配置：别让 key 变成乱码</h2>
<pre><code>@Bean
public RedisTemplate redisTemplate(RedisConnectionFactory factory) {
    RedisTemplate template = new RedisTemplate();
    template.setConnectionFactory(factory);
    template.setKeySerializer(new StringRedisSerializer());
    return template;
}</code></pre>
<p>默认是 JDK 序列化，key 在 <code>redis-cli</code> 里是二进制乱码；设置 <code>StringRedisSerializer</code> 后 key 才是可读字符串。</p>

<h2>二、五种数据类型对应的场景</h2>
<table>
  <thead><tr><th>类型</th><th>典型场景</th></tr></thead>
  <tbody>
    <tr><td>String</td><td>店铺营业状态、验证码、token</td></tr>
    <tr><td>Hash</td><td>对象字段分开存（用户信息）</td></tr>
    <tr><td>List</td><td>消息队列、最近 N 条记录</td></tr>
    <tr><td>Set</td><td>去重、共同好友</td></tr>
    <tr><td>ZSet</td><td>排行榜（销量 Top10）</td></tr>
  </tbody>
</table>

<h2>三、Spring Cache：一行注解换缓存</h2>
<pre><code>@Cacheable(cacheNames = "setmealCache", key = "#categoryId")
public Result&lt;List&lt;Setmeal&gt;&gt; list(Long categoryId) { ... }</code></pre>
<p>要点：</p>
<ul>
  <li>必须先在启动类加 <code>@EnableCaching</code>，否则注解完全不生效；</li>
  <li><code>@Cacheable</code> 的 import 是 <code>org.springframework.cache.annotation.Cacheable</code>，不是 <code>springfox</code> 那个同名注解；</li>
  <li>key 里的变量名要和参数名一致，写错会抛「Null key」。</li>
</ul>

<h2>四、最容易被问的：为什么要清「所有」缓存</h2>
<p>删除一个菜品时，代码里是 <code>cleanCache("dish_*")</code>，把整个前缀都清了。原因：</p>
<blockquote>缓存 key 是按「分类 id」设计的（<code>dish_16</code>、<code>dish_17</code>…），删一个菜不知道它出现在哪几个 key 里，无法精确失效；全清的代价只是下一次查询回源一次数据库。</blockquote>
<p>这是典型的「一致性优先」取舍：写操作低频，读高频，宁可多清。</p>
<p>更精细的做法有两种：</p>
<ul>
  <li>删除时先查菜品分类，只清 <code>dish_分类id</code>；</li>
  <li>维护一份 key 索引（Redis Set 记录写过的 key）。</li>
</ul>

<h2>五、定时任务：每分钟处理超时订单</h2>
<pre><code>@Scheduled(cron = "0 * * * * ?")
public void processTimeoutOrder() {
    LocalDateTime time = LocalDateTime.now().plusMinutes(-15);
    List&lt;Orders&gt; list = orderMapper.getByStatusAndOrderTimeLT(
            Orders.PENDING_PAYMENT, time);
    list.forEach(o -&gt; { o.setStatus(Orders.CANCELLED); orderMapper.update(o); });
}</code></pre>
<p>cron 六位：秒 分 时 日 月 周。<code>0 * * * * ?</code> 是每分钟第 0 秒。</p>

<h2>六、WebSocket：来单提醒和客户催单</h2>
<pre><code>@ServerEndpoint("/ws/{sid}")
public class WebSocketServer {
    private static final Map&lt;String, Session&gt; SESSIONS = new ConcurrentHashMap&lt;&gt;();

    public void sendToAllClient(String message) {
        SESSIONS.values().forEach(s -&gt; {
            try { s.getBasicRemote().sendText(message); } catch (Exception ignored) {}
        });
    }
}</code></pre>
<p>消息体约定 <code>{type, orderId, content}</code>，type=1 来单提醒、type=2 催单，管理端页面据此弹窗和语音播报。</p>

<h2>七、几条经验</h2>
<ul>
  <li>缓存 key 要能「一眼看懂」：<code>dish_16</code> 比 <code>cache:xxxx:uuid</code> 好排查；</li>
  <li>写操作后删缓存，不要「写完再更新缓存」（并发下会脏）；</li>
  <li><code>keys *</code> 在生产环境会阻塞 Redis，量大用 <code>scan</code>；</li>
  <li>缓存一定要有兜底：缓存挂了要能回源数据库，而不是直接 500。</li>
</ul>
""",
})

POSTS.append({
    "slug": "sky-takeout-review",
    "title": "金凌外卖项目复盘：从需求拆解到前后端联调",
    "date": "2026-11-28",
    "tags": ["Spring Boot", "项目复盘", "后端"],
    "summary": "18 个模块、7 张核心表、JWT 鉴权、AOP 自动填充、Redis 缓存、WebSocket 推送 —— 一次完整的后端项目复盘。",
    "body": """
<p>金凌外卖是跟课程做的完整项目，也是我简历上的主项目。这篇不复述代码，只讲「架构怎么分层、模块怎么串、踩过什么坑」。</p>

<h2>一、整体架构</h2>
<pre><code>sky-take-out
├── sky-common   工具类、常量、异常、配置属性
├── sky-pojo     entity / dto / vo
└── sky-server   controller / service / mapper / config / task</code></pre>
<p>三层职责：</p>
<ul>
  <li><strong>Controller</strong>：接收参数、校验、调 Service、返回 <code>Result</code>；</li>
  <li><strong>Service</strong>：业务规则、事务边界；</li>
  <li><strong>Mapper</strong>：SQL，XML 与接口分离。</li>
</ul>

<h2>二、核心表关系</h2>
<pre><code>category 1──N dish         （分类管菜品）
category 1──N setmeal      （分类管套餐）
setmeal  N──N dish         （setmeal_dish 中间表，存份数）
dish     1──N dish_flavor  （口味）
user     1──N shopping_cart
user     1──N orders 1──N order_detail</code></pre>
<blockquote>「套餐包含哪些菜」不能只存菜品 id，要在中间表存 <code>name/price/copies</code> 快照——否则菜品改价会篡改历史订单。</blockquote>

<h2>三、模块清单</h2>
<table>
  <thead><tr><th>模块</th><th>关键点</th></tr></thead>
  <tbody>
    <tr><td>员工管理</td><td>登录、JWT 签发、密码 MD5</td></tr>
    <tr><td>分类管理</td><td>删除前校验是否被菜品/套餐引用</td></tr>
    <tr><td>菜品管理</td><td>口味批量插入、起售停售、图片上传 OSS</td></tr>
    <tr><td>套餐管理</td><td>关联表「先删后插」、起售校验菜品状态</td></tr>
    <tr><td>购物车</td><td>同菜品同口味累加，数量为 1 时删除行</td></tr>
    <tr><td>订单</td><td>状态机、下单事务、明细快照</td></tr>
    <tr><td>统计报表</td><td>营业额/用户/订单/销量 Top10</td></tr>
  </tbody>
</table>

<h2>四、订单状态机（最容易答错的点）</h2>
<pre><code>1 待付款 ──支付──► 2 待接单 ──接单──► 3 待派送 ──派送──► 4 派送中 ──完成──► 5 已完成
   │                  │
   └──取消──► 6 已取消 └──拒单──► 6 已取消（已支付则退款）</code></pre>
<p>五个操作实现上共用同一个动态 <code>&lt;update&gt;</code>，每次只 set 变化字段。关键是<strong>每个操作都要校验前置状态</strong>，否则连点两次「接单」会把状态改乱。</p>

<h2>五、几个值得写进简历的技术点</h2>
<ul>
  <li><strong>JWT 双端鉴权</strong>：管理端 <code>token</code>、用户端 <code>authentication</code> 两套拦截器，放行白名单；</li>
  <li><strong>AOP 自动填充</strong>：自定义 <code>@AutoFill</code> 注解 + 切面，统一填 <code>create_time/update_user</code>；</li>
  <li><strong>全局异常处理</strong>：自定义业务异常 + <code>@RestControllerAdvice</code>，统一返回 <code>{code, msg}</code>；</li>
  <li><strong>Redis 缓存 + 定时任务</strong>：菜品缓存前缀清理、超时订单每分钟扫描；</li>
  <li><strong>WebSocket 来单提醒</strong>：支付成功推送 type=1，用户催单推送 type=2。</li>
</ul>

<h2>六、踩过的坑（真实）</h2>
<ul>
  <li>MyBatis XML 里重复的 <code>&lt;select id="list"&gt;</code> 导致<strong>整个应用启动失败</strong>；</li>
  <li>两台机器/两个目录的小程序副本，改 A 跑 B，怎么改都不生效；</li>
  <li>下单金额直接用前端传的值，<strong>被篡改风险</strong>，后来改成后端按购物车重算；</li>
  <li>微信支付没配商户号，<code>WeChatPayUtil</code> 直接 NPE，加了「未配置则模拟支付」的分支。</li>
</ul>

<h2>七、复盘结论</h2>
<p>这个项目最大的收获不是写了多少接口，而是理解了<strong>「业务规则要落在服务端」</strong>：前端校验只防手滑，后端校验才防数据错乱。另外，联调阶段的问题八成出在<strong>环境</strong>（端口、域名、缓存），而不是代码。</p>
""",
})

POSTS.append({
    "slug": "miniprogram-debug-notes",
    "title": "微信小程序真机联调踩坑记：从白屏到能点餐",
    "date": "2026-12-01",
    "tags": ["微信小程序", "联调", "内网穿透"],
    "summary": "AppID 归属、localhost 与内网 IP、cpolar 内网穿透、开发版缓存 —— 一次真实的小程序联调排查记录。",
    "body": """
<p>后端跑通了，接小程序时却接连遇到「白屏」「休息中」「点了没反应」。这篇按问题出现的顺序记录排查过程。</p>

<h2>一、现象：手机扫码后只有头部，没有菜品</h2>
<p>第一反应是接口挂了，于是看后端日志——<strong>一条请求都没有</strong>。说明请求没到服务器。</p>
<p>查小程序代码：</p>
<pre><code>var baseUrl = 'http://localhost:8080';</code></pre>
<p><strong>手机访问 localhost 等于访问手机自己</strong>，当然连不上。</p>

<h2>二、改内网 IP 还是不行</h2>
<p>改成电脑的 WLAN IP：<code>http://10.145.182.120:8080</code>，本机测试能通，手机还是不行。原因有两个：</p>
<ul>
  <li>手机用的是流量，不在同一网段；</li>
  <li>Windows 防火墙对 <code>java.exe</code> 有入站 Block 规则。</li>
</ul>
<p>于是加了一条端口放行：</p>
<pre><code>New-NetFirewallRule -DisplayName "Sky 8080" -Direction Inbound `
  -LocalPort 8080 -Protocol TCP -Action Allow -Profile Any</code></pre>

<h2>三、用 cpolar 内网穿透兜底</h2>
<p>手机不在同一网络时，最稳的是给后端一个公网地址：</p>
<pre><code>cpolar http 8080
# Forwarding https://xxxx.r5.cpolar.top -&gt; http://localhost:8080</code></pre>
<p>然后把 <code>baseUrl</code> 换成这个 https 域名，手机用流量也能访问。</p>
<blockquote>免费版域名会变，cpolar 一重启就换，换完要改代码重新编译——这是最容易漏的一步。</blockquote>

<h2>四、改了代码却没生效：开发版缓存</h2>
<p>页面标题还是旧名字，说明手机上跑的是几天前的包。微信的「开发版」会缓存，几个处理方式：</p>
<ul>
  <li>开发者工具 <strong>Ctrl+B 编译</strong> → 重新生成预览码；</li>
  <li>手机微信下拉的小程序列表里<strong>长按删除</strong>旧版本；</li>
  <li>或者直接用<strong>真机调试</strong>，它每次加载最新代码；</li>
  <li>以后演示用<strong>体验版</strong>，二维码长期有效，不和开发版混淆。</li>
</ul>

<h2>五、授权登录后「没反应」</h2>
<p>点「确定」授权后页面不跳转，其实是正常的——小程序登录是<strong>静默</strong>的：</p>
<pre><code>wx.login() -&gt; code -&gt; 后端 code2Session 换 openid -&gt; 查/建用户 -&gt; 签发 JWT</code></pre>
<p>登录成功的表现是：顶部状态从「休息中」变「营业中」、分类和菜品能加载、加购物车不报错。想看请求，用真机调试的 Network 面板。</p>

<h2>六、一个容易忽略的点：AppID</h2>
<p>课程给的小程序包里的 AppID 是作者的，直接预览会报「缺少模块信息」或没有权限。必须改成自己的 AppID，并在微信后台把自己加为开发者。</p>

<h2>七、排查顺序总结</h2>
<ol>
  <li>先看<strong>后端日志</strong>有没有请求——没有就是网络问题；</li>
  <li>手机浏览器打开后端接口地址，验证连通性；</li>
  <li>再看<strong>小程序标题/版本</strong>，确认跑的是不是新包；</li>
  <li>最后看接口返回和前端报错。</li>
</ol>
<blockquote>联调 80% 的时间花在「确认请求有没有到服务器」，而不是改业务代码。</blockquote>
""",
})


_rest = POSTS[:]          # 原有 6 篇：MySQL / MyBatis / JPA / Redis / 金凌外卖 / 小程序
POSTS = EXTRA_POSTS + JAVASE_POSTS + _rest[:3] + SPRINGBOOT_POSTS + _rest[3:]

for _i, _p in enumerate(POSTS, start=1):
    _p["day"] = "Day %02d" % _i


def fmt_tags(tags):
    return " · ".join(tags)


def page(title, body, prefix=""):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{SITE['desc']}">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
{NAV}
{body}
{FOOTER}
</body>
</html>
"""


def build_index():
    if not SHOW_POSTS:
        cards = """
      <div class="post-card" style="opacity:.7;cursor:default">
        <h3>内容整理中…</h3>
        <p>正在把 MySQL、MyBatis、JPA、Redis 和项目复盘整理成文章，稍后上线。</p>
        <div class="post-meta"><span>即将更新</span><span>敬请期待</span></div>
      </div>"""
        post_list = cards
        count_text = "整理中"
    else:
        cards = []
        for p in POSTS:
            cards.append(f"""
      <a class="post-card" href="posts/{p['slug']}.html">
        <div class="post-meta"><span>{p.get('day', '')}</span><span>{fmt_tags(p['tags'])}</span></div>
        <h3>{p['title']}</h3>
        <p>{p['summary']}</p>
      </a>""")
        post_list = "".join(cards)
        count_text = f"共 {len(POSTS)} 篇"

    projects = """
      <div class="project-grid">
        <div class="project-card">
          <h3>金凌外卖</h3>
          <p>Spring Boot + MyBatis + Redis + WebSocket 的外卖系统，含员工/分类/菜品/套餐/购物车/订单/支付/统计 8 大模块。</p>
          <div class="tags">Spring Boot · MyBatis · Redis · JWT</div>
        </div>
        <div class="project-card">
          <h3>分布式电商微服务</h3>
          <p>Nacos + Gateway + OpenFeign 微服务骨架：用户/订单两个服务注册发现，网关统一 JWT 鉴权并透传 X-User-Id，Feign 拦截器复制请求头；踩过 Feign 默认不带 header 导致 401 的坑。</p>
          <div class="tags">Nacos · Spring Cloud Gateway · OpenFeign · JWT</div>
        </div>
        <div class="project-card">
          <h3>行业热点采集 Agent</h3>
          <p>从公开文章采集、正文抽取、草稿清洗到人工审核和 git 入库的本地演示版；包含持久化队列、独立 worker、故障注入和飞书机器人。</p>
          <div class="tags">Python · SQLite · 飞书 · DSH Agent</div>
        </div>
        <div class="project-card">
          <h3>个人博客</h3>
          <p>纯静态 HTML/CSS，记录项目复盘与技术笔记，部署在 GitHub Pages。</p>
          <div class="tags">HTML · CSS · GitHub Pages</div>
        </div>
      </div>"""

    body = f"""
<header class="hero">
  <div class="wrap">
    <div class="chips">
      <span class="chip">Java 后端</span>
      <span class="chip">Spring Boot</span>
      <span class="chip">MyBatis / JPA</span>
      <span class="chip">MySQL</span>
      <span class="chip">Redis</span>
    </div>
    <h1>把学过的技术，写成<em>能交付的东西</em></h1>
    <p class="lead">{SITE['desc']}</p>
  </div>
</header>

<section class="section" id="posts">
  <div class="wrap">
    <div class="section-title"><h2>最新文章</h2><span>{count_text}</span></div>
    <div class="post-list">{post_list}
    </div>
  </div>
</section>

<section class="section" id="projects">
  <div class="wrap">
    <div class="section-title"><h2>项目</h2><span>课程项目与个人项目</span></div>
{projects}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-title"><h2>关于</h2><span></span></div>
    <p>在校生，方向是 Java 后端开发。日常用 Spring Boot 写接口、用 MyBatis 和 JPA 操作数据库，偶尔写点小程序联调。这个博客用来记录踩过的坑和项目复盘。</p>
    <p>联系方式：<a href="mailto:{SITE['email']}">{SITE['email']}</a> · <a href="{SITE['github']}" target="_blank">GitHub</a></p>
  </div>
</section>
"""
    write("index.html", page(SITE["name"], body))


def build_posts():
    if not SHOW_POSTS:
        print("SHOW_POSTS=False，跳过文章生成")
        return
    for p in POSTS:
        body = f"""
<article class="article">
  <div class="wrap">
    <div class="article-head">
      <div class="post-meta"><span>{p.get('day', '')}</span><span>{fmt_tags(p['tags'])}</span></div>
      <h1>{p['title']}</h1>
    </div>
    <div class="article-body">
{p['body']}
    </div>
    <p style="margin-top:40px"><a href="../index.html">← 返回首页</a></p>
  </div>
</article>
"""
        write(f"posts/{p['slug']}.html", page(p["title"], body, prefix="../"))


def build_about():
    body = """
<article class="article">
  <div class="wrap">
    <div class="article-head">
      <h1>关于我</h1>
    </div>
    <div class="article-body">
      <p>在校生，方向是 Java 后端开发。喜欢把学过的技术做成能跑起来的项目，再把踩过的坑写下来。</p>

      <h2>技术栈</h2>
      <table>
        <thead><tr><th>分类</th><th>内容</th></tr></thead>
        <tbody>
          <tr><td>语言</td><td>Java（17）、SQL、少量 JavaScript</td></tr>
          <tr><td>框架</td><td>Spring Boot、MyBatis、Spring Data JPA、Spring Cache</td></tr>
          <tr><td>数据库</td><td>MySQL（索引、事务、动态 SQL）</td></tr>
          <tr><td>中间件</td><td>Redis（缓存）、WebSocket（消息推送）</td></tr>
          <tr><td>工具</td><td>Git、Maven、IDEA、Knife4j、Apifox</td></tr>
        </tbody>
      </table>

      <h2>项目</h2>
      <ul>
        <li><strong>金凌外卖</strong>：Spring Boot + MyBatis + Redis + WebSocket，含订单状态机、JWT 双端鉴权、统计报表。</li>
        <li><strong>分布式电商微服务</strong>：Nacos 注册发现 + Gateway 网关鉴权 + OpenFeign 服务调用，实现 JWT 校验与 X-User-Id 身份透传，排查过 Feign 默认不带 header 导致的 401。</li>
        <li><strong>行业热点采集 Agent</strong>：Python、SQLite、DSH Agent 与飞书机器人，包含方案 B 持久化队列、独立 worker、人工审核和模拟 CodeHub 提交。<a href="https://github.com/zjerry-dev/ms-demo" target="_blank">GitHub</a></li>
      </ul>

      <h2>联系</h2>
      <p>邮箱：<a href="mailto:3313173753@qq.com">3313173753@qq.com</a></p>
      <p>GitHub：<a href="https://github.com/zjerry-dev" target="_blank">github.com/zjerry-dev</a></p>
    </div>
  </div>
</article>
"""
    write("about.html", page("关于 - Jerry", body))


def write(rel, content):
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("written:", rel)


if __name__ == "__main__":
    build_index()
    build_posts()
    build_about()
    print("\n完成，共生成", 2 + len(POSTS), "个页面")
