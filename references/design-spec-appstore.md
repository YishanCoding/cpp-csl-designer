# App Store CPP 设计规格

## 画布
| 设备 | 尺寸 |
|------|------|
| iPhone 6.9" | 1290×2796px（必须）|
| iPad 13" | 2048×2732px（可选）|

## 安全区
- 顶部：180px（状态栏 + 动态岛）
- 底部：200px（Home indicator）

## 排版（基准：1290px 宽）
| 元素 | 字号 | 字体 | 颜色 |
|------|------|------|------|
| Hero 标题 | 140pt | Bebas Neue | #FFFFFF（深底）/ #000000（浅底）|
| 副标题 | 52pt | Bebas Neue | 同上 |
| Kicker | 36pt | Outfit | #FF5A11（每张唯一一处）|

## 对比度
- WCAG AA：正文 ≥4.5:1，大字 ≥3:1
- 禁止：正文放橙底（#FF5A11 对比度 3.12:1 不达标）
- Scrim：rgba(0,0,0,0.4) 线性，从底部 40% 向上（禁径向）

## Panorama 规格
- 宽图：2580×2796px → x=1290 裁切 → Screen01.png + Screen02.png

## 截图策略
- 最多 10 张：前 3 张 AI 生成（2 panorama + 1 feature），后 7 张默认截图

## 文案限制
- Promotional Text：≤170 chars（超出拒绝生成）
- CPP Name：≤30 chars
- Screenshot Headline：≤25 chars
