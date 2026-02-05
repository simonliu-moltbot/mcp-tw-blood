# MCP Taiwan Blood Inventory (mcp-tw-blood)

這是一個提供台灣即時血液庫存資訊的 MCP Server。資料來源為「醫療財團法人台灣血液基金會」。

## 功能
- `get_blood_inventory`: 查詢全台（台北、新竹、台中、台南、高雄、花蓮）各血型的即時庫存狀態（正常、偏低、急缺）。
- `get_blood_news`: 獲取最新的捐血活動與公告。

## 安裝

```bash
cd projects/mcp-tw-blood
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 配置

### Dive 配置
- **Type**: `stdio`
- **Command**: `/Users/simonliuyuwei/clawd/projects/mcp-tw-blood/.venv/bin/python`
- **Args**: `/Users/simonliuyuwei/clawd/projects/mcp-tw-blood/src/server.py`

### Claude Desktop 配置
```json
{
  "mcpServers": {
    "tw-blood": {
      "command": "/Users/simonliuyuwei/clawd/projects/mcp-tw-blood/.venv/bin/python",
      "args": [
        "/Users/simonliuyuwei/clawd/projects/mcp-tw-blood/src/server.py"
      ]
    }
  }
}
```

## 免責聲明
本工具僅供參考，實際血液庫存請以台灣血液基金會官網公告為準。
