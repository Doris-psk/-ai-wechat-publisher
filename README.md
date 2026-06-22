# AI WeChat Publisher — 自动化公众号排版发布工具

> 飞书内容 → 微信公众号草稿箱，一键达达，全程 AI 自主完成。

本工具基于 [xiaohuailabs/xiaohu-wechat-format](https://github.com/xiaohuailabs/xiaohu-wechat-format) 进行了优化和增强。

## 特色

- **30 套主题** —— 独立风格、精选风格、模板系列三大类别
- **AI 主题推荐** —— 根据文章类型自动推荐最合适的排版风格
- **多模板封面生成** —— 科技、温馨、商务多套封面模板
- **一键发布** —— 排版 + 封面 + 推送草稿箱全自动化
- **Lark/飞书集成** —— 支持飞书文档、妙记、知识库内容直接导入

## 快速上手

### 安装依赖

```bash
pip install markdown requests Pillow
```

### 配置

```bash
cp config.example.json config.json
# 编辑 config.json 填入微信 AppID 和 AppSecret
```

### 使用

```bash
# 排版+发布一键完成
python scripts/publish.py --input article.md --theme bytedance --cover cover.png

# 只排版不发布
python scripts/format.py --input article.md --theme terracotta

# 开启画廊模式选主题
python scripts/format.py --input article.md --gallery
```

## 主题推荐

| 文章类型 | 推荐主题 |
|---------|---------|
| 科技 AI 干货 | 字节蓝、GitHub |
| 亲子教育温馨 | 赤陶、日落、咖啡 |
| 文化深度品牌 | 中国风、报纸、杂志 |
| 活动社交活力 | 运动、薄荷 |
| 创意艺术设计 | 包豪斯、暗夜 |

---

*基于 [xiaohuailabs/xiaohu-wechat-format](https://github.com/xiaohuailabs/xiaohu-wechat-format) 优化增强，感谢原作者的开源贡献*
