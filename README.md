# 北京科技大学试卷 LaTeX 模板

基于 [htharoldht/USTBExam](https://github.com/htharoldht/USTBExam)，支持双面打印，可在卷末附答案。

## 试卷示例

| 学生版 | 解析版 |
| :---: | :---: |
| ![微积分 AI 期中试卷学生版首页](img/demo-6.png) | ![微积分 AI 期中试卷解析版首页](img/demo-0.png) |

<details>
<summary>查看其余 7 页</summary>

**学生版**

<img src="img/demo-7.png" alt="学生版第 2 页" width="32%"> <img src="img/demo-8.png" alt="学生版第 3 页" width="32%">

**解析版**

<img src="img/demo-1.png" alt="解析版第 2 页" width="32%"> <img src="img/demo-2.png" alt="解析版第 3 页" width="32%"> <img src="img/demo-3.png" alt="解析版第 4 页" width="32%">
<img src="img/demo-4.png" alt="解析版第 5 页" width="32%"> <img src="img/demo-5.png" alt="解析版第 6 页" width="32%">

</details>

## 编译

在项目根目录运行以下命令。`latexmk` 使用 XeLaTeX。

| 示例 | 编译命令 |
| --- | --- |
| [历年卷](booklet.tex) | `tectonic -X compile booklet.tex` 或 `latexmk booklet.tex` |
| [原版试卷](demo.tex)（需 [exam-zh](https://gitee.com/xkwxdyy/exam-zh)） | `latexmk demo.tex` |

## 历年卷设置

- **答案**　将 `booklet.tex` 中的 `answers=true` 改为 `answers=false` 可生成无答案的练习版。
- **卷头**　在 `title` 中修改课程 `course`、卷别 `type` 和计分栏题号 `parts`。

单独使用时，将 `booklet.tex`、`USTBExam.cls` 和 `ustbexam-booklet.sty` 放在同一目录。

[Mathpix 转换说明（旧版）](https://github.com/study-233/USTBExam/blob/3964dcc026bce356971afbc7eb78b0dabb5d5c06/README.md#自mathpix导出的latex代码转换) · [许可证](LICENSE)
