# ChatGPT Kitty 宠物

一只为 Codex 桌面宠物制作的复古像素黑猫。她会在空闲时蜷在粉色圆形猫窝里睡觉，执行任务时从 45 度视角使用银色笔记本电脑，完成任务时跳起并闪现金色像素星光。

![动作预览](assets/action-preview.png)

## 动画

| 状态 | 动作 |
| --- | --- |
| 空闲 | 蜷在粉色圆形猫窝里呼吸、动耳和睡觉 |
| 任务执行中 | 面向电脑打字，用户只看到银色外壳 |
| 任务完成 | 下蹲、起跳、峰值闪光、落地、回稳 |

| 睡觉 | 工作 | 完成 |
| --- | --- | --- |
| ![睡觉](assets/sleeping.gif) | ![工作](assets/working.gif) | ![完成](assets/completed.gif) |

## 安装

1. 下载仓库中 `releases/Black-Kitty-Codex-Pet.zip` 并解压。
2. 将解压得到的 `black-kitty` 文件夹放到 `~/.codex/pets/`。
3. 在 Codex 中打开 `Settings > Pets`，点击刷新并选择 `Black Kitty`。

也可以直接复制仓库中的 `black-kitty` 文件夹。

## 从源码生成

需要 Python 3.10 或更新版本及 Pillow：

```bash
python3 -m pip install -r requirements.txt
python3 generate_pet.py
```

生成结果位于 `dist/black-kitty/`。生成器会创建 Codex 精灵表、预览图和每个动画状态的 GIF。

## 精灵规格

- Sprite version: `2`
- Grid: `8 x 11`
- Cell: `192 x 208`
- Sheet: `1536 x 2288`
- Format: RGBA PNG，透明背景

## 说明

这是非官方、由粉丝制作的自定义宠物，与 OpenAI、ChatGPT、Sanrio 或 Hello Kitty 无隶属或认可关系。相关商标归其各自权利人所有。

源代码和仓库内原创素材按 [MIT License](LICENSE) 发布。
