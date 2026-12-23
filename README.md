<!-- mcp-name: io.github.tanbopiao/guantai -->
# 关台 · 查验放行 · guantai

> 铭文：过台必检，放行有凭

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**guantai** is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. 过台必检，合格发凭（带哈希），凭可验可吊销，吊销留痕。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install guantai
```

### Run as MCP server (stdio)

```bash
guantai-mcp
```

### Use as a library

```python
from guantai.core import inspect, verify_pass, revoke
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `inspect` | application, rules | permit with hash |
| `verify_pass` | permit | valid and not revoked |
| `revoke` | permit id | revocation record |

## 逻辑本体

过台者持申请，台按规查验；合格发凭（带哈希），凭可验可吊销；吊销必留痕。

## 架构

```
关台（凭据闸）
  ├─ 查验 inspect：按规核申请
  ├─ 验凭 verify_pass：凭真且未吊销方可过
  └─ 吊销 revoke：凭即失效，留痕
```

## 算子注册

- `inspect`
- `verify_pass`
- `revoke`

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is guantai?**
关台 · 查验放行 · guantai (guantai) — bash pip install guantai. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

## Agent 一键接入

```bash
pip install guantai
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
