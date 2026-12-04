# 芥子环产品展示海报

**一个环，两个世界。** 写作 · 阅读 · 分享

[下载 A2 送印 PDF](rinspace-showcase-a2.pdf) · [查看高清海报](rinspace-showcase-preview.png) · [查看编辑器实景](assets/editor-with-lin.png) · [打开芥子环](https://rinspace.com/)

![芥子环海报：上方并列放大表世界社区与里世界配图分享，下方为完整编辑工作区、琳的操作结果与 PDF 阅读问答实景，底部为官网和 QQ 群二维码。](rinspace-showcase-preview.png)

## 展示内容

海报上方并列展示两个世界，下方展示写作与阅读工具。画面按内容分配空间，编辑器占更宽的位置。

| | 左侧 | 右侧 |
| --- | --- | --- |
| 上方 | **表世界**：文章与书籍 | **里世界**：分享与交流 |
| 下方 | **在线编辑器**：写作，与琳协作 | **PDF 阅读器**：阅读，与琳对话 |

表世界展示社区中的文章与书籍；里世界放大真实配图帖子。编辑器保留完整工作区，并放大同一张截图中的琳操作结果；阅读器突出正文、问答和页码引用。局部画面均从真实截图裁切并等比缩放。

## 画面来源

编辑器画面于 2026 年 12 月 4 日从官网真实截取。示例文章《从一行公式开始》为海报专门撰写，琳实际读取并修改 `main.tex`，随后编译通过；截图中的正文与 PDF 预览为这次操作的真实结果。琳的局部放大取自同一张原始截图，只裁切和等比缩放，不改写界面。未使用生成图模拟产品界面，也未展示其他用户的私有稿件。[示例源码](source/example.tex) · [实际编译 PDF](source/example.pdf)

表世界社区画面于同日从[官网](https://rinspace.com/)重新截取，浏览器画幅为 1120 × 1020，海报放大其中的文章与书籍卡片。里世界配图沿用原海报的[正式 Android 版](https://github.com/rinspacehq/rinspace-app/releases/tag/v0.2.16-preview.1)截图；[阅读器示例](https://rinspace.com/reader/pdf/publication/article/265)沿用官网手机版的真实问答截图，展示公开正文与页码引用。[画面来源与裁切范围](source/captures.json)

## 送印

- A2 竖版，成品 **420 × 594 mm**，四边各 **3 mm 出血**。PDF 整页为 426 × 600 mm，含裁切框。
- 字体已嵌入，二维码为矢量。交付印店时使用 PDF，按成品尺寸裁切。
- 先打样，用手机扫官网码、用 QQ 扫群码。官网为 **rinspace.com**，QQ群为 **1060689666**。

## 排版源文件

[排版脚本](source/build-poster.py)使用真实截图和原有 Logo 生成 PDF；字体为 Noto Serif SC 与 Noto Sans SC，版本及校验值见[字体清单](source/font-sources.json)。字体许可：[Serif](source/FONT-NotoSerifSC-OFL.txt) · [Sans](source/FONT-NotoSansSC-OFL.txt)。

```sh
python -m pip install -r source/requirements.txt
python source/fetch-fonts.py /path/to/fonts
python source/build-poster.py --fonts /path/to/fonts
```

如安装了 Poppler 的 `pdftoppm`，脚本会同时生成预览图。
