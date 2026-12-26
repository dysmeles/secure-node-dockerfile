# 面向 Node.js 的安全多阶段 Dockerfile

**先试用，再安装。** 只需点一下，无需安装任何东西：GitHub 会构建三个镜像并显示真实数据。

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> 仅[英文版](../../README.md)具有权威性。

## 1. 试用（3 分钟，无需安装）

1. 打开本仓库的 **Actions** 标签页。
2. 在左侧列表中选择 **launchtest**。
3. 点击 **Run workflow**，打开运行完成的记录并查看 **Summary**。

该按钮需要仓库的写入权限。没有权限时，请打开最近一次运行（测试每周一也会自动运行），或 fork 本仓库。仓库所有者、成员和协作者也可以在 issue 下评论 `/launchtest`。

### 结果（2026 年 12 月 26 日的真实运行）

| 镜像 | 下载大小 | 解压后大小 | 运行身份 | 内含 npm | 内含 apk | CVE（严重 / 高危） |
|---|---:|---:|---:|:---:|:---:|:---:|
| 经典单阶段，`node:26` | 445 MB | 1346 MB | root（UID 0） | 是 | 否 | 14 / 126 |
| 单阶段，`node:26-alpine` | 63 MB | 192 MB | root（UID 0） | 是 | 是 | 0 / 26 |
| **本仓库** | **60 MB** | **170 MB** | **非特权用户（UID 1001）** | **否** | 是 | **0 / 3** |

- **体积：** 解压后比经典镜像少 1176 MB（87%）。相比单阶段 Alpine 少 22 MB，这来自移除 npm：真正缩小镜像的主要是 Alpine。
- **安全：** 进程不以 root 运行，也无法改写自身代码；已移除 npm 和 yarn，已禁用安装脚本，并由 `tini` 处理信号。Alpine 的包管理器 `apk` 仍然保留。
- 每次运行都会重新测量；你的数字可能略有不同。

## 2. 安装与使用

需要安装 Docker。

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

示例应用在 `http://localhost:3000/health` 响应。要用于你自己的应用，请替换 `src/server.js` 和 `package.json` 中的 `build` 脚本。

## 3. 内容

| 阶段 | 作用 |
|---|---|
| `deps` | 只安装生产依赖，禁用脚本 |
| `build` | 安装开发依赖并构建到 `dist/` |
| `rootfs` | 准备系统：添加 `tini`，移除 npm 和 yarn |
| `runtime` | 从空镜像开始，复制构建结果，以用户 `nodejs` 运行 |

## 4. 局限

- 示例应用刻意做得很小；真实应用会更大。
- 安装脚本已禁用：依赖安装脚本的原生模块（例如 `bcrypt`）可能需要调整才能工作。
- 这能降低风险，但不能保证安全：请扫描最终镜像并及时更新基础镜像。
- 安全问题：见 [SECURITY.md](../../SECURITY.md)。

## 许可证

[MIT](../../LICENSE)：你可以使用、修改和分发本项目，包括商业用途，但须保留版权声明和许可证文本。
