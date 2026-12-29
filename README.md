<div align="center">

# 🎡 我的游乐场

<img src="pet/pet.svg" alt="像素宠物" width="300">

五个小项目，纯静态网页，打开就能用。
无小游戏 · 无后端 · 数据只存在你自己的浏览器和仓库里

</div>

## 项目

| 项目 | 做什么 |
|---|---|
| [🐣 像素宠物](pet/) | 推代码就是喂食，近 14 天推得越多长得越大，每天凌晨自动结算 |
| [🪦 烂尾项目纪念馆](graveyard/) | 给没做完的项目立个碑，复活了自动长草；可搜索、筛选、看统计 |
| [💊 时间胶囊](capsule/) | 写给 2027 年末的自己，浏览器里加密封存，到期自动开启 |
| [🃏 2026 年终卡片](recap/) | 填几个数加五维滑杆，生成一张能保存分享的年终卡 |
| [🧨 羊年春节](spring/) | 春节倒计时、写对联、抽新年签、放烟花，链接能分享 |

## v4 说明

- 无小游戏版：只有轻互动（点宠物喂一口的动画和本机计数）
- 顶部导航：桌面品牌在左、导航在右，手机上品牌与导航居中成两行，不挤压
- 配色克制：深灰底、单色卡片、只用一处金色点缀，不堆渐变和光晕
- 各页功能：宠物状态详情（阶段 / 心情 / 成长进度）、纪念馆搜索筛选与统计、
  胶囊倒计时与复制密文、年终五维卡片、春节倒计时与抽签

## 上传和启用

1. 在 GitHub 新建一个仓库（Public），上传全部文件，保持目录结构。
   注意 `.github` 是隐藏文件夹，网页拖拽上传时容易漏掉；漏了就用 Add file → Create new file，
   文件名填 `.github/workflows/pet.yml`（和 `capsule.yml`），把内容粘进去。
2. Settings → Actions → General → Workflow permissions 选 "Read and write permissions"。
3. Settings → Pages → Source 选 "Deploy from a branch"，分支 `main`，目录 `/ (root)`。
4. Actions 页面手动运行一次"喂宠物"。

网页地址：`https://你的用户名.github.io/仓库名/`

## 把宠物挂到个人主页

在与用户名同名的仓库的 README 里加：

    ![我的宠物](https://raw.githubusercontent.com/你的用户名/仓库名/main/pet/pet.svg)

## 说明

- 宠物只统计公开仓库的推送（按北京时间，近 14 天）。3 天以下是蛋，3–7 天是幼崽，8 天以上成年。
- 时间胶囊默认 2027-12-31 开启，改 `capsule/open.mjs` 里的 `OPEN_AT`。开启后明文会提交到仓库。
- 公开仓库长期没有活动时，GitHub 可能停用定时任务，到 Actions 页面重新启用即可。
