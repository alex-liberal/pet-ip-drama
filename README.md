# 宠物ip 短剧
面向 Codex 的拟人宠物短剧制作技能。覆盖剧本、表演、镜头调度、H3 输入选择、字幕排查、原片验收及交付。附中文执行卡和离线 CSV 预检。无需为阅读和规划安装模型。

## 创作约定
三视图直接引用原件。货币统一为原创狗头虚构货币，禁用真实人民币。长故事优先近景和物件特写。制作单覆盖双向动机、观众改判、动物表演与潜台词、观察视点、视听复核、跨集记忆和发布复盘。详见 [制作单](references/production.md)。

## 安装
将本仓库克隆到个人技能目录下的 pet-ip-drama 文件夹。已有同名目录时先核查本地改动。下次会话使用 $pet-ip-drama 调用。

~~~sh
git clone https://github.com/alex-liberal/pet-ip-drama.git ~/.codex/skills/pet-ip-drama
~~~

## 示例
> 使用 $pet-ip-drama。一个怕水的送货犬每天都绕路过桥，今天却站在河边。请先交付故事、主观镜头和逐镜选帧理由，不生成视频。

从仓库根运行 python scripts/check.py references/shots.csv。Python 3.9+ 标准库，参数为 UTF-8 CSV。每行一个生成任务，空素材用减号，edit 是剪入秒数，extra 是前后余量合计。工具只查字段、模式和按 24 fps、17n+5 计算的预算，不访问媒体，不启动生成。不同引擎请按实际规格调整。技能不含模型、第三方技能、角色图片、声音或账号数据。

参考 [MiniMax H3](https://github.com/MiniMax-AI/MiniMax-H3) 和 [FreeVideo](https://github.com/FlashML-org/FreeVideo)。生成效果依镜头和版本而异，未承诺消除字幕或锁定声纹。
