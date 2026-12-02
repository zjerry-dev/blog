# -*- coding: utf-8 -*-
"""JavaSE 部分的学习日志（Day 01 - Day 08）"""

JAVASE_POSTS = []

JAVASE_POSTS.append({
    "slug": "day01-java-basics",
    "day": "Day 01",
    "title": "Java 基础语法与数据类型：从八种基本类型到自动拆箱",
    "date": "",
    "tags": ["JavaSE", "基础语法"],
    "summary": "八种基本类型、包装类的缓存陷阱、String 的不可变与常量池、== 与 equals、类型转换与精度丢失。",
    "body": """
<p>JavaSE 的第一天，重点不是背语法，而是搞清楚几个「看起来会、其实会错」的点。这篇记录我当时真正卡住的地方。</p>

<h2>一、八种基本类型</h2>
<table>
  <thead><tr><th>类型</th><th>字节</th><th>范围/说明</th></tr></thead>
  <tbody>
    <tr><td>byte</td><td>1</td><td>-128 ~ 127</td></tr>
    <tr><td>short</td><td>2</td><td>-32768 ~ 32767</td></tr>
    <tr><td>int</td><td>4</td><td>默认整型，约 ±21 亿</td></tr>
    <tr><td>long</td><td>8</td><td>字面量要加 <code>L</code></td></tr>
    <tr><td>float</td><td>4</td><td>字面量要加 <code>f</code></td></tr>
    <tr><td>double</td><td>8</td><td>默认浮点，有精度问题</td></tr>
    <tr><td>char</td><td>2</td><td>Unicode 字符</td></tr>
    <tr><td>boolean</td><td>1</td><td>true / false</td></tr>
  </tbody>
</table>

<h2>二、包装类与「缓存陷阱」</h2>
<pre><code>Integer a = 127, b = 127;
System.out.println(a == b);   // true

Integer c = 128, d = 128;
System.out.println(c == d);   // false</code></pre>
<p>原因：<code>Integer.valueOf()</code> 缓存了 <strong>-128 ~ 127</strong>，在这个范围内返回同一个对象；超出范围就 new 新对象，<code>==</code> 比的是引用，自然 false。</p>
<blockquote>结论：包装类比较永远用 <code>equals</code>，不要用 <code>==</code>。</blockquote>

<h2>三、String 为什么「看起来能改」</h2>
<pre><code>String s = "abc";
s = s + "d";          // 不是修改原对象，而是新建 "abcd"</code></pre>
<ul>
  <li><code>String</code> 是 <code>final</code> 的，内容不可变；</li>
  <li>字符串字面量存在<strong>常量池</strong>，相同字面量复用同一个对象；</li>
  <li>频繁拼接用 <code>StringBuilder</code>（单线程）或 <code>StringBuffer</code>（线程安全）。</li>
</ul>

<h2>四、== 和 equals 的区别</h2>
<ul>
  <li><code>==</code>：基本类型比值，引用类型比<strong>地址</strong>；</li>
  <li><code>equals</code>：默认也是比地址，但 String、Integer 等重写成了比值/内容。</li>
</ul>

<h2>五、类型转换的坑</h2>
<pre><code>int a = 10;
long b = a;            // 自动提升，安全
int c = (int) 3.99;    // 3，直接截断小数，不是四舍五入
System.out.println(0.1 + 0.2);   // 0.30000000000000004</code></pre>
<p><strong>浮点数不能用于金额计算</strong>，这是我在项目里踩过的：</p>
<pre><code>BigDecimal price = new BigDecimal("0.1").add(new BigDecimal("0.2")); // 0.3</code></pre>

<h2>六、小结</h2>
<ul>
  <li>包装类比较用 <code>equals</code>；</li>
  <li>String 不可变，拼接用 StringBuilder；</li>
  <li>金额用 <code>BigDecimal</code>，别用 double；</li>
  <li>强制类型转换会截断，不会四舍五入。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day02-oop",
    "day": "Day 02",
    "title": "面向对象：封装、继承、多态，以及接口和抽象类的取舍",
    "date": "",
    "tags": ["JavaSE", "面向对象"],
    "summary": "三大特性在代码里的具体体现、重载与重写的区别、接口 vs 抽象类、final 与 static 的正确用法。",
    "body": """
<p>面向对象的概念不难，难的是「什么时候用接口、什么时候用抽象类」这类判断题。这篇把概念落到代码上。</p>

<h2>一、封装：把字段藏起来</h2>
<pre><code>public class Order {
    private BigDecimal amount;

    public BigDecimal getAmount() { return amount; }

    public void setAmount(BigDecimal amount) {
        if (amount == null || amount.compareTo(BigDecimal.ZERO) &lt; 0) {
            throw new IllegalArgumentException("金额不能为负");
        }
        this.amount = amount;
    }
}</code></pre>
<p>封装的价值不在 getter/setter，而在<strong>「赋值时可以校验」</strong>——非法状态在入口就被挡住。</p>

<h2>二、继承：is-a 关系，别为了复用而继承</h2>
<pre><code>public class Dish { protected String name; }
public class Setmeal extends Dish { }   // 套餐 is-a 菜品？语义上不成立</code></pre>
<p>继承应该表达「是一种」。套餐和菜品更像「组合」关系，硬继承会把菜品的方法带到套餐上，后面很难拆。</p>

<h2>三、多态：父类引用指向子类对象</h2>
<pre><code>List&lt;String&gt; list = new ArrayList&lt;&gt;();
list = new LinkedList&lt;&gt;();     // 换实现，调用方代码不变</code></pre>
<p>项目里到处是这种写法：<code>Service</code> 定义接口，<code>ServiceImpl</code> 实现，Controller 依赖接口。换实现不用改调用方，这也是 Spring 依赖注入的基础。</p>

<h2>四、重载 vs 重写</h2>
<table>
  <thead><tr><th></th><th>重载 Overload</th><th>重写 Override</th></tr></thead>
  <tbody>
    <tr><td>发生位置</td><td>同一个类</td><td>子类重写父类</td></tr>
    <tr><td>方法名</td><td>相同</td><td>相同</td></tr>
    <tr><td>参数</td><td><strong>必须不同</strong></td><td>必须相同</td></tr>
    <tr><td>返回值</td><td>无所谓</td><td>相同或子类（协变）</td></tr>
  </tbody>
</table>
<p><strong>只改返回值不算重载</strong>，编译直接报错。</p>

<h2>五、接口 vs 抽象类</h2>
<table>
  <thead><tr><th>维度</th><th>接口</th><th>抽象类</th></tr></thead>
  <tbody>
    <tr><td>多继承</td><td>可以 implements 多个</td><td>只能 extends 一个</td></tr>
    <tr><td>成员变量</td><td>默认 public static final</td><td>可以有普通字段</td></tr>
    <tr><td>构造方法</td><td>没有</td><td>有</td></tr>
    <tr><td>适用</td><td>定义「能力/契约」</td><td>抽取「公共实现」</td></tr>
  </tbody>
</table>
<blockquote>经验：优先用接口；只有确实要复用代码、且存在 is-a 关系时才用抽象类。</blockquote>

<h2>六、final / static 的正确姿势</h2>
<ul>
  <li><code>final</code> 修饰类 → 不能被继承；修饰方法 → 不能被重写；修饰变量 → 只能赋值一次；</li>
  <li><code>static</code> 属于类，不属于对象；工具方法用 static，状态不要用 static（并发下会互相污染）。</li>
</ul>

<h2>七、小结</h2>
<ul>
  <li>封装的本质是「守住合法状态」；</li>
  <li>继承表达 is-a，组合表达 has-a，多数场景组合更灵活；</li>
  <li>多态让调用方依赖抽象，这是后面 Spring 的基础；</li>
  <li>接口定契约，抽象类抽公共实现。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day03-collections",
    "day": "Day 03",
    "title": "集合框架：ArrayList、HashMap、HashSet 的底层与选择",
    "date": "",
    "tags": ["JavaSE", "集合"],
    "summary": "ArrayList 扩容、LinkedList 的取舍、HashMap 的哈希扰动与扩容、HashSet 去重原理、遍历时删除的坑。",
    "body": """
<p>集合是写得最多、也最容易被面试问到底的部分。这篇按「底层结构 → 什么时候用 → 踩过的坑」整理。</p>

<h2>一、整体结构</h2>
<pre><code>Collection
├── List     有序、可重复：ArrayList / LinkedList
├── Set      无序、不重复：HashSet / TreeSet
└── Queue    队列：ArrayDeque / PriorityQueue

Map（不属于 Collection）
└── HashMap / TreeMap / LinkedHashMap</code></pre>

<h2>二、ArrayList：数组 + 扩容</h2>
<ul>
  <li>底层是 <code>Object[]</code>，默认容量 10；</li>
  <li>扩容是 <code>oldCapacity + (oldCapacity &gt;&gt; 1)</code>，即 <strong>1.5 倍</strong>；</li>
  <li>按下标查询 O(1)，中间插入删除 O(n)。</li>
</ul>
<pre><code>List&lt;String&gt; list = new ArrayList&lt;&gt;(100);   // 已知规模就预设容量，避免反复扩容</code></pre>

<h2>三、LinkedList 真的更快吗</h2>
<p>理论上链表增删 O(1)，但<strong>前提是你已经拿到那个节点</strong>。按索引插入仍要遍历，实际常比 ArrayList 慢，而且内存占用更大（每个节点存前后指针）。</p>
<blockquote>大多数场景直接用 ArrayList；只有频繁在头尾操作时才考虑 LinkedList 或 ArrayDeque。</blockquote>

<h2>四、HashMap：哈希扰动 + 链表/红黑树</h2>
<ul>
  <li>JDK 8 结构：<strong>数组 + 链表 + 红黑树</strong>；</li>
  <li>链表长度 ≥ 8 且数组长度 ≥ 64 时转红黑树，查询从 O(n) 降到 O(log n)；</li>
  <li>默认容量 16，负载因子 0.75，超过阈值扩容为<strong>2 倍</strong>；</li>
  <li><code>hash()</code> 会把 hashCode 高 16 位异或到低 16 位，减少碰撞。</li>
</ul>
<pre><code>Map&lt;String, Integer&gt; map = new HashMap&lt;&gt;(16);
map.put("a", 1);
map.getOrDefault("b", 0);          // 取不到给默认值
map.computeIfAbsent("c", k -&gt; 0);  // 不存在才计算</code></pre>

<h2>五、HashSet 去重靠什么</h2>
<pre><code>Set&lt;String&gt; set = new HashSet&lt;&gt;();
set.add("a");   // 底层就是 HashMap 的 key，value 是一个固定的 Object</code></pre>
<p>去重依赖 <code>hashCode()</code> 和 <code>equals()</code>。<strong>自定义对象放 HashSet 必须同时重写这两个方法</strong>，只重写 equals 会重复。</p>

<h2>六、遍历时删除的坑</h2>
<pre><code>// 错误：ConcurrentModificationException
for (String s : list) {
    if (s.equals("a")) list.remove(s);
}

// 正确：用迭代器
Iterator&lt;String&gt; it = list.iterator();
while (it.hasNext()) {
    if (it.next().equals("a")) it.remove();
}

// 或者 removeIf
list.removeIf(s -&gt; s.equals("a"));</code></pre>

<h2>七、怎么选</h2>
<table>
  <thead><tr><th>需求</th><th>选择</th></tr></thead>
  <tbody>
    <tr><td>按索引访问、遍历为主</td><td>ArrayList</td></tr>
    <tr><td>频繁头尾增删</td><td>ArrayDeque</td></tr>
    <tr><td>键值查询</td><td>HashMap</td></tr>
    <tr><td>需要排序的 Map</td><td>TreeMap</td></tr>
    <tr><td>去重</td><td>HashSet</td></tr>
    <tr><td>线程安全</td><td>ConcurrentHashMap / CopyOnWriteArrayList</td></tr>
  </tbody>
</table>
""",
})

JAVASE_POSTS.append({
    "slug": "day04-exception-io",
    "day": "Day 04",
    "title": "异常处理与 IO 流：别吞异常，也别用 IO 读大文件",
    "date": "",
    "tags": ["JavaSE", "异常", "IO"],
    "summary": "受检/非受检异常、try-with-resources、自定义业务异常、字节流与字符流、缓冲流与 NIO 的取舍。",
    "body": """
<p>异常和 IO 是写业务代码天天用的东西，但「怎么处理才不算埋雷」当时没想清楚。</p>

<h2>一、异常体系</h2>
<pre><code>Throwable
├── Error                 严重错误，程序不该捕获（OOM、StackOverflow）
└── Exception
    ├── RuntimeException  非受检：NPE、越界、类型转换
    └── 其他              受检：IOException、SQLException</code></pre>
<ul>
  <li><strong>受检异常</strong>必须 try-catch 或 throws，编译器强制；</li>
  <li><strong>非受检异常</strong>通常是代码 bug，应该修代码而不是捕获。</li>
</ul>

<h2>二、最常见的三个空指针来源</h2>
<pre><code>String s = null;
s.length();                 // 1. 直接调方法

Map&lt;String, String&gt; map = new HashMap&lt;&gt;();
map.get("k").length();      // 2. get 返回 null

List&lt;String&gt; list = null;
for (String x : list) {}    // 3. 集合本身为 null</code></pre>
<p>处理方式：判空、<code>Optional</code>、或者用 <code>Objects.requireNonNull</code> 提前失败。</p>

<h2>三、try-with-resources：别再手写 finally 关流</h2>
<pre><code>try (BufferedReader reader = new BufferedReader(new FileReader("a.txt"))) {
    String line;
    while ((line = reader.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) {
    log.error("读取失败", e);
}</code></pre>
<p>实现了 <code>AutoCloseable</code> 的资源会自动关闭，<strong>异常也不会吞掉关闭异常</strong>。</p>

<h2>四、吞异常是最坏的习惯</h2>
<pre><code>// 错误示范
try {
    doSomething();
} catch (Exception e) {
    // 什么都不做
}</code></pre>
<p>出问题时日志里什么都没有，只能靠猜。<strong>至少打印 e 的堆栈</strong>，或者包装成业务异常往上抛。</p>

<h2>五、自定义业务异常</h2>
<pre><code>public class BusinessException extends RuntimeException {
    public BusinessException(String message) { super(message); }
}

// 全局异常处理器统一转成 {code, msg}
@RestControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(BusinessException.class)
    public Result handle(BusinessException e) {
        return Result.error(e.getMessage());
    }
}</code></pre>
<p>这样 Service 层只管 <code>throw new BusinessException("菜品不存在")</code>，返回格式由一处统一决定。</p>

<h2>六、字节流 vs 字符流</h2>
<table>
  <thead><tr><th></th><th>字节流</th><th>字符流</th></tr></thead>
  <tbody>
    <tr><td>单位</td><td>byte（8 位）</td><td>char（16 位）</td></tr>
    <tr><td>基类</td><td>InputStream / OutputStream</td><td>Reader / Writer</td></tr>
    <tr><td>用途</td><td>图片、视频、任意二进制</td><td>文本文件</td></tr>
  </tbody>
</table>
<p>文本文件优先用字符流，避免中文乱码；二进制文件必须用字节流。</p>

<h2>七、缓冲流与 NIO</h2>
<ul>
  <li><code>BufferedInputStream</code> / <code>BufferedReader</code>：减少磁盘 IO 次数，<strong>几乎总该套一层</strong>；</li>
  <li>大文件不要一次读进内存，用「边读边写」的流式处理；</li>
  <li>NIO 的 <code>Files.readAllLines</code>、<code>Files.copy</code> 更简洁，但同样要注意文件大小。</li>
</ul>

<h2>八、小结</h2>
<ul>
  <li>受检异常要处理，非受检异常要修代码；</li>
  <li>用 try-with-resources 关资源；</li>
  <li>永远不要空 catch；</li>
  <li>自定义业务异常 + 全局处理器，是后端项目的标准做法。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day05-thread-pool",
    "day": "Day 05",
    "title": "多线程与线程池：synchronized、volatile 和七个参数",
    "date": "",
    "tags": ["JavaSE", "并发"],
    "summary": "线程的三种创建方式、synchronized 与锁升级、volatile 的可见性、线程池七个参数与拒绝策略、常见死锁场景。",
    "body": """
<p>并发是 Java 里最抽象的一块。这篇只记「能用在项目里」的部分，不铺开 AQS 源码。</p>

<h2>一、创建线程的三种方式</h2>
<pre><code>// 1. 继承 Thread
new Thread(() -&gt; System.out.println("run")).start();

// 2. 实现 Runnable（推荐，能复用）
Runnable task = () -&gt; System.out.println("run");
new Thread(task).start();

// 3. 实现 Callable，能拿返回值
FutureTask&lt;Integer&gt; ft = new FutureTask&lt;&gt;(() -&gt; 1 + 1);
new Thread(ft).start();
Integer result = ft.get();</code></pre>

<h2>二、synchronized：锁的是对象</h2>
<ul>
  <li>修饰实例方法 → 锁 <code>this</code>；</li>
  <li>修饰静态方法 → 锁 <code>Class</code> 对象；</li>
  <li>修饰代码块 → 锁括号里的对象。</li>
</ul>
<pre><code>public synchronized void add() { count++; }

// 等价于
public void add() {
    synchronized (this) { count++; }
}</code></pre>
<p>JDK 6 之后有锁升级：<strong>偏向锁 → 轻量级锁（CAS 自旋）→ 重量级锁</strong>，所以不必谈 synchronized 色变。</p>

<h2>三、volatile：保证可见性，不保证原子性</h2>
<pre><code>private volatile boolean running = true;

public void stop() { running = false; }   // 另一个线程能立刻看到</code></pre>
<pre><code>// 错误：volatile 不能保证 count++ 的原子性
private volatile int count;
count++;   // 读-改-写三步，仍会丢更新</code></pre>
<p>需要原子性用 <code>AtomicInteger</code> 或加锁。</p>

<h2>四、线程池七个参数</h2>
<pre><code>new ThreadPoolExecutor(
    corePoolSize,       // 核心线程数
    maximumPoolSize,    // 最大线程数
    keepAliveTime,      // 空闲存活时间
    TimeUnit.SECONDS,
    workQueue,          // 任务队列
    threadFactory,      // 线程工厂（起名字，方便排查）
    rejectedHandler     // 拒绝策略
);</code></pre>
<p><strong>任务提交顺序</strong>：核心线程 → 队列 → 最大线程 → 拒绝策略。</p>
<table>
  <thead><tr><th>拒绝策略</th><th>行为</th></tr></thead>
  <tbody>
    <tr><td>AbortPolicy（默认）</td><td>抛 RejectedExecutionException</td></tr>
    <tr><td>CallerRunsPolicy</td><td>调用方线程自己执行，起到限流作用</td></tr>
    <tr><td>DiscardPolicy</td><td>静默丢弃（危险）</td></tr>
    <tr><td>DiscardOldestPolicy</td><td>丢队列里最老的</td></tr>
  </tbody>
</table>
<blockquote>项目里不要用 <code>Executors.newFixedThreadPool</code>，它的队列是无界的，任务堆积会 OOM。手动 new ThreadPoolExecutor 并指定有界队列。</blockquote>

<h2>五、线程数怎么估</h2>
<ul>
  <li>CPU 密集型：<code>CPU 核数 + 1</code>；</li>
  <li>IO 密集型：<code>核数 × 2</code> 或按「等待时间/计算时间」比例放大。</li>
</ul>

<h2>六、死锁的四个必要条件</h2>
<p>互斥、持有并等待、不可剥夺、循环等待。<strong>破坏任意一个即可</strong>，最简单的是「按固定顺序加锁」。</p>

<h2>七、小结</h2>
<ul>
  <li>synchronized 锁对象，volatile 保可见性；</li>
  <li>线程池必须用有界队列 + 明确的拒绝策略；</li>
  <li>共享可变状态是并发的万恶之源，能不用就不用。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day06-reflection-annotation",
    "day": "Day 06",
    "title": "反射与注解：Spring 能「自动」帮你做事的原因",
    "date": "",
    "tags": ["JavaSE", "反射", "注解"],
    "summary": "Class 对象的三种获取方式、反射调用方法与字段、自定义注解 + 反射实现简易依赖注入、注解的保留策略。",
    "body": """
<p>学完反射和注解，很多框架的「魔法」就不神秘了：Spring 扫描注解、MyBatis 映射接口、Jackson 序列化，底层都是反射。</p>

<h2>一、拿到 Class 对象的三种方式</h2>
<pre><code>Class&lt;?&gt; c1 = User.class;              // 类字面量
Class&lt;?&gt; c2 = new User().getClass();   // 对象
Class&lt;?&gt; c3 = Class.forName("com.sky.entity.User");  // 全限定名</code></pre>

<h2>二、反射调用方法、读写字段</h2>
<pre><code>Class&lt;?&gt; clazz = User.class;
Object user = clazz.getDeclaredConstructor().newInstance();

Method setName = clazz.getMethod("setName", String.class);
setName.invoke(user, "Tom");

Field field = clazz.getDeclaredField("name");
field.setAccessible(true);         // 私有字段要开权限
System.out.println(field.get(user));</code></pre>

<h2>三、自定义注解 + 反射 = 简易 IOC</h2>
<pre><code>@Retention(RetentionPolicy.RUNTIME)   // 必须 RUNTIME，反射才能读到
@Target(ElementType.FIELD)
public @interface Autowired { }

public class Container {
    public static Object create(Class&lt;?&gt; clazz) throws Exception {
        Object obj = clazz.getDeclaredConstructor().newInstance();
        for (Field f : clazz.getDeclaredFields()) {
            if (f.isAnnotationPresent(Autowired.class)) {
                f.setAccessible(true);
                f.set(obj, create(f.getType()));   // 递归注入
            }
        }
        return obj;
    }
}</code></pre>
<p>Spring 的 <code>@Autowired</code> 本质上就是「扫描字段上的注解 → 从容器里找到实例 → 反射 set 进去」。</p>

<h2>四、注解的三个元注解</h2>
<table>
  <thead><tr><th>元注解</th><th>作用</th></tr></thead>
  <tbody>
    <tr><td><code>@Retention</code></td><td>保留到哪：SOURCE / CLASS / <strong>RUNTIME</strong></td></tr>
    <tr><td><code>@Target</code></td><td>能标在哪：TYPE / FIELD / METHOD / PARAMETER</td></tr>
    <tr><td><code>@Documented</code></td><td>是否进 javadoc</td></tr>
  </tbody>
</table>
<blockquote>自定义注解如果要在运行时通过反射读取，<code>@Retention</code> 必须写 <code>RUNTIME</code>，否则读不到，这是最常见的坑。</blockquote>

<h2>五、反射的性能与边界</h2>
<ul>
  <li>反射比直接调用慢（有方法查找和权限检查），但框架只在启动/首次调用时用；</li>
  <li><code>setAccessible(true)</code> 在 JDK 17 模块化下对某些包会受限；</li>
  <li>不要在业务的热点路径里频繁反射。</li>
</ul>

<h2>六、小结</h2>
<ul>
  <li>Class 对象是反射的入口；</li>
  <li>注解只是「标记」，真正干活的是读取注解的代码；</li>
  <li>Spring / MyBatis / Jackson 的「自动」都建立在反射之上。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day07-jvm-memory",
    "day": "Day 07",
    "title": "JVM 内存结构与垃圾回收：一次 OOM 之后的补课",
    "date": "",
    "tags": ["JavaSE", "JVM"],
    "summary": "堆、栈、方法区、程序计数器的作用，对象存活判定，常见 GC 算法与分代回收，OOM 排查思路。",
    "body": """
<p>平时写代码碰不到 JVM，直到程序报 <code>OutOfMemoryError</code> 才回头补。这篇记录内存结构和几个排查手段。</p>

<h2>一、运行时内存区域</h2>
<table>
  <thead><tr><th>区域</th><th>存什么</th><th>是否共享</th></tr></thead>
  <tbody>
    <tr><td>堆 Heap</td><td>对象实例、数组</td><td>线程共享</td></tr>
    <tr><td>虚拟机栈</td><td>局部变量、方法调用栈帧</td><td>线程私有</td></tr>
    <tr><td>本地方法栈</td><td>native 方法</td><td>线程私有</td></tr>
    <tr><td>方法区（元空间）</td><td>类元信息、常量、静态变量</td><td>线程共享</td></tr>
    <tr><td>程序计数器</td><td>当前执行的字节码行号</td><td>线程私有</td></tr>
  </tbody>
</table>

<h2>二、对象在堆里怎么放</h2>
<ul>
  <li>新对象一般进 <strong>Eden</strong>；</li>
  <li>Minor GC 后存活的对象进 <strong>Survivor</strong>（S0/S1 复制算法）；</li>
  <li>熬过多次 GC（默认 15 岁）进 <strong>老年代</strong>；</li>
  <li>大对象可能直接进老年代。</li>
</ul>

<h2>三、怎么判断对象「死了」</h2>
<p>主流用<strong>可达性分析</strong>：从 GC Roots（栈上引用、静态变量、常量等）出发，走不到的就可回收。<strong>不是引用计数</strong>——循环引用时引用计数会泄漏。</p>

<h2>四、常见垃圾回收器</h2>
<table>
  <thead><tr><th>回收器</th><th>特点</th></tr></thead>
  <tbody>
    <tr><td>Serial</td><td>单线程，适合小内存客户端</td></tr>
    <tr><td>Parallel</td><td>吞吐量优先，JDK 8 默认</td></tr>
    <tr><td>CMS</td><td>低停顿，已废弃</td></tr>
    <tr><td>G1</td><td>JDK 9+ 默认，可预测停顿</td></tr>
    <tr><td>ZGC</td><td>超低停顿，大堆场景</td></tr>
  </tbody>
</table>

<h2>五、OOM 排查思路</h2>
<pre><code># 1. 导出堆快照
jmap -dump:format=b,file=heap.hprof &lt;pid&gt;

# 2. 看 GC 情况
jstat -gcutil &lt;pid&gt; 1000

# 3. 用 MAT / VisualVM 分析 hprof，找占用最大的对象</code></pre>
<p>常见原因：</p>
<ul>
  <li>集合只增不减（缓存没设上限）；</li>
  <li>线程池队列无界，任务堆积；</li>
  <li>一次把大文件读进内存。</li>
</ul>

<h2>六、和代码直接相关的几条</h2>
<ul>
  <li>缓存一定要有容量上限和过期时间；</li>
  <li>流式处理大文件，不要 <code>readAllBytes</code>；</li>
  <li>避免在循环里反复创建大对象；</li>
  <li>关注 <code>ThreadLocal</code> 用完没 remove，会内存泄漏。</li>
</ul>
""",
})

JAVASE_POSTS.append({
    "slug": "day08-java8",
    "day": "Day 08",
    "title": "Java 8 新特性：Lambda、Stream、Optional 在业务代码里的用法",
    "date": "",
    "tags": ["JavaSE", "Java8", "Stream"],
    "summary": "函数式接口、方法引用、Stream 常用算子、Collectors 分组统计、Optional 的正确用法与误用。",
    "body": """
<p>Java 8 的语法在项目里到处都是：集合处理、DTO 转换、分组统计。这篇按「能直接用」的方式整理。</p>

<h2>一、函数式接口与 Lambda</h2>
<pre><code>// 传统写法
Comparator&lt;String&gt; c1 = new Comparator&lt;String&gt;() {
    public int compare(String a, String b) { return a.length() - b.length(); }
};

// Lambda
Comparator&lt;String&gt; c2 = (a, b) -&gt; a.length() - b.length();

// 方法引用
Comparator&lt;String&gt; c3 = Comparator.comparingInt(String::length);</code></pre>
<p>常见函数式接口：<code>Function&lt;T,R&gt;</code>、<code>Consumer&lt;T&gt;</code>、<code>Supplier&lt;T&gt;</code>、<code>Predicate&lt;T&gt;</code>。</p>

<h2>二、Stream 常用算子</h2>
<pre><code>List&lt;String&gt; names = dishes.stream()
        .filter(d -&gt; d.getStatus() == 1)      // 过滤
        .map(Dish::getName)                   // 转换
        .distinct()                           // 去重
        .sorted()                             // 排序
        .limit(10)                            // 取前 10
        .collect(Collectors.toList());        // 收集</code></pre>
<table>
  <thead><tr><th>类别</th><th>算子</th></tr></thead>
  <tbody>
    <tr><td>中间操作（惰性）</td><td>filter / map / sorted / distinct / limit / skip / flatMap</td></tr>
    <tr><td>终端操作（触发执行）</td><td>collect / forEach / count / anyMatch / reduce / findFirst</td></tr>
  </tbody>
</table>
<blockquote>没有终端操作时，中间操作一行都不会执行——这是 Stream 惰性求值。</blockquote>

<h2>三、Collectors：分组和统计</h2>
<pre><code>// 按分类分组
Map&lt;Long, List&lt;Dish&gt;&gt; byCategory = dishes.stream()
        .collect(Collectors.groupingBy(Dish::getCategoryId));

// 统计每个分类的数量
Map&lt;Long, Long&gt; count = dishes.stream()
        .collect(Collectors.groupingBy(Dish::getCategoryId, Collectors.counting()));

// 转成 Map（注意 key 重复会抛异常）
Map&lt;Long, String&gt; idToName = dishes.stream()
        .collect(Collectors.toMap(Dish::getId, Dish::getName, (a, b) -&gt; a));</code></pre>

<h2>四、Optional：别把它当判空工具</h2>
<pre><code>// 推荐：链式兜底
String name = Optional.ofNullable(user)
        .map(User::getName)
        .orElse("匿名");

// 不推荐：把 Optional 当参数类型、当字段
public void save(Optional&lt;User&gt; user) { }   // 调用方更麻烦

// 不推荐：get() 不判断
Optional.ofNullable(user).get();             // 可能 NoSuchElementException</code></pre>

<h2>五、几个真实的坑</h2>
<ul>
  <li><strong>Stream 不能复用</strong>：一个 Stream 只能消费一次，第二次抛 <code>IllegalStateException</code>；</li>
  <li><strong>parallelStream 不一定快</strong>：数据量小或涉及 IO 时反而更慢，且共享变量不安全；</li>
  <li><strong>在 stream 里修改外部集合</strong>：并发修改异常，应该用 collect 收集结果；</li>
  <li><code>Collectors.toMap</code> 遇到重复 key 会抛异常，必须给合并函数。</li>
</ul>

<h2>六、小结</h2>
<ul>
  <li>Lambda 让「行为」可以当参数传；</li>
  <li>Stream 适合「集合 → 集合」的转换与统计，别为了炫技把简单循环改复杂；</li>
  <li>Optional 只用在返回值，不要用在字段和参数。</li>
</ul>
""",
})
