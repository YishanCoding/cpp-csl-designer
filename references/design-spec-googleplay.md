# Google Play CSL 设计规格

## 资产清单
| 资产 | 规格 | 限制 |
|------|------|------|
| Feature Graphic | 1024×500px，PNG/JPEG | ≤1MB |
| 手机截图 | 1080×1920px（推荐）| 最多 8 张 |

## 安全区
- 顶部：100px / 底部：150px

## 截图硬性禁止
- 禁止 iPhone 外框
- 禁止展示价格
- 必须全竖屏

## Panorama 规格
- 宽图：2160×1920px → x=1080 裁切 → Screen01.png + Screen02.png

## 搜索结果可见截图
- 用户不滚动可见：前 4 张（Claude 实证：panorama 在 GP 完全有效）
- 策略：前 4 张 AI 生成（2 panorama + 2 feature），后 4 张默认截图

## 文案限制
- Short Description：≤80 chars（超出拒绝生成，折叠前可见）
- Full Description：≤4000 chars
- Feature Graphic Headline：≤20 chars
