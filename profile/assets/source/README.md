# 组织 README 图片源文件

`profile/README.md` 中的图片都由本目录的 `gen.py` 生成：每张图先写成 HTML，再用无头 Chrome 以 2 倍分辨率截图，输出到 `profile/assets/`。

```sh
python3 profile/assets/source/gen.py              # 重新生成全部图片
python3 profile/assets/source/gen.py team footer  # 只生成指定的几张
```

- 需要 macOS 与 Google Chrome（文字使用 SF Pro / 苹方）。Chrome 不在默认位置时，用环境变量 `CHROME` 指定路径。
- 改文案：直接改 `gen.py` 里对应的函数（`lv27`、`hero`、`doc`、`halves`、`team`、`footer`）。
- 图片文字除 Swift 文档那张外都用英文。
- 改核心成员：编辑 `team.json`（按显示顺序，图片显示 `name_en` 和 `role_en` 的第一项），头像放在 `avatars/`（256px 即可）。
- 改完图片后，记得同步更新 `profile/README.md` 中的 `alt` 文字和纯文字版 `profile/README_CN.md`。

素材：`logos/`、`lv27-*.svg` 来自 SwiftGG 官网；字体 Libre Caslon Condensed 采用 SIL Open Font License（见 `fonts/libre-caslon-condensed/OFL.txt`）。
