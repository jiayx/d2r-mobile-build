# d2r-mobile 构建工作流

本项目通过 GitHub Actions 从 [d2r-mobile](https://github.com/jhaizhou-ops/d2r-mobile) 的上游正式版源码构建并发布 iOS、macOS 和 Apple TV（tvOS 实验版）安装包，也提供可复用的构建工作流。

[English](README.md) | [简体中文](README.zh-CN.md)

从[本项目的 Releases](https://github.com/jiayx/d2r-mobile-build/releases) 下载适合设备的安装包和配套资源。下文按 iOS、macOS 和 Apple TV 说明安装方法。

## iOS 下载和使用

本次发布使用 Switch 1.0.34.0（PC 3.3.94012）的游戏文件。

打开 [iOS Release](https://github.com/jiayx/d2r-mobile-build/releases/tag/v2.3.9-build.29.1)，在 **Assets** 中按系统版本选择 IPA。

| 文件 | 用途 |
|---|---|
| `D2RMobile-<版本>-build.<运行编号>.<尝试次数>.ipa` | iOS 26 及以上 |
| `D2RMobile-<版本>-build.<运行编号>.<尝试次数>-ios18.ipa` | iOS 18–25 |
| `SHA256SUMS.txt`、`build-report.json` | 校验值与构建详情 |

从资源 Release 下载 [Data](https://github.com/jiayx/d2r-mobile-build/releases/tag/data-3.3.94012-97a2ada74145114ff8364bdc51a756408ef0c6d332e58fefe68eb0ee2b7c4a31)；A14–A16 设备还需 [Legacy Device Pack](https://github.com/jiayx/d2r-mobile-build/releases/tag/legacy-3.3.94012-3e82ab6dec4dee197c05cfc558f60d794e62394f4d843c908c2b91837fa6f9ce)。请用附件 SHA-256 校验文件。应用下载不包含这些资源。

资源包：

| 压缩包 | 下载大小 | 用途 |
|---|---|---|
| `D2R-Mobile-Resources.zip.001`、`.002`、`.003` | 合计 5.42 GB | 所有支持设备均需导入的 Data，解压后为包含 18 个 `.data` 文件的 `D2R Mobile Resources` 文件夹 |
| `Legacy-Device-Pack.zip` | 1.02 GB | A14–A16 设备需要的补充贴图，解压后为 `Legacy Device Pack` 文件夹 |

1. 使用 [Sideloadly](https://sideloadly.io/)、[iloader](https://iloader.app/)、[AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) 或 [SideStore](https://sidestore.io/) 签名安装 IPA，安装后先打开一次应用。
2. 从上方资源 Release 下载 Data，或复用已有的配套 Data。分卷形式需备齐全部 `.001`、`.002`、`.003`，用支持分卷的解压工具打开 `.001`，将解压得到的整个 `D2R Mobile Resources` 文件夹拷到“文件”App →“我的 iPhone”→“D2R Mobile”；也可连接 Mac，在 Finder → 手机 →“文件”中拖入该应用。
3. A14–A16 设备另需匹配的 `Legacy-Device-Pack.zip`，解压后将整个 `Legacy Device Pack` 文件夹与资源文件夹并排导入。A17 Pro 及更新芯片、M 系列 iPad 使用标准 Data。

   在“文件”App →“我的 iPhone”→“D2R Mobile”中，两个文件夹应处于同一级：

   ```text
   D2R Mobile/
   ├── D2R Mobile Resources/
   └── Legacy Device Pack/
   ```

4. 拷贝完成后回到应用，若停在资源提示页，点击“重试”，应用会自动检测并加载资源。IPA 已包含预编译 Metal 着色器。

IPA 携带 `com.apple.developer.kernel.increased-memory-limit` 的 ad-hoc 权限请求。重签工具需为 App ID 开启该能力，并在最终签名和描述文件中保留它；免费账号也可通过支持该能力的工具使用，具体取决于工具和版本。

设备要求：A14 / M1 及更新芯片，至少 6 GB 内存。

在 M1 iPad 的 LiveContainer 中运行时，若弹出角色起名键盘导致崩溃，可尝试 `-ios18.ipa` 兼容版；它也能在 iPadOS 26 及以上运行。

### 更新 IPA

从本项目的新版 iOS Release 下载对应 IPA。更新 IPA 时备份存档，保持应用标识一致并覆盖安装，已导入的相同 Data 和 Legacy 可继续使用。

## macOS 下载和使用

打开 [macOS Release](https://github.com/jiayx/d2r-mobile-build/releases/tag/v2.3.9-build.28.2-macos)，在 **Assets** 中按系统版本选择 ZIP。

| 文件 | 用途 |
|---|---|
| `D2RMobile-<版本>-build.<运行编号>.<尝试次数>-macos26.zip` | macOS 26 及以上的 Apple 芯片 Mac，内含 `D2R Mobile.app` |
| `D2RMobile-<版本>-build.<运行编号>.<尝试次数>-macos15.zip` | macOS 15–25 的 Apple 芯片 Mac，内含 `D2R Mobile M3.app` |
| `Mac-SHA256SUMS.txt`、`macos-build-report.json` | 校验值与构建详情 |

1. 解压 ZIP，将 `.app` 拖入“应用程序”。
2. 下载 [Data](https://github.com/jiayx/d2r-mobile-build/releases/tag/data-3.3.94012-97a2ada74145114ff8364bdc51a756408ef0c6d332e58fefe68eb0ee2b7c4a31)，或复用已有匹配的资源。若持有全部三个 `D2R-Mobile-Resources.zip` 分卷，打开 `.001` 解压，将整个 `D2R Mobile Resources` 文件夹放在固定位置，例如自己的“游戏”文件夹。保留 `data` 内的 `build_manifest.psv` 和 18 个 `.data` 文件。已有的 iOS 资源文件夹符合下方结构时，也可直接复用：

   ```text
   D2R Mobile Resources/
   └── data/
       ├── build_manifest.psv
       ├── 00-00000000.data
       └── …（其余 17 个 .data 文件）
   ```

   若已有资源目录缺少 `build_manifest.psv`，请重新解压已有的完整匹配资源包；不完整的目录不能直接使用。
3. 从“应用程序”打开 App。若系统提示无法验证开发者，进入 **系统设置 → 隐私与安全性 → 仍要打开**，再确认“打开”。详见 Apple 的[打开可信应用说明](https://support.apple.com/zh-cn/102445)。
4. 应用提示选择资源时，选择包含 `data` 的整个 **`D2R Mobile Resources`** 文件夹。应用会记住这个位置，包内已包含预编译 Metal 着色器。

### 更新 macOS 应用

退出应用并备份存档。从新版 macOS Release 按原先使用的 macOS 26 版或 macOS 15 版下载对应 ZIP，解压后用新 `.app` 替换“应用程序”中的原应用。

保持资源文件夹的位置不变，游戏资源版本未变时可继续复用已有 Data。macOS 15 版使用独立存档目录，可与 macOS 26 版并存。

## Apple TV（实验性）

下载 [Apple TV 安装包](https://github.com/jiayx/d2r-mobile-build/releases/tag/v2.3.9-build.7.1-tvos)中的设备 IPA 和配套 overlay，并按[安装和资源导入说明](docs/TVOS.md)操作。面向第三代 Apple TV 4K（A15）、tvOS 26+，需要扩展手柄。未进行真机测试；存档位于系统可清理的 Caches。

## 用模板自行构建

工作流默认使用 [d2r-mobile](https://github.com/jhaizhou-ops/d2r-mobile) 最新正式 Release 的源码。

1. 点击 [Use this template](https://github.com/jiayx/d2r-mobile-build/generate)，创建自己的私有仓库。
2. 在新仓库的 **Actions** 中选择 **Build IPA**（iOS）或 **Build macOS**，点击 **Run workflow**，将对应平台的 JSON 粘贴到 **`prepared_input`**：

   **Build IPA（iOS）**

   ```json
   {
     "url": "https://github.com/jiayx/d2r-mobile-build/releases/download/ios-shader-refresh-v1-a84cc45c3da14e5702c7657d4163f8ad358e57ee6ebc19b89c99c92b6836f95e/D2RMobile-Prepared.zip",
     "sha256_url": "https://github.com/jiayx/d2r-mobile-build/releases/download/ios-shader-refresh-v1-a84cc45c3da14e5702c7657d4163f8ad358e57ee6ebc19b89c99c92b6836f95e/Prepared-SHA256SUMS.txt"
   }
   ```

   **Build macOS**

   ```json
   {
     "url": "https://github.com/jiayx/d2r-mobile-build/releases/download/macos-shader-refresh-v1-76ee9210b6f6024cecdb1b53437d9d47a3d8ac2b2705e60a80e4949383ec1f86/D2RMobile-MacPrepared.zip",
     "sha256_url": "https://github.com/jiayx/d2r-mobile-build/releases/download/macos-shader-refresh-v1-76ee9210b6f6024cecdb1b53437d9d47a3d8ac2b2705e60a80e4949383ec1f86/MacPrepared-SHA256SUMS.txt"
   }
   ```

   预处理包通过带版本标识的 GitHub Release 发布。日常更新复用这些包；仅当构建提示所选上游源码需要新输入时，再更换预处理包。

   预处理包大小：iOS 约 **287 MB**，macOS 约 **292 MB**。

3. 点击 **Run workflow**，完成后从 **Releases** 下载安装包。

- 测试开发代码：`source_ref` 填 `main`、其他分支、标签或提交。
- 测试自己的修改：`source_repository` 填自己的 Fork，`source_ref` 填对应分支。私有源码仓库另配置 **`SOURCE_TOKEN`** Secret，授予该源码仓库 Contents 只读权限。

需要自行准备输入时，见[生成 iOS 预处理包](docs/PREPARED_INPUT.zh-CN.md#生成-ios-预处理包)或 [生成 macOS 预处理包](docs/MACOS_PREPARED_INPUT.zh-CN.md#生成-macos-预处理包)。

自行构建 tvOS 的步骤和预处理输入（约 226 MB）见 [Apple TV 构建说明](docs/TVOS.md#build--构建)。
