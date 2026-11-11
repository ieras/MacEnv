# AppIcons

MacEnv 用到的全部图标：**源文件** + **128×128 渲染图** + **圆角展示图块**，以及 README 使用的界面截图。

```
AppIcons/
├── README.md
├── svg/          源文件，从 MacEnv/Assets.xcassets/*.imageset 原样复制，未做任何改动（nvm / fnm 是栅格 PNG）
├── png/          128×128 渲染图，每个图标两张：亮色版（白底）+ 暗色版（深底）
├── tile/         96×96 展示图块：圆角方形轮廓 + 图标 + 名字，根 README 图标墙直接引用
└── screenshots/  亮色主题两张、暗色主题两张，以及菜单栏图标与托盘菜单截图
```

> 下面这张表是**放大看**用的：每个图标 128 px、一屏只放几个。
> 要一眼看全，看根目录 README 的「图标」一节（38 个图标 × 明暗两套，每张图块独立）。
> 图标墙 HTML 由 `scripts/gen-appicons-tiles.py` 同步生成：每行 N 个 `<img>` 写 `width="99/N%"`，
> 标签紧挨不留空白，GitHub 会保留百分比宽度，一行恒定铺满且不换行。
> 图块的圆角方形轮廓是**烘焙进 PNG 的**，不是 CSS —— GitHub 的 HTML sanitizer 会剥掉 `style` 属性
> （`html-pipeline` 的 `SanitizationFilter` 白名单里没有 `style`），`border-radius` 在 README 里用不了。

## 渲染参数

| 项 | 值 | 出处 |
| --- | --- | --- |
| 尺寸 | 128 × 128 | 图标按比例缩到 112 × 112 居中，四周留 8 px |
| 渲染引擎 | CoreSVG（`NSImage`） | 跟 asset catalog 同一个解码器 —— 所见即 app 所得，不是浏览器渲染的近似效果 |
| 亮色版前景 | `#0088FF` | `NSColor.systemBlue` 浅色主题实测值 |
| 亮色版底色 | `#FFFFFF` | `AppTheme.panelBackground`（`textBackgroundColor`）浅色值 |
| 暗色版前景 | `#FFFFFF` | 深色主题下前景色由 `.blue` 换成 `.white` |
| 暗色版底色 | `#1E1E1E` | `textBackgroundColor` 深色值 |

**两种渲染方式，别混**：

- **template（绝大多数）** —— app 里走 `Image(...).renderingMode(.template)`，颜色维度被整个丢掉，
  只拿 alpha 当遮罩填主题色。所以**源 SVG 本身是彩色的也没用**，这里渲染出来的就是 app 里的样子。
- **original（Homebrew、菜单栏、nvm、fnm）** —— 保留源文件自带的硬编码配色，浅色深色各一套文件。

⚠️ **nvm / fnm 是栅格源，没有可用的 SVG。** 这两枚的品牌 logo（fnm 的 `mask` + 渐变、nvm 的 `clipPath` + `transform` 嵌套）过不了资源目录那套简化渲染器 —— 渲出来 fnm 是橙方块、nvm 是灰螺旋，所以在 asset catalog 里存的就是栅格 PNG（256@1x + 512@2x）。`AppIcons/svg/` 里放的是 `nvm.png` / `fnm.png`（跟 imageset 的 `@2x` 逐字节相同），不是 `.svg`。它们的明暗两版是同一个 logo 分别合成到白底与 `#1E1E1E` 底上 —— logo 自带中等亮度色，两边都读得清，所以**不是**两套配色。

⚠️ **源文件一律原样使用 —— 不要自己收紧 `viewBox`，也不要删 `width` / `height`。**
上游给的都是方形画布加一份内部留白，那是设计稿的取景。渲染器只拿 SVG 的**固有尺寸定长宽比**、不拿它当缩放系数，所以 `width="32"` 和 `width="1024"` 渲出来一模一样。觉得"图标看起来小了、偏了"就想去裁 viewBox 是错的 —— 按"内容贴边"收紧 viewBox 会把内容裁掉。完整规范见根目录 `AGENTS.md` 第六节。

---

## Web 服务

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **Nginx** | <img src="png/nginx-light.png" width="128"> | <img src="png/nginx-dark.png" width="128"> |

## 数据库、缓存与对象存储

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **MySQL** | <img src="png/mysql-light.png" width="128"> | <img src="png/mysql-dark.png" width="128"> |
| **MariaDB** | <img src="png/mariadb-light.png" width="128"> | <img src="png/mariadb-dark.png" width="128"> |
| **Redis** | <img src="png/redis-light.png" width="128"> | <img src="png/redis-dark.png" width="128"> |
| **PostgreSQL** | <img src="png/postgresql-light.png" width="128"> | <img src="png/postgresql-dark.png" width="128"> |
| **ClickHouse** | <img src="png/clickhouse-light.png" width="128"> | <img src="png/clickhouse-dark.png" width="128"> |
| **Qdrant** | <img src="png/qdrant-light.png" width="128"> | <img src="png/qdrant-dark.png" width="128"> |
| **Neo4j** | <img src="png/neo4j-light.png" width="128"> | <img src="png/neo4j-dark.png" width="128"> |
| **RabbitMQ** | <img src="png/rabbitmq-light.png" width="128"> | <img src="png/rabbitmq-dark.png" width="128"> |
| **Kafka** | <img src="png/kafka-light.png" width="128"> | <img src="png/kafka-dark.png" width="128"> |
| **MinIO** | <img src="png/minio-light.png" width="128"> | <img src="png/minio-dark.png" width="128"> |
| **RustFS** | <img src="png/rustfs-light.png" width="128"> | <img src="png/rustfs-dark.png" width="128"> |

## 服务治理

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **Consul** | <img src="png/consul-light.png" width="128"> | <img src="png/consul-dark.png" width="128"> |
| **etcd** | <img src="png/etcd-light.png" width="128"> | <img src="png/etcd-dark.png" width="128"> |

## 语言运行时

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **PHP** | <img src="png/php-light.png" width="128"> | <img src="png/php-dark.png" width="128"> |
| **Go** | <img src="png/go-light.png" width="128"> | <img src="png/go-dark.png" width="128"> |
| **Java** | <img src="png/java-light.png" width="128"> | <img src="png/java-dark.png" width="128"> |
| **Python** | <img src="png/python-light.png" width="128"> | <img src="png/python-dark.png" width="128"> |
| **Node** | <img src="png/node-light.png" width="128"> | <img src="png/node-dark.png" width="128"> |
| **Rust** | <img src="png/rust-light.png" width="128"> | <img src="png/rust-dark.png" width="128"> |
| **Erlang** | <img src="png/erlang-light.png" width="128"> | <img src="png/erlang-dark.png" width="128"> |

## 构建工具

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **Maven** | <img src="png/maven-light.png" width="128"> | <img src="png/maven-dark.png" width="128"> |
| **Gradle** | <img src="png/gradle-light.png" width="128"> | <img src="png/gradle-dark.png" width="128"> |

## 包管理 / 环境工具

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **Homebrew**<br><sub>original 渲染，自带双色</sub> | <img src="png/homebrew-light.png" width="128"> | <img src="png/homebrew-dark.png" width="128"> |
| **MacPorts** | <img src="png/macports-light.png" width="128"> | <img src="png/macports-dark.png" width="128"> |
| **SDKMAN** | <img src="png/sdkman-light.png" width="128"> | <img src="png/sdkman-dark.png" width="128"> |
| **nvm**<br><sub>original 渲染，栅格源</sub> | <img src="png/nvm-light.png" width="128"> | <img src="png/nvm-dark.png" width="128"> |
| **fnm**<br><sub>original 渲染，栅格源</sub> | <img src="png/fnm-light.png" width="128"> | <img src="png/fnm-dark.png" width="128"> |
| **Composer** | <img src="png/composer-light.png" width="128"> | <img src="png/composer-dark.png" width="128"> |
| **Swoole CLI** | <img src="png/swoole-light.png" width="128"> | <img src="png/swoole-dark.png" width="128"> |

## 界面图标

| 图标 | 亮色版（蓝） | 暗色版（白） |
| --- | :-: | :-: |
| **环境工具**<br><sub>侧栏「控制台」组</sub> | <img src="png/tools-light.png" width="128"> | <img src="png/tools-dark.png" width="128"> |
| **SSL 证书**<br><sub>侧栏「站点」</sub> | <img src="png/ssl-light.png" width="128"> | <img src="png/ssl-dark.png" width="128"> |
| **快捷启动**<br><sub>控制台首项</sub> | <img src="png/start-light.png" width="128"> | <img src="png/start-dark.png" width="128"> |
| **菜单栏**<br><sub>original 渲染，自带双色</sub> | <img src="png/tray-light.png" width="128"> | <img src="png/tray-dark.png" width="128"> |

---

## GVM · 三套字标

GVM 一共三套字标，前两套是我们自己的设计，第三套是上游原版素材。都比其他图标多渲染了几个变体。

### 第一套 · 矢量字标（app 正在用）

`svg/gvm.svg` —— 纯路径画的圆角字标，方形画布 486.1 × 486.1，单色剪影。
app 里走 `GvmIcon` 的 template 渲染，浅色蓝、深色白自动跟主题。

| 亮色版（蓝） | 暗色版（白） |
| :-: | :-: |
| <img src="png/gvm-light.png" width="128"> | <img src="png/gvm-dark.png" width="128"> |

### 第二套 · 字体字标（2 个色彩版 + 1 个单色版）

`svg/gvm-wordmark-color-light.svg` / `gvm-wordmark-color-dark.svg` / `gvm-wordmark-solid.svg`
—— 用 `Arial Black` 拼的字（三条 `rect` 速度线 + `<text>G</text>` + `<text>vm</text>` + 绿点），
方形画布 333 × 333。**色彩版自带配色**，速度线和 G 是蓝的、绿点固定 `#91D300`；深色版把 vm 转白。

**色彩版**

| 亮色版（蓝 G + 绿点） | 暗色版（蓝 G + 白 vm + 绿点） |
| :-: | :-: |
| <img src="png/gvm-wordmark-color-light.png" width="128"> | <img src="png/gvm-wordmark-color-dark.png" width="128"> |

**单色版**

| 亮色版（蓝） | 暗色版（白） |
| :-: | :-: |
| <img src="png/gvm-wordmark-solid-light.png" width="128"> | <img src="png/gvm-wordmark-solid-dark.png" width="128"> |

> 单色版没有绿点（原设计就没有），所以 template 渲染出来是一整块纯色。

### 第三套 · 渐变原版字标（上游素材）

`svg/gvm-logo-light.svg` / `gvm-logo-dark.svg` —— 上游原版字标，**横向 502 × 224**。
G 和三条速度线是 teal 渐变（`#70E5E7` → `#1BB6D4`），vm 跟主题走：
浅色版深灰 `#3C3C43`，深色版近白 `#EBF7FF`。original 渲染，自带配色。

| 亮色版（深灰 vm） | 暗色版（近白 vm） |
| :-: | :-: |
| <img src="png/gvm-logo-light.png" width="128"> | <img src="png/gvm-logo-dark.png" width="128"> |

> 宽高比 2.24 : 1，塞进方形画布后上下留白多 —— 是比例决定的，不是渲染问题。
> 要它撑满，得先做方形化重排（或改用上面两套方画布的设计）。

---

## 备注

- 图标在 app 里显示尺寸是 **22 × 22 pt**，128 px 是放大看细节用的。
- 有几个图标**在 app 里就是"糊成一团"的**，不是渲染坏了 —— SDKMAN、Composer 这类官方 logo
  细节密度高，压成单色剪影后本来就只剩个轮廓。要改就得单独重构几何（像 Homebrew 那样），
  不能靠换渲染方式解决。
- `svg/` 里的文件是**只读参考**（含 nvm / fnm 那两份栅格 PNG）。真正生效的是
  `MacEnv/Assets.xcassets/*.imageset/`，改图标要改那边，别改这里。
