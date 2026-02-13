[English README IS HERE](https://github.com/sule01u/AutorizePro/blob/master/README_en.md)

# 🧿 AutorizePro Max (参数质控 & AI 增强版 ❤️‍🔥):

### 一句话介绍工具： AutorizePro Max 是一款在原版 AutorizePro 基础上深度二次开发的 Burp 插件，新增了全参数质控、遍历赋值测试以及更智能的响应长度动态判断逻辑。

> **⚠️ 致敬原作者：本项目基于 [sule01u](https://github.com/sule01u) 大佬的 [AutorizePro](https://github.com/sule01u/AutorizePro) 项目进行二次开发。感谢原作者提供的优秀架构与 AI 分析思路。**
> 
> **🟣️ 二开增强：由 W啥都学 进行二次开发增强。**
> **二开项目地址：[https://github.com/CuriousLearnerDev/AutorizeProMax](https://github.com/CuriousLearnerDev/AutorizeProMax)**
> **原项目地址：[https://github.com/sule01u/AutorizePro](https://github.com/sule01u/AutorizePro)**

### 二开新增核心功能 🚀

- **🌟 全参数质控 (Traversal Empty)**：
    - 自动识别 **JSON** 和 **Form表单** 格式。
    - 支持 **全参数一键置空** 测试，快速验证后端是否存在参数缺失导致的逻辑漏洞。
    - 支持 **单参数遍历置空**，精准定位每一个不校验的参数。
- **🌟 参数遍历赋值修改 (Param Value Modification)**：
    - 支持自定义测试值（如 `0, 1`），自动遍历修改请求中的每一个参数并发送。
    - 适用于测试权限切换、开关逻辑等业务漏洞。
- **🌟 响应长度动态阈值判断**：
    - 除了状态码对比，新增了 **长度变化阈值** 判断逻辑。
    - 如果置空参数后响应长度发生显著变化（超过设定的字节数），插件会自动标记为 **Bypassed!**，帮助捕捉因参数缺失而泄露更多数据的场景。
- **🌟 独立配置选项卡**：
    - 新增了专门的“全参数质控”配置面板，支持黑名单设置、格式勾选、AI 分析开关等。
- **🌟 深度集成 AI 分析**：
    - 置空/赋值请求同样支持调用 AI 进行自动化风险研判。

## 🔫 使用 AutorizePro Max 插件

1. 打开配置选项卡：点击 AutorizePro -> Configuration。

2. 将第二个账户认证头复制到标有 “Insert injected header here” 的文本框中。注意：如果请求中已经包含了该头部，插件会替换现有的头部，否则会添加新头部。

3. 如果不需要进行未授权的测试（即不带任何 cookie 的请求），可以取消勾选 Check unauthenticated (默认开启未授权检测)。

4. **全参数质控测试**：
- 进入 **“全参数质控”** 选项卡。
- 勾选 **“全参数质控(遍历置空)”** 开启总开关。
- 根据需求勾选 **“支持 JSON 格式”** 或 **“支持 Form 表单”**。
- 如需测试特定值，勾选 **“参数遍历赋值修改”** 并设置测试值（如 `0,1`）。
- 在 **“参数黑名单”** 中排除不需要置空的动态参数（如 `timestamp`）。
- 如需 AI 介入判断，勾选 **“对置空/赋值请求启用 AI 分析判断”**。

5. 配置 AI 分析：
- **使用默认 API**：选择模型，填写对应 API Key，勾选"启用 AI"复选框
- **使用自定义 API**：在 URL 输入框填写自定义 API 地址（如 `http://localhost:11434/v1/chat/completions`），填写 API Key（如不需要可留空），输入模型名称，勾选"启用 AI"复选框
- AI 分析结果将展示在左侧 AI. Analyzer 列

6. 点击 AutorizePro is off 按钮启用插件，即可开始测试。

7. 在 AutorizePro 插件的左侧结果展示界面中，你将看到请求的 URL 和 对应的权限检查状态。

8. 点击左侧展示页面的某个 URL，点击右侧 Request/Resppnse Viewers Tab页，即可查看选中项的 原始 && 越权 && 未授权 测试的请求/响应，可人工查验。

###  二开效果

![](https://zssnp-1301606049.cos.ap-nanjing.myqcloud.com/img/image-20260213173209396.png)

## ⚠️ 免责声明（Disclaimer）

AutorizePro Max 仅用于 **合法授权的安全测试、教学研究与漏洞验证** 目的。使用本工具进行任何未授权的渗透测试、攻击行为或违反当地法律法规的活动，均与项目作者及贡献者无关。

使用者在运行本工具前，应确保已获得目标系统或资产所有者的明确授权。因使用本工具造成的任何直接或间接损失、法律责任或安全风险，均由使用者自行承担。

本项目仅提供技术实现与研究参考，不对工具的使用方式、测试结果或潜在风险作任何形式的保证或背书。

继续使用本工具即表示你已阅读、理解并同意本免责声明的全部内容。
