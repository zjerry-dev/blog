# -*- coding: utf-8 -*-
"""Spring Boot 部分学习日志（Day 12 - Day 14）"""

SPRINGBOOT_POSTS = []

SPRINGBOOT_POSTS.append({
    "slug": "day12-springboot-intro",
    "title": "Spring Boot 入门：starter、自动配置和配置文件",
    "date": "",
    "tags": ["Spring Boot", "自动配置"],
    "summary": "为什么 Spring Boot 能「开箱即用」：starter 依赖、自动配置原理、yml 配置绑定、多环境 profile、启动流程。",
    "body": """
<p>写第一个 Spring Boot 项目时，最疑惑的是：<strong>为什么加个依赖、写个注解，Tomcat 就起来了？</strong>这篇把这件事讲清楚。</p>

<h2>一、Spring Boot 解决了什么问题</h2>
<p>以前用 Spring MVC，要手动配 <code>web.xml</code>、<code>DispatcherServlet</code>、<code>ViewResolver</code>、数据源，一个项目光配置就几百行。<strong>Spring Boot 的核心就两件事</strong>：</p>
<ul>
  <li><strong>依赖管理</strong>：starter 把一组兼容版本的依赖打包给你；</li>
  <li><strong>自动配置</strong>：根据 classpath 里有什么，自动装配对应的 Bean。</li>
</ul>

<h2>二、starter 是什么</h2>
<pre><code>&lt;dependency&gt;
    &lt;groupId&gt;org.springframework.boot&lt;/groupId&gt;
    &lt;artifactId&gt;spring-boot-starter-web&lt;/artifactId&gt;
&lt;/dependency&gt;</code></pre>
<p>它本身几乎不含代码，只是把 <code>spring-web</code>、<code>spring-webmvc</code>、<code>tomcat-embed</code>、<code>jackson</code> 等依赖聚合进来，<strong>并且版本由父 POM 统一管理</strong>，不用再操心版本冲突。</p>

<h2>三、自动配置：@SpringBootApplication 拆开看</h2>
<pre><code>@SpringBootApplication
public class SkyApplication {
    public static void main(String[] args) {
        SpringApplication.run(SkyApplication.class, args);
    }
}</code></pre>
<p>它是一个组合注解：</p>
<table>
  <thead><tr><th>注解</th><th>作用</th></tr></thead>
  <tbody>
    <tr><td><code>@SpringBootConfiguration</code></td><td>本质是 <code>@Configuration</code>，声明配置类</td></tr>
    <tr><td><code>@EnableAutoConfiguration</code></td><td><strong>开启自动配置</strong>，核心</td></tr>
    <tr><td><code>@ComponentScan</code></td><td>扫描当前包及子包的组件</td></tr>
  </tbody>
</table>
<p>自动配置的加载过程：</p>
<ol>
  <li>启动时读取 <code>META-INF/spring.factories</code>（2.7）或 <code>AutoConfiguration.imports</code>（3.x）；</li>
  <li>拿到一组自动配置类，例如 <code>DataSourceAutoConfiguration</code>；</li>
  <li>用 <code>@ConditionalOnClass</code>、<code>@ConditionalOnMissingBean</code> 等条件判断决定是否生效；</li>
  <li>生效的配置类把 Bean 注册进容器。</li>
</ol>
<blockquote>所以「引入 <code>spring-boot-starter-data-redis</code> 就自动有了 RedisTemplate」——因为条件判断发现 classpath 里有 Redis 的类。</blockquote>

<h2>四、配置文件：yml 比 properties 好在哪</h2>
<pre><code>server:
  port: 8080

spring:
  datasource:
    url: jdbc:mysql://localhost:3306/sky_take_out
    username: root
    password: 123456

sky:
  oss:
    endpoint: oss-cn-beijing.aliyuncs.com
    bucket-name: sky-takeout</code></pre>
<p>yml 有层级，重复前缀不用反复写；但<strong>冒号后必须有空格</strong>，缩进必须用空格不能用 Tab。</p>

<h2>五、把配置绑定到 Java 对象</h2>
<pre><code>@Component
@ConfigurationProperties(prefix = "sky.oss")
@Data
public class OssProperties {
    private String endpoint;
    private String bucketName;
}

// 用的时候直接注入
@Autowired
private OssProperties ossProperties;</code></pre>
<p><code>@ConfigurationProperties</code> 支持<strong>松散绑定</strong>（<code>bucket-name</code> 能绑到 <code>bucketName</code>），比 <code>@Value</code> 更适合一组配置。</p>

<h2>六、多环境 profile</h2>
<pre><code>application.yml          # 公共配置
application-dev.yml      # 开发环境
application-prod.yml     # 生产环境

# application.yml 里指定
spring:
  profiles:
    active: dev</code></pre>
<p>启动时也可以用 <code>--spring.profiles.active=prod</code> 覆盖，打包一次多处部署。</p>

<h2>七、启动流程（面试常问）</h2>
<ol>
  <li><code>SpringApplication.run</code> 创建应用上下文；</li>
  <li>准备环境（加载配置文件、系统变量）；</li>
  <li>打印 Banner；</li>
  <li>创建 <code>AnnotationConfigServletWebServerApplicationContext</code>；</li>
  <li>刷新容器：注册 Bean、执行自动配置、启动内嵌 Tomcat；</li>
  <li>发布 <code>ApplicationReadyEvent</code>。</li>
</ol>

<h2>八、小结</h2>
<ul>
  <li>starter = 依赖聚合 + 版本管理；</li>
  <li>自动配置 = 条件装配，核心是 <code>@ConditionalOnXxx</code>；</li>
  <li>一组配置用 <code>@ConfigurationProperties</code>，不要散落一堆 <code>@Value</code>；</li>
  <li>环境差异放 profile，不要把密码写死在主配置里。</li>
</ul>
""",
})

SPRINGBOOT_POSTS.append({
    "slug": "day13-springboot-web",
    "title": "Spring Boot Web 层：参数绑定、统一返回、拦截器与 JWT",
    "date": "",
    "tags": ["Spring Boot", "Web", "JWT"],
    "summary": "Controller 参数绑定方式、统一 Result 返回、参数校验、拦截器实现 JWT 鉴权、跨域与全局异常。",
    "body": """
<p>Web 层是后端最常改的地方。这篇把「请求怎么进来、参数怎么绑定、鉴权在哪一层、异常怎么统一返回」串起来。</p>

<h2>一、参数绑定的几种姿势</h2>
<pre><code>@GetMapping("/list")
public Result list(@RequestParam(required = false) String name,
                   @RequestParam(defaultValue = "1") int page) { }

@GetMapping("/{id}")
public Result detail(@PathVariable Long id) { }

@PostMapping("/save")
public Result save(@RequestBody DishDTO dto) { }        // JSON 体

@GetMapping("/export")
public void export(HttpServletResponse response) { }    // 直接写流</code></pre>
<table>
  <thead><tr><th>注解</th><th>来源</th></tr></thead>
  <tbody>
    <tr><td><code>@RequestParam</code></td><td>查询参数 / 表单</td></tr>
    <tr><td><code>@PathVariable</code></td><td>URL 路径</td></tr>
    <tr><td><code>@RequestBody</code></td><td>请求体 JSON</td></tr>
    <tr><td>无注解的对象</td><td>按字段名自动绑定查询参数</td></tr>
  </tbody>
</table>

<h2>二、统一返回结构</h2>
<pre><code>@Data
public class Result&lt;T&gt; {
    private Integer code;   // 1 成功，0 失败
    private String msg;
    private T data;

    public static &lt;T&gt; Result&lt;T&gt; success(T data) { ... }
    public static Result error(String msg) { ... }
}</code></pre>
<p>统一结构的好处：前端只需要判断 <code>code</code>，不用为每个接口写不同的解析逻辑。</p>

<h2>三、参数校验：别把校验写在 Service 里</h2>
<pre><code>@Data
public class DishDTO {
    @NotBlank(message = "菜品名称不能为空")
    private String name;

    @NotNull(message = "价格不能为空")
    @DecimalMin(value = "0.01", message = "价格必须大于 0")
    private BigDecimal price;
}

@PostMapping("/save")
public Result save(@RequestBody @Valid DishDTO dto) { }</code></pre>
<p>校验失败会抛 <code>MethodArgumentNotValidException</code>，在全局异常处理器里转成统一返回即可。</p>

<h2>四、拦截器做 JWT 鉴权</h2>
<pre><code>public class JwtTokenInterceptor implements HandlerInterceptor {
    @Override
    public boolean preHandle(HttpServletRequest req, HttpServletResponse resp, Object handler) {
        String token = req.getHeader("token");
        try {
            Claims claims = JwtUtil.parseJWT(token, secretKey);
            BaseContext.setCurrentId(Long.valueOf(claims.get("empId").toString()));
            return true;
        } catch (Exception e) {
            resp.setStatus(401);
            return false;
        }
    }
}</code></pre>
<p>注册拦截器并放行登录接口：</p>
<pre><code>registry.addInterceptor(new JwtTokenInterceptor())
        .addPathPatterns("/admin/**")
        .excludePathPatterns("/admin/employee/login");</code></pre>
<blockquote>管理端和用户端要用<strong>两套拦截器</strong>：token 的 header 名不同（<code>token</code> / <code>authentication</code>），放行路径也不同。</blockquote>

<h2>五、跨域：为什么本地联调会报 CORS</h2>
<pre><code>@Configuration
public class WebMvcConfiguration implements WebMvcConfigurer {
    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/**")
                .allowedOriginPatterns("*")
                .allowedMethods("*")
                .allowedHeaders("*")
                .allowCredentials(true);
    }
}</code></pre>
<p>浏览器同源策略拦截的是<strong>浏览器</strong>，不是服务器。小程序不受同源限制，所以只有网页端会碰到。</p>

<h2>六、全局异常处理</h2>
<pre><code>@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(BusinessException.class)
    public Result business(BusinessException e) {
        return Result.error(e.getMessage());
    }

    @ExceptionHandler(SQLIntegrityConstraintViolationException.class)
    public Result duplicateKey(SQLIntegrityConstraintViolationException e) {
        return Result.error("数据重复：" + e.getMessage());
    }

    @ExceptionHandler(Exception.class)
    public Result unknown(Exception e) {
        log.error("未知异常", e);
        return Result.error("系统繁忙");
    }
}</code></pre>

<h2>七、几个真实踩过的坑</h2>
<ul>
  <li><strong>日期参数绑定失败</strong>：<code>LocalDate</code> 要加 <code>@DateTimeFormat(pattern = "yyyy-MM-dd")</code>；</li>
  <li><strong>静态资源 404</strong>：拦截器把 <code>/doc.html</code> 也拦了，要放行；</li>
  <li><strong>@RequestBody 只能读一次</strong>：在拦截器里读了 body，Controller 就拿不到；</li>
  <li><strong>返回值是 void 又写了流</strong>：不能再 return，否则响应重复提交。</li>
</ul>
""",
})

SPRINGBOOT_POSTS.append({
    "slug": "day14-springboot-aop",
    "title": "Spring Boot 进阶：IOC、AOP、事务与自动填充",
    "date": "",
    "tags": ["Spring Boot", "AOP", "事务"],
    "summary": "IOC 与三种注入方式、Bean 生命周期、AOP 切面实现公共字段自动填充、事务传播与失效场景。",
    "body": """
<p>IOC 和 AOP 是 Spring 的两条腿。这篇用项目里的「自动填充」当例子，把 AOP 落到实处。</p>

<h2>一、IOC 与 DI</h2>
<p><strong>IOC</strong>（控制反转）：对象的创建权交给容器。<strong>DI</strong>（依赖注入）：容器把依赖塞给你。</p>
<pre><code>@Service
public class DishServiceImpl implements DishService { }

@RestController
public class DishController {
    @Autowired private DishService dishService;              // 字段注入
    // 或构造器注入（推荐）
    private final DishService dishService;
    public DishController(DishService dishService) { this.dishService = dishService; }
}</code></pre>
<blockquote>构造器注入能保证依赖不为 null、便于单元测试，Spring 官方推荐；字段注入写起来快，但隐藏依赖。</blockquote>

<h2>二、Bean 的作用域与生命周期</h2>
<table>
  <thead><tr><th>作用域</th><th>说明</th></tr></thead>
  <tbody>
    <tr><td>singleton（默认）</td><td>容器里只有一个实例</td></tr>
    <tr><td>prototype</td><td>每次获取都新建</td></tr>
    <tr><td>request / session</td><td>Web 环境</td></tr>
  </tbody>
</table>
<p>生命周期：实例化 → 属性注入 → <code>@PostConstruct</code> → 使用 → <code>@PreDestroy</code>。</p>
<blockquote><strong>单例 Bean 不要存可变状态</strong>，否则并发下会互相覆盖。</blockquote>

<h2>三、AOP：把「和业务无关但都要做」的事抽出来</h2>
<p>项目里每个表的 <code>create_time</code>、<code>update_time</code>、<code>create_user</code>、<code>update_user</code> 都要填，如果每个 Service 手写，代码会到处都是重复。</p>
<pre><code>@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
public @interface AutoFill {
    OperationType value();   // INSERT 或 UPDATE
}</code></pre>
<pre><code>@Aspect
@Component
public class AutoFillAspect {

    @Pointcut("execution(* com.sky.mapper.*.*(..)) &amp;&amp; @annotation(com.sky.annotation.AutoFill)")
    public void pt() { }

    @Before("pt()")
    public void before(JoinPoint joinPoint) throws Exception {
        Object[] args = joinPoint.getArgs();
        Object entity = args[0];
        AutoFill autoFill = ((MethodSignature) joinPoint.getSignature())
                .getMethod().getAnnotation(AutoFill.class);

        LocalDateTime now = LocalDateTime.now();
        Long userId = BaseContext.getCurrentId();

        Method setUpdateTime = entity.getClass().getMethod("setUpdateTime", LocalDateTime.class);
        setUpdateTime.invoke(entity, now);

        if (autoFill.value() == OperationType.INSERT) {
            entity.getClass().getMethod("setCreateTime", LocalDateTime.class).invoke(entity, now);
            entity.getClass().getMethod("setCreateUser", Long.class).invoke(entity, userId);
        }
        entity.getClass().getMethod("setUpdateUser", Long.class).invoke(entity, userId);
    }
}</code></pre>
<p><strong>核心要素</strong>：</p>
<ul>
  <li><code>@Pointcut</code>：切点，这里切「mapper 包下带 @AutoFill 的方法」；</li>
  <li><code>@Before</code>：在方法执行前改参数；</li>
  <li><code>joinPoint.getArgs()</code>：拿到方法参数，改完直接生效（同一个对象引用）。</li>
</ul>

<h2>四、事务：@Transactional 为什么有时不生效</h2>
<pre><code>@Transactional
public void saveWithDishes(DishDTO dto) {
    dishMapper.insert(dish);
    dishFlavorMapper.insertBatch(flavors);
}</code></pre>
<table>
  <thead><tr><th>失效场景</th><th>原因</th></tr></thead>
  <tbody>
    <tr><td>同类内部调用</td><td>绕过了代理，注解不生效</td></tr>
    <tr><td>方法不是 public</td><td>Spring 代理无法拦截</td></tr>
    <tr><td>异常被 catch 掉</td><td>没有抛出去，事务不会回滚</td></tr>
    <tr><td>抛的是受检异常</td><td>默认只回滚 <code>RuntimeException</code></td></tr>
    <tr><td>类没被 Spring 管理</td><td>new 出来的对象没有代理</td></tr>
  </tbody>
</table>
<pre><code>@Transactional(rollbackFor = Exception.class)   // 受检异常也回滚</code></pre>

<h2>五、传播行为</h2>
<table>
  <thead><tr><th>传播级别</th><th>含义</th></tr></thead>
  <tbody>
    <tr><td>REQUIRED（默认）</td><td>有事务就加入，没有就新建</td></tr>
    <tr><td>REQUIRES_NEW</td><td>挂起当前事务，自己新建一个</td></tr>
    <tr><td>NESTED</td><td>嵌套事务，可单独回滚</td></tr>
    <tr><td>SUPPORTS / NOT_SUPPORTED</td><td>有就加入 / 不要事务</td></tr>
  </tbody>
</table>

<h2>六、小结</h2>
<ul>
  <li>依赖抽象，构造器注入；</li>
  <li>AOP 用来自动填充、日志、权限，切点要写准；</li>
  <li>事务注意代理边界，内部调用不生效；</li>
  <li>受检异常要显式 <code>rollbackFor</code>。</li>
</ul>
""",
})
