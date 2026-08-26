# test-dev-portfolio（测开入门项目）

这是一个**测开入门项目**，覆盖 **UI 自动化（Playwright + pytest）** 和 **接口自动化（requests + pytest）** 两条线，专门给想转测开 / 补简历项目的同学练手。

- **UI 线**：打开 SauceDemo 网站，自动测“登录成功 / 登录失败”两个场景，生成可视化报告。
- **接口线**：用自研 `ApiClient` 对免费 REST API 做“查询 / 列表 / 创建 / 参数化 / 性能基线”的自动化用例——**纯 Python，不用装浏览器，今天就能跑出绿色结果**。

---

## 一、GitHub 小白扫盲（先看这段）

GitHub 本质就是**“代码网盘 + 公开简历”**。别人能搜到你的账号、看到你写了什么项目——
所以对找工作来说，**有一个持续更新的 GitHub 比空着强一百倍**。

几个你马上要用的词，用大白话讲：

| 词 | 大白话 | 类比 |
|---|---|---|
| Repository（仓库/repo） | 一个项目文件夹 | 一个 U 盘 |
| Star | 收藏别人的项目 | 点个赞 |
| Fork | 把别人项目复制一份到自己账号 | 复印一份带走 |
| Clone | 把网上的项目下载到自己电脑 | 把 U 盘拷回家 |
| Commit | 给本地改动拍个快照，写句“我改了啥” | 存个档并写备注 |
| Push | 把你的快照上传到 GitHub | 把 U 盘递回网盘 |
| Pull Request（PR） | 你改好了，申请“把我的改动合并进原项目” | 交作业请老师批 |
| Issue | 项目里的问题 / 待办 | 便利贴 |

> 现在你**不用管 Fork / PR**（那是以后给大项目贡献用的）。
> 你当前目标只有一个：**把自己的项目 Push 到 GitHub 上，有个能点的链接**。

---

## 二、本地把项目跑起来（验证它能用）

> 下面所有命令在 **项目目录里** 的终端执行。
> 打开终端：在 `D:\software\test-dev-portfolio` 文件夹里按住 Shift 右键 → “在此处打开终端”。

```bash
# 1. 建一个独立的 Python 环境（避免把你其他项目搞乱）
python -m venv venv
# 激活环境（Windows）
venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 安装 Playwright 需要的浏览器（只装一次）
playwright install chromium

# 4. 跑测试！应该看到 3 个用例全过
pytest
```

跑完会在 `reports/report.html` 生成一份好看的报告，浏览器打开就能看。

### 只想最快看到绿色结果？先跑接口测试（不用装浏览器）

接口模块是纯 Python + `requests`，**不需要下载浏览器**，装完依赖直接就能跑：

```bash
# 在已激活的 venv 里执行（见上方第 1、2 步）
pytest tests/test_api.py -v
```

会看到 5 个接口用例全过（单资源查询 / 列表查询 / 创建 / 参数化 / 性能基线）。建议今天先把这个跑通，拿到第一个能讲的“成果”。

---

## 三、把项目推到 GitHub（照抄这 6 步）

### 第 1 步：去 GitHub 网站建个空仓库
- 打开 https://github.com ，登录（没有就注册，用户名尽量正式点，比如拼音）。
- 点右上角 **“+” → New repository**。
- Repository name 填：`test-dev-portfolio`
- 其他**全默认**，尤其**不要**勾 “Add a README file”（我们本地已经有了）。
- 点 **Create repository**。

### 第 2 步：复制仓库地址
建好后会看到一个网址，类似：
```
https://github.com/你的用户名/test-dev-portfolio.git
```
把它复制下来（把“你的用户名”换成你真实的）。

### 第 3~6 步：在终端执行下面命令
```bash
# 进到项目目录（如果还没进）
cd D:\software\test-dev-portfolio

# 初始化本地 git 仓库（管家已经帮你做过了，没报错就跳过）
git init

# 把远端仓库地址关联到本地（把网址换成你刚才复制的）
git remote add origin https://github.com/你的用户名/test-dev-portfolio.git

# 把当前分支命名为 main（GitHub 现在的默认叫法）
git branch -M main

# 把项目里所有文件加进“待提交清单”
git add .

# 拍快照，备注写“init project”
git commit -m "init: 搭建 Playwright+pytest 自动化框架"

# 推到 GitHub！
git push -u origin main
```
第一次 push 会让你输 GitHub 账号密码（或用弹出的浏览器登录），登录完就成功了。
刷新你的 GitHub 页面，就能看到项目了。**这个链接，面试时直接发面试官。**

---

## 四、之后怎么把它变成“面试筹码”

光有一个空壳不够，按这个顺序一点点加内容，每次加完就 `git add . && git commit -m "xxx" && git push`：

1. **多加测试用例**：比如加“加购物车”“结账”的测试，体现你覆盖全。
2. **接 Allure 报告**（比 html 更专业）：pip 装 allure-pytest，改 pytest.ini。
3. **加 AI 测试模块**：项目里已经放了 `promptfooconfig.yaml`，装 `promptfoo` 跑一下，写进 README 说明你懂 AI 应用质量保障。
4. **让 CI 自动跑**：`.github/workflows/ci.yml` 已经配好，push 后去 GitHub 的 Actions 标签能看到测试自动运行——这叫“持续集成”，是测开核心能力。

**面试话术（照这个讲）：**
> “空窗期我搭了一套网页自动化框架，用 Playwright+pytest 做了 POM 分层、pytest 打标签分场景、接了 GitHub Actions 做 CI 自动回归；另外我也在学 AI 应用测试，用 promptfoo 给大模型接口写评测用例。代码都开源在 GitHub 上。”

---

## 五、目录结构（方便你理解每一块干嘛）

```
test-dev-portfolio/
├── api/               # 接口自动化：可复用的 HTTP 客户端
│   └── client.py      #   ApiClient 类（封装 requests）
├── pages/             # 页面对象（POM）：每个页面对应一个类
│   ├── base_page.py   #   所有页面的父类
│   └── login_page.py  #   登录页的封装
├── tests/             # 测试用例
│   ├── test_smoke.py  #   冒烟测试（UI）
│   ├── test_login.py  #   登录测试（UI）
│   └── test_api.py    #   接口自动化用例（5 条）
├── .github/workflows/ # CI 自动跑测试的配置
├── conftest.py        # pytest 的“前置准备”（浏览器、页面）
├── pytest.ini         # pytest 的配置（标签、报告）
├── requirements.txt   # 依赖清单
├── promptfooconfig.yaml # AI 测试示例
└── README.md          # 你正在看的说明
```
