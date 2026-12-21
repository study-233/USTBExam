# 北京科技大学试卷 LaTeX 模板

## 历年卷模式

这是 [htharoldht/USTBExam](https://github.com/htharoldht/USTBExam) 的衍生版本。原版示例仍以
[demo.tex](demo.tex) 为入口，依赖 exam-zh。新增的 [booklet.tex](booklet.tex) 复用原卷的双行标题、
考生信息栏和装订线样式，使用 ctexart、Fandol、geometry、array、hyperref 和 amssymb。

- 运行 `latexmk booklet.tex`，或运行 `tectonic -X compile booklet.tex`。使用 XeLaTeX 时请至少编译两次。
- 通过 `\documentclass[booklet]{USTBExam}` 启用。独立复制时同时带上 `USTBExam.cls` 和 `ustbexam-booklet.sty`。
- 用 `parts={一,二,四}` 指定原卷的实际大题编号，计分栏按数量等宽排布。`session`、`type` 可留空。
- `\ExamChoices` 按选项宽度选择四列、两列或单列。每道题及其选项可放进 `examitem` 防止拆页。
- `answers=true` 会在运行 `\ExamSolutions{...}` 的位置另起答案页。默认 `false` 跳过整段答案。
  只分发练习 PDF 时请勿一并发送源码。
- 单份试题用 `\ExamFooter` 设置页脚。多套合订可重复调用 `\ustbexamsetup`，在 `\maketitle`
  前换页。`\ExamSection` 与 `\ExamMarker` 可以创建书签供 `\hyperlink` 跳转。

使用 XeLaTeX 构建时，默认只运行一次 latexmk 任务。需要持续预览时再传 `-pvc`。批处理不修改源文件，不删除同目录下的其他文件。

## 原版说明

用 [exam-zh](https://gitee.com/xkwxdyy/exam-zh) 进行了重构, 基本没有做破坏性更新

基于 `exam-zh` 的先进性, 你可以在此获得更好的格式与内容分离体验, 基本上只需要进行专注题目解析的录入

此模板基本就只是在 `exam-zh` 的基础上进行了定制, 故更加完善的使用说明应去[上游](https://gitee.com/xkwxdyy/exam-zh)查看.

注:`\mynewpage`、`\vempty`已废弃

## 试卷效果

解析版                       | 学生版
:-------------------------:|:-------------------------:
![](img/demo-0.png) | ![](img/demo-6.png)
![](img/demo-2.png) | ![](img/demo-7.png)
![](img/demo-4.png) | ![](img/demo-8.png)
![](img/demo-5.png) | ![](img/demo-8.png)

### 支持的 feature

- 试卷表头只需要给出大题数目即可进行自动绘制
- 大题前的计分表自动生成, 只需要输入题目描述, 考虑到各科情况不一样, 并未对其输入格式进行定制
- 题号自动生成, 无需自行添加
- 支持生成题目答案隐藏, 便于生成带有解析的试卷
- 增加格式化代码功能

### 尚有不足的地方

- 对于 LaTeX 层面的命令尚未进行封装, 对于基本没有接触过 LaTeX 格式控制命令的人来说尚不够平易近人

## TODO

- [ ] 使用 zref 宏包, 大题数目由编译自动进行获取
- [ ] 补充一个更加详细的使用说明

## 自Mathpix导出的LaTeX代码转换
|                                    查找                                     |                                          替换                                          |           作用           |
| :-------------------------------------------------------------------------: | :------------------------------------------------------------------------------------: | :----------------------: |
|                            `*\([A]+\) *(.+) *\n`                            |                                   `\\options{$1}%\n`                                   |       提取 A 选项        |
|                           `*\([B-D]+\) *(.+) *\n`                           |                                       `{$1}%\n`                                        |      提取 BCD 选项       |
|                          `*\\mathrm\{~?([d])\} *`                           |                                        `\\dif`                                         |          正体 d          |
|                          `*\\mathrm\{~?([e])\} *`                           |                                        `\\upe`                                         |          正体 e          |
|                                   `+d +`                                    |                                        `\\dif`                                         |          正体 d          |
|                            `, ([^\x00-\xff\n]+)`                            |                                        `$1\n$2`                                        | 英文逗号后的中文内容换行 |
|                            `[一二三四五六]、 *`                             |                                      ``|去除题号                                       |
|                            `\\(o?i{2,})nt_(\{?)`                            |                                 `\\$1nt \\limits _$2`                                  |  积分号右下侧改成正下侧  |
|               `\\begin\{CJK\}\{UTF8\}\{mj\}(.+?)\\end\{CJK\}`               |                                          `$1`                                          |       中文内容提取       |
|                           `\\begin\{enumerate\}`                            |                                 ``|去除`enumerate`环境                                 |
|                            `\\end\{enumerate\}`                             |                                 ``|去除`enumerate`环境                                 |
|                       `\\item *([\s\S\n]+?\.?)$\n\n`                        |  `\\begin{question}\n$1\n\\end{question}\n\n\\begin{analysis}\n\n\\end{analysis}\n\n`  |  提取题目，加入解析环境  |
| `\\left\\\{\\begin\{array\}\{[lcr]*\}(.+?\\\\)(.+?)\\end\{array\}\\right\.` |                       `\\begin{cases}\n\t$1\n\t$2\n\\end{cases}`                       | array 环境转 cases 环境  |
|       `\\options\{(.+)\}%?\n *\{(.+)\}%?\n *\{(.+)\}%?\n *\{(.+)\}%?`       | `\\begin{choices}\n\t\\item $1\n\t\\item $2\n\t\\item $3\n\t\\item $4\n\\end{choices}` |      选择题选项处理      |
|                       `\\setcounter\{enumi\}\{\d+\}`                        |                                 ``|去除`enumerate`环境                                 |
|                                    `。`                                     |                                          `.`                                           |    中文句号转英文句号    |
|                                    `，`                                     |                                          `,`                                           |    中文逗号转英文逗号    |

此外，还需要手动处理以下内容：
- 还需要将大题里的`analysis`环境改成`solution`环境或者`proof`环境。
- 选择题需要手动处理 `\paren[]` 命令。
- 填空题需要手动处理 `\fillin[]` 命令。
`cases`环境后的逗号需要自行处理，横向空白需要用`\hspace{-1em}`命令处理。
