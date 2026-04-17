# SwiftDub: Local TTS Voiceover Lab

SwiftDub 是一个专为视频配音设计的本地 AI 配音工作台，集成了 **Kokoro** (轻量级高质量 TTS) 和 **CosyVoice** (多语言、高质量克隆 TTS)。

本项目旨在提供一个稳定、可本地运行且支持 Docker 的配音方案，并具备音频标准化功能。

## 1. 功能特性

- **Kokoro Quick Draft**: 快速生成英文（及实验性中文）配音，适用于初稿。
- **CosyVoice Production**: 提供高质量的多语言合成与声音克隆（3s 极速复刻、跨语种复刻等）。
- **统一 WebUI**: 使用 Gradio 构建的 Web 界面，方便直观操作。
- **音频标准化**: 自动将生成的音频统一为 -16 LUFS 响度。
- **双模启动**: 支持通过 `uv` 本地运行或 `docker-compose` 一键部署（支持 GPU 加速）。

## 2. 目录结构

```text
.
├── app/                  # WebUI 与核心逻辑
├── scripts/              # 环境检查、测试、下载与运行脚本
├── input_text/           # 待配音文本暂存
├── outputs/              # 音频输出目录
│   └── normalized/       # 标准化后的音频
├── voices/               # 参考音频存放处
├── models/               # 模型存放处
│   └── cosyvoice/        # CosyVoice 模型
├── vendor/               # 第三方库源码
│   └── CosyVoice/        # CosyVoice 官方仓库
├── Dockerfile            # 主 WebUI Docker 镜像配置
├── Dockerfile.cosyvoice  # CosyVoice 服务 Docker 镜像配置
├── docker-compose.yml    # Docker Compose 配置文件
├── README.md             # 本文档
└── pyproject.toml        # 项目依赖配置
```

## 3. 环境要求

- **操作系统**: Ubuntu 22.04+ / WSL2 (推荐) / macOS
- **Python**: 3.10+
- **工具**: 
  - `uv` (现代 Python 包管理器)
  - `docker` & `docker-compose` (可选，推荐用于 CosyVoice)
  - `ffmpeg`, `espeak-ng`, `sox` (系统级音频库)

### 系统依赖安装 (Ubuntu/WSL2)

```bash
sudo apt update
sudo apt install -y git curl wget build-essential ffmpeg sox libsox-dev espeak-ng unzip
```

## 4. 本地运行 (使用 uv)

### 4.1 初始化环境
```bash
uv sync
```

### 4.2 下载模型
```bash
uv run python scripts/download_models.py
```

### 4.3 运行统一 WebUI (主服务)
```bash
bash scripts/run_local_webui.sh
```
访问地址: [http://localhost:7860](http://localhost:7860)

### 4.4 运行 CosyVoice 独立服务 (如需)
```bash
bash scripts/run_cosyvoice_service.sh
```
访问地址: [http://localhost:50000](http://localhost:50000)

## 5. Docker 运行 (推荐)

### 5.1 基础启动 (CPU)
```bash
docker compose up --build -d
```

### 5.2 GPU 加速启动
```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up --build -d
```

### 5.3 容器管理
- **查看日志**: `docker compose logs -f`
- **停止服务**: `docker compose stop`
- **重启服务**: `docker compose restart`

## 6. 使用指南

### 6.1 Kokoro Quick Draft
1. 在 Tab "Kokoro Quick Draft" 输入文本。
2. 选择语言（a 为美式英语，z 为中文）。
3. 点击 "Generate"，音频将保存至 `outputs/`。

### 6.2 CosyVoice Production
由于 CosyVoice 依赖较重，推荐使用其独立 WebUI（端口 50000）。
1. 确保已运行 `scripts/run_cosyvoice_service.sh` 或启动了 Docker 容器。
2. 在浏览器打开 `http://localhost:50000`。
3. 可选择“预训练音色”或“3s极速复刻”模式。

### 6.3 音频标准化
在 "Audio Normalize" Tab 上传音频，或使用脚本：
```bash
bash scripts/normalize_voiceover.sh outputs/your_audio.wav
```

## 7. 常见问题 (FAQ)

- **espeak-ng 缺失**: Kokoro 需要 espeak-ng 来处理音素。请确保 `sudo apt install espeak-ng`。
- **GPU 不可用**: 
  - 检查 `nvidia-smi` 是否正常工作。
  - Docker 运行需要安装 `nvidia-container-toolkit`。
- **Hugging Face 下载失败**: 脚本使用 `huggingface-hub`。若网络受限，可设置环境变量 `export HF_ENDPOINT=https://hf-mirror.com`。
- **中文合成问题**: Kokoro 的中文支持取决于 `kokoro` 库的版本和对应的语音权重。如果中文效果不佳，请优先使用 CosyVoice。
- **WSL2 无法访问**: 如果在 Windows 浏览器无法访问 WSL2 里的服务，请尝试使用 WSL2 的 IP 地址，或确保端口映射正确。

## 8. 商用与合规

- **声音授权**: 请只使用您自己录制或已获得明确书面授权的参考音频。
- **合规声明**: 严禁利用本项目克隆未经本人授权的声音（如明星、政治人物等）。
- **License**: 本项目代码遵循 MIT 协议，但集成的 Kokoro 和 CosyVoice 权重遵循其各自官方协议，请在使用前自行确认。

---
**SwiftDub - 让 AI 配音更简单、更高效。**
