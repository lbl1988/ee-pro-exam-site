# 静态部署

网站由仓库根目录的 `index.html`、`resources-2026.js` 和 `auth.js` 构成，无需构建、Node.js、数据库或应用服务器。Tailwind CSS、Font Awesome、B 站视频和外部资料需要网络连接。

## Render

可以使用仓库中的 `render.yaml` 创建 Render Blueprint，连接仓库并选择要部署的分支。也可以手动创建 Static Site，Build Command 填写 `true`，Publish Directory 填 `.`，不需要环境变量。推送后可在 Render 查看部署状态和网站地址。

Blueprint 只定义服务配置；首次创建服务仍需要在 Render 控制台连接仓库并确认部署。

## 其他静态托管

将仓库根目录作为发布目录，构建命令留空。也可以只上传 `index.html`、`resources-2026.js` 和 `auth.js` 到同一目录。适用于 Netlify、Cloudflare Pages、对象存储或普通静态文件服务器。

## 本地预览

在仓库根目录运行 `python3 -m http.server 3000`，然后访问 `http://localhost:3000`。也可以直接打开 `index.html`，但浏览器对本地文件的存储行为可能不同。

账户、笔记、进度和心得仅存于当前浏览器，不会同步或公开给其他用户。账户不是安全认证，请勿使用真实密码。清除浏览器数据会导致这些内容丢失。
