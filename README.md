# ProShock 4 产品说明书

独立产品说明书仓库，挂载于主工程 `host_tools/product-manual`。
使用 **Sphinx + sphinx-rtd-theme + MyST Markdown**：Read the Docs 经典侧栏、中文界面与站内搜索。
部署为纯静态 HTML，不需要运行后端，也不依赖固件或 Portal 仓库。

## 本地预览

推荐 Python 3.12，与 CI 和 Read the Docs 构建环境一致。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --bind 127.0.0.1 --directory _build/html
```

浏览器打开 <http://localhost:8000>；英文版位于 <http://localhost:8000/en/>。每页顶部可切换到对应语言页面。
中文源文件位于 `docs/*.md`，英文源文件位于 `docs/en/*.md`，图片共用。编辑后运行 `python build.py` 同时构建两种语言。
`docs/index.md` 中的 `toctree` 决定侧栏顺序；新增章节时将文件名加入目录。
当前包含“小板”、“摇杆”、“排线”、“陀螺仪（选装）”、“外置ADC（选装）”、“OLED（选装）”和“固件升级与恢复”。说明书按产品实拍和编写指导逐步补充。

依赖完整锁定在 `requirements.txt`。更新依赖时执行
`uv pip compile requirements.in --python-version 3.12 -o requirements.txt`，然后重新检查构建与搜索。

## Vercel 部署

沿用 ProShock 已有的 Vercel 账号，但使用独立项目 **proshock-manual**。
项目已于 2026-10-22 部署，默认地址为 <https://proshock-manual.vercel.app/>。
自定义域名 `docs.proshock.pro` 已绑定项目；首次发布时仍需在阿里云 DNS 添加
`A docs → 76.76.21.21`，记录生效后检查 HTTPS。英文版位于 `/en/`。
主题与托管平台独立，Vercel 上也保留 Read the Docs 外观。

先按上面的步骤构建，再仅上传 `_build/html` 目录：

```sh
vercel deploy _build/html --project proshock-manual --scope hlwdztr-6808s-projects --yes
```

项目已经创建；重建环境时可先用 `vercel project add proshock-manual --scope hlwdztr-6808s-projects` 创建项目。
静态目录无需 Install Command 或 Build Command。
检查返回的预览 URL：目录、章节跳转、搜索、移动端，以及 CSS/JS 是否正常。
确认后，使用同一份构建发布生产：

```sh
vercel deploy _build/html --prod --project proshock-manual --scope hlwdztr-6808s-projects --yes
```

在该项目 Domains 中添加 `docs.proshock.pro`，按 Vercel 当时显示的 DNS 记录配置，
待验证与 HTTPS 签发完成后检查域名。不要复用 Portal 的 `proshock-config` 项目。

当前 GitHub Actions 只构建、检查并上传 HTML artifact，**不会自动部署**。
Git push 本身不发布 Vercel；上述流程采用本地构建后发布静态目录。
说明书对外上线时，即使 GitHub 源码仓库私有，发布的页面内容也可公开访问，具体访问限制以 Vercel 项目设置为准。

## 可选：Read the Docs 托管

仓库根目录已提供 `.readthedocs.yaml`，使用 Python 3.12 构建中文，并在 post_build 中构建 `/en/` 英文版。
两种语言分别使用中文和英文搜索索引、主题界面；部署时上传完整 `_build/html` 目录。

1. 登录 Read the Docs 并连接 GitHub，导入 **HelloWorldZTR/proshock-manual**，而非固件主仓库。
2. 选择默认分支 `main`、文档语言 Chinese，使用仓库中的配置文件。
3. 执行首次构建，检查 `latest` 版本和 webhook；后续提交由集成触发构建。
4. 需要固定版本时推送相应标签，并在 Versions 中激活；不要将持续更新的 `latest` 当作固定发布版。
5. 若使用自定义域名，在 Domains 中添加域名并按平台提供的 DNS 目标配置。

Read the Docs Community 用于公开开源项目；私有 Git 仓库需要 Read the Docs Business。
当前仓库保持私有，不能直接当作 Community 项目导入。
如选择 Community，先单独评估文档源码公开与许可，再调整仓库可见性。

官方资料：

- [主题配置](https://sphinx-rtd-theme.readthedocs.io/en/stable/installing.html)
- [Read the Docs 构建配置](https://docs.readthedocs.com/platform/stable/config-file/v2.html)
- [Read the Docs 私有仓库](https://docs.readthedocs.com/platform/stable/guides/creating-project-private-repository.html)
- [Vercel CLI 部署](https://vercel.com/docs/cli/deploy)

## 子模块维护

主工程首次获取：

```sh
git submodule update --init host_tools/product-manual
```

先在本仓库提交并推送，再在主工程提交新的子模块指针。不要在两个仓库重复维护说明书内容。
主工程旧 `docs/user-guide.md` 暂时保留作为历史参考；新的产品说明书维护在此仓库。
