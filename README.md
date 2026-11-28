# 阿弥陀寺网站 (Amitabha Temple, Sydney)

纯静态多页网站（HTML + CSS），无需构建，可直接发布到 GitHub Pages。

## 页面
`index.html` 首页 · `about.html` 寺院简介 · `dharma.html` 净土法门 · `schedule.html` 共修时间 · `news.html` 公告 · `visit.html` 交通联系 · `donate.html` 功德供养 · `404.html`

## 如何编辑
- 用任意文本编辑器打开对应 `.html` 直接修改文字。
- 黄底标记的 `[待确认…]` 是待填内容，填好后删去 `class="todo"` 即可去掉黄底。
- 颜色、字体在 `css/style.css` 顶部的 `:root` 变量中修改。
- 页眉导航与页脚在每个页面里各有一份，新增页面时请同步修改。

## 功德捐款二维码
1. 把真实收款码图片命名为 `donate-qr.png`，放入 `assets/`，并把 `donate.html` 中 `assets/donate-qr.svg` 改为 `assets/donate-qr.png`；
2. 或用 `tools/make_qr.py` 根据收款链接生成 SVG。
当前 `assets/donate-qr.svg` 只是占位图，**不是可用的收款码**，上线前务必替换并实际扫码测试。

## 发布到 GitHub Pages
1. 新建仓库（如 `amitabha-temple`），把本文件夹全部内容上传到仓库根目录；
2. 仓库 Settings → Pages → Source 选 `Deploy from a branch`，Branch 选 `main` / `(root)`，保存；
3. 几分钟后访问 `https://<用户名>.github.io/<仓库名>/`。
   如需自定义域名，在 Pages 设置中填写，并添加 `CNAME` 文件。
