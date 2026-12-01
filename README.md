<!-- mcp-name: io.github.tanbopiao/guantai -->
# 关台 · 查验放行 · guantai

> 铭文：过台必检，放行有凭

## English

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
