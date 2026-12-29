# 我的游乐场

![像素宠物](pet/pet.svg)

五个小项目:像素宠物、烂尾项目纪念馆、时间胶囊、2026 年终卡片、羊年春节网页。

## 上传和启用

1. 在 GitHub 新建一个仓库(Public),上传全部文件,保持目录结构。
   注意 `.github` 是隐藏文件夹,网页拖拽上传时容易漏掉;漏了就用 Add file → Create new file,
   文件名填 `.github/workflows/pet.yml`(和 `capsule.yml`),把内容粘进去。
2. Settings → Actions → General → Workflow permissions 选 "Read and write permissions"。
3. Settings → Pages → Source 选 "Deploy from a branch",分支 `main`,目录 `/ (root)`。
4. Actions 页面手动运行一次"喂宠物"。

网页地址:`https://你的用户名.github.io/仓库名/`

## 把宠物挂到个人主页

在与用户名同名的仓库的 README 里加:

    ![我的宠物](https://raw.githubusercontent.com/你的用户名/仓库名/main/pet/pet.svg)

## 说明

- 宠物只统计公开仓库的推送(按北京时间,近 14 天)。3 天以下是蛋,3–7 天是幼崽,8 天以上成年。
- 时间胶囊默认 2027-12-31 开启,改 `capsule/open.mjs` 里的 `OPEN_AT`。开启后明文会提交到仓库。
- 公开仓库长期没有活动时,GitHub 可能停用定时任务,到 Actions 页面重新启用即可。
