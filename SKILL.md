# AI WeChat Publisher — 自动化公众号排版发布技能

把任意内容 (Markdown、纯文本、飞书文档、飞书妙记、会议纪要) 转成微信公众号兼容的排版 HTML，AI 自动理解内容结构并增强排版，可视化选择主题后一键推送到公众号草稿箱。

## Skill Description For Claude/Codex

公众号完整管线: 排版 → 封面 (可选) → 推送 (可选)。把 Markdown 文章转为微信公众号兼容的内联样式 HTML，支持纯文本输入，AI 自动补充结构和排版增强。当用户说“排版”“微信排版”“格式化文章”“format”时使用。

## 脚本目录

`{baseDir}` = 本 SKILL.md 所在目录。执行脚本时用 `{baseDir}/scripts/xxx.py` 替换为实际绝对路径。

| 脚本 | 用途 |
|------|------|
| `scripts/format.py` | 排版: Markdown → 微信兼容 HTML |
| `scripts/publish.py` | 推送: HTML → 公众号草稿箱 |
| `scripts/generate_cover.py` | 封面生成: 多模板封面 |

## 配置

首次使用需创建 `config.json` (参考 `config.example.json`):

```
{
  "output_dir": "/tmp/wechat-format",
  "settings": {
    "default_theme": "bytedance",
    "auto_open_browser": true
  },
  "wechat": {
    "app_id": "YOUR_APP_ID",
    "app_secret": "YOUR_APP_SECRET",
    "author": "作者名"
  }
}
```

## 技能指令

### 触发条件

用户说以下任意一种:
- `/format 文件路径`
- `排版这篇文章`
- `微信排版` / `发布到公众号`

### 完整工作流

#### 第 1 步: 确认文章来源
1. 文件路径 / 飞书链接 / 微信链接 / 用户口述

#### 第 2 步: AI 内容分析 + 自动套格式
- 对话/访谈 → `:::dialogue`
- 连续多图 → `:::gallery`
- 金句/提示 → `> [!important]` / `> [!tip]`

#### 第 3 步: 主题推荐
根据文章类型自动推荐:

| 文章类型 | 推荐主题 |
|---------|---------|
| 科技 AI 干货 | 字节蓝, GitHub |
| 亲子教育温馨 | 赤陶, 日落, 咖啡 |
| 文化深度品牌 | 中国风, 报纸, 杂志 |
| 活动社交活力 | 运动, 薄荷 |
| 创意艺术设计 | 包豪斯, 暗夜 |

#### 第 4 步: 排版
```bash
python3 {baseDir}/scripts/format.py --input article.md --theme <theme> --no-open
```

#### 第 5 步: 生成封面 (可选)
```bash
python3 {baseDir}/scripts/generate_cover.py --title "文章标题" --template <style>
```

#### 第 6 步: 发布 (可选)
```bash
python3 {baseDir}/scripts/publish.py --input article.md --theme <theme> --cover cover.png
```

### 主题列表 (30 套)

#### 独立风格 (9)
| 主题 | 命令值 |
|------|--------|
| 赤陶 | terracotta |
| 字节蓝 | bytedance |
| 中国风 | chinese |
| 报纸 | newspaper |
| GitHub | github |
| 少数派 | sspai |
| 包豪斯 | bauhaus |
| 墨韵 | ink |
| 暗夜 | midnight |

#### 精选风格 (7)
sports, mint-fresh, sunset-amber, lavender-dream, coffee-house, wechat-native, magazine

#### 模板系列 (14)
四种布局 (简约/聚焦/精致/醒目) × 多种配色

### 内置排版增强
- CJK 间距修复
- 加粗标点修复
- 纯内联样式
- 外链转脚注
- 多类型提示框
- 对话气泡
- 图片画廊

### 备注
- 依赖: Python markdown, requests
- IP 白名单: 发布时需将当前电脑 IP 添加到微信 IP 白名单
