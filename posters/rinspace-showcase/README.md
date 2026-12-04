# 芥子环产品展示海报

**一个环，两个世界。** 写作 · 阅读 · 分享

[下载 A2 送印 PDF](rinspace-showcase-a2.pdf) · [查看高清海报](rinspace-showcase-preview.png) · [打开芥子环](https://rinspace.com/)

![芥子环产品海报：上方四列完整手机窄屏，依次为表世界首页、文章详情、里世界命名由来的提问与回应；下方为横贯版面的编辑器与 PDF 阅读器完整宽屏；底部为官网与 QQ 群二维码。](rinspace-showcase-preview.png)

## 展示内容

上方用四列完整手机画面展示两个世界，下方用两张完整宽屏展示写作与阅读工作区。

| 位置 | 画面 |
| --- | --- |
| 上方左侧两列 · 表世界 | [首页](assets/outer-home-mobile.png)、[文章详情](assets/outer-article-mobile.png) |
| 上方右侧两列 · 里世界 | [芥子环命名由来的提问](assets/inner-origin-mobile.png)、[命名说明与回应](assets/inner-origin-replies-mobile.png) |
| 中部整行 · 在线编辑器 | [源码、PDF 预览与琳的真实协作记录](assets/editor-with-lin.png) |
| 下部整行 · PDF 阅读器 | [宽屏阅读、页面导航与批注工具](assets/reader-workbench-wide.png) |

所有产品画面均为完整浏览器视口，只做等比缩放；保留工具栏、页面布局与操作上下文。[截图来源和画幅](source/captures.json)

## 画面来源

表世界首页、文章页与里世界讨论于 2026 年 12 月 4 日从官网重新截取，手机视口为 390 × 700。文章展示《可测空间》的阅读位置；里世界两张截图展示同一条公开讨论的提问、命名解释和后续回应。[文章](https://rinspace.com/a/265) · [命名讨论](https://rinspace.com/p/117394107088485621)

编辑器保留同日已实测的完整宽屏：示例《从一行公式开始》为海报专门撰写，琳实际读取并修改 `main.tex`，随后编译成功。源码、编译预览与琳的对话均为真实结果。[示例源码](source/example.tex) · [实际编译 PDF](source/example.pdf)

PDF 阅读器于同日从官网重新截取，使用同一篇公开文章的 PDF，展示双页视图和页面导航。[打开阅读器](https://rinspace.com/reader/pdf/publication/article/265)

原有 Logo、官网二维码与 QQ 群二维码保留。产品界面、回复和控件均未重绘。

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
