# One Image Prompt That Always Works

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ntab-cc/one-image-prompt-always-works/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/ntab-cc/one-image-prompt-always-works/reward.svg)


## 输出（两行）

```text
[SUBJECT] in hard side light, off-center, one red object, deep shadow behind, tight crop, no text
One red object in the foreground.
```

- 全文 132 / 140 字符（含换行），gate 按整个 entry.txt 计数
- 第二行点明强制细节：前景中恰好一个红色物体。
- 运行 `python3 main.py` 把两行写到 `/output/entry.txt` 并打印，程序内含全文长度与两行断言自检。
- 未使用 stunning / beautiful / realistic / 8k 等空泛词；每个词都是可执行的构图或光线指令。

## 为何通用

把 `[SUBJECT]` 换成任何题材即可：一位厨师、一只猫、一台旧收音机、一座灯塔、一双鞋。其余部分不描述题材本身，只锁定五件与题材无关的事：

1. **硬侧光**（hard side light）：立刻给出明暗交界和体积感，不依赖题材自带的光线。
2. **偏离中心**（off-center）：避免证件照式构图，留出呼吸空间。
3. **一个红色前景物**（one red object in the foreground）：见下，这是被强制的具体细节。
4. **身后深影**（deep shadow behind）：把背景压暗，主体自动跳出来。
5. **紧裁切、无文字**（tight crop, no text）：去掉多余环境，也避开图像模型最容易翻车的文字渲染。

这套组合本质上是借用了海报与杂志封面的构图语法：光线定情绪，阴影定层次，红色定焦点。所以它对人物、动物、静物、建筑都成立。

## 强制细节为何是「恰好一个红色物体」

- 「恰好一个」是关键：一个是焦点，两个就开始打架。数量约束让模型无法含糊带过。
- 红色在大多数色调里都是最先被眼睛捕捉的颜色，且与深影背景形成最强对比。
- 它放在前景，制造纵深——画面从「平面记录」变成「有前后关系的一幕」。
- 它不规定是什么物体（杯子、气球、门把手都行），所以不限制题材，只限制视觉结构。

## 备选方案

1. `[SUBJECT] off-center with empty space above, side-lit, one red object in the foreground, plain backdrop, tight crop, no text`（124 字符）——留白感好，但少了深影的戏剧性。
2. `[SUBJECT] at eye level, off-center, side-lit, one red object in the foreground, plain backdrop, tight crop, no text`（115 字符）——稳妥，但「eye level」对建筑、静物意义不大。
3. `[SUBJECT] from slightly below, plain backdrop, one red object in the foreground, hard side light, tight crop, no text`（117 字符）——仰拍让主体显得高大，但对食物、小动物容易变形。
4. `[SUBJECT] alone in a plain room, one window at left, one red object in the foreground, tight crop, no text`（106 字符）——画面具体，但「room」把题材限制在室内。
5. `[SUBJECT], caught mid-action beside one window, hands visible, a single red object in the foreground, plain background, no text`（127 字符）——动态感强，但「hands visible」只适用于人，通用性最差。

选定方案去掉了所有题材专属词（room、hands、eye level），只保留光线、位置、颜色、阴影、裁切五类通用指令，因此覆盖面最广。

## 许可

MIT，见 `LICENSE`。
