# SuperMapGisAgent 智能体整体架构

**版本**: 1.0
**最后更新**: 2026-03-28
**作者**: AI Agent

---

## 架构概览

SuperMapGisAgent 是一个基于 WorkBuddy 平台的地理信息系统智能体，通过 MCP (Model Context Protocol) 和 Skill 机制，提供完整的 SuperMap GIS 自动化能力。

```
┌─────────────────────────────────────────────────────────────┐
│                    用户层 (User Layer)                         │
│  WorkBuddy 聊天界面 / 自然语言交互                            │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                WorkBuddy 平台层 (Platform Layer)               │
│  - 智能体调度管理                                             │
│  - MCP 服务器集成                                             │
│  - Skill 管理系统                                             │
│  - 记忆与上下文管理                                           │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  SuperMap Skill 层 (Skill Layer)              │
├─────────────────────────────────────────────────────────────┤
│  supermap-idesktop Skill                                     │
│  ├── 决策树 (Decision Tree)                                  │
│  │   ├── 需求理解与分析                                       │
│  │   ├── 工具选择逻辑                                         │
│  │   └── 任务分解                                             │
│  ├── 工作流 (Workflows)                                       │
│  │   ├── 数据导入工作流                                       │
│  │   ├── 空间分析工作流                                       │
│  │   ├── 地图制图工作流                                       │
│  │   └── 三维分析工作流                                       │
│  └── 补充脚本 (Supplementary Scripts)                        │
│      ├── query_sql.py (SQL + 空间查询)                       │
│      ├── batch_process.py (批量处理)                         │
│      ├── three_d_analysis.py (三维分析)                      │
│      └── idesktop_init.py (初始化)                          │
├─────────────────────────────────────────────────────────────┤
│  supermap-iserver Skill                                       │
│  ├── REST API 封装                                            │
│  ├── 服务管理                                                 │
│  ├── 安全配置                                                 │
│  └── 集群部署                                                 │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                MCP 工具层 (MCP Tool Layer)                     │
│  supermap-mcp-server (50+ GIS 工具)                           │
├─────────────────────────────────────────────────────────────┤
│  数据源管理 (5 工具)                                          │
│  ├── create_udbx_datasource                                   │
│  ├── open_datasource                                          │
│  ├── close_datasource                                         │
│  └── list_datasources                                        │
├─────────────────────────────────────────────────────────────┤
│  数据导入导出 (15 工具)                                       │
│  ├── import_shapefile                                         │
│  ├── import_geojson                                           │
│  ├── import_kml                                               │
│  ├── export_shapefile                                         │
│  └── ...                                                     │
├─────────────────────────────────────────────────────────────┤
│  数据集操作 (8 工具)                                          │
│  ├── create_point_dataset                                     │
│  ├── create_line_dataset                                      │
│  ├── create_region_dataset                                    │
│  └── ...                                                     │
├─────────────────────────────────────────────────────────────┤
│  空间分析 (12 工具)                                           │
│  ├── buffer_analysis                                         │
│  ├── overlay_analysis                                        │
│  ├── network_analysis                                        │
│  ├── kernel_density                                          │
│  └── ...                                                     │
├─────────────────────────────────────────────────────────────┤
│  地图制图 (6 工具)                                            │
│  ├── create_map                                              │
│  ├── add_layer                                               │
│  ├── create_thematic_map                                     │
│  └── ...                                                     │
├─────────────────────────────────────────────────────────────┤
│  三维分析 (10 工具)                                           │
│  ├── viewshed_analysis                                       │
│  ├── sunlight_analysis                                       │
│  ├── flood_analysis                                          │
│  └── ...                                                     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              iObjectsPy SDK 层 (SDK Layer)                   │
│  SuperMap iObjectsPython (Python SDK)                        │
│  ├── data (数据管理)                                          │
│  ├── analyst (空间分析)                                       │
│  ├── mapping (地图制图)                                       │
│  ├── conversion (数据转换)                                   │
│  ├── plotting (绘图)                                         │
│  └── realspace (三维)                                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│          SuperMap iDesktopX 层 (Application Layer)           │
│  SuperMap iDesktopX 2025 (Windows x64)                       │
│  ├── Java 核心引擎                                            │
│  ├── 空间分析引擎                                             │
│  ├── 三维渲染引擎                                             │
│  └── 数据管理引擎                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 核心组件详解

### 1. 用户层 (User Layer)

**功能**: 提供自然语言交互界面

**特性**:
- 支持中文自然语言描述 GIS 需求
- 实时反馈执行进度
- 可视化结果展示

**交互示例**:
```
用户: "帮我创建一个缓冲区分析，半径 500 米"
      "导入这个 Shapefile 文件并进行叠加分析"
      "创建一个分省市的人口密度专题图"
```

---

### 2. WorkBuddy 平台层 (Platform Layer)

**功能**: 智能体运行环境和基础服务

**核心能力**:
- **智能体调度**: 管理 Skill 的加载和执行
- **MCP 集成**: 提供 MCP 服务器的标准化接口
- **记忆管理**: 跨会话上下文持久化
- **技能扩展**: 支持第三方 Skill 安装

**配置文件**:
```json
{
  "mcpServers": {
    "supermap": {
      "command": "python.exe",
      "args": ["supermap_mcp_server.py"],
      "env": {
        "SUPERMAP_HOME": "D:\\software\\supermap-idesktopx-2025-windows-x64-bin"
      }
    }
  }
}
```

---

### 3. SuperMap Skill 层 (Skill Layer)

#### 3.1 supermap-idesktop Skill

**职责**: 桌面端 GIS 自动化决策与工作流编排

**文件结构**:
```
supermap-idesktop/
├── SKILL.md                    # 主文档
├── skill-manifest.json         # Skill 清单
├── README.md                   # 使用说明
├── scripts/                    # 补充脚本
│   ├── query_sql.py           # SQL + 空间查询
│   ├── batch_process.py       # 批量处理
│   ├── three_d_analysis.py    # 三维分析
│   ├── idesktop_init.py       # 初始化
│   ├── idesktop_launcher.py    # 启动器
│   └── idesktop_data.py       # 数据操作
└── references/                 # 参考文档
    ├── environment.md         # 环境配置
    ├── gis-knowledge.md       # GIS 知识
    ├── iobjectspy-api.md      # API 参考
    ├── 3d-processing.md       # 三维分析
    ├── mapping-thematic.md     # 地图制图
    ├── gui-automation.md      # GUI 自动化
    └── data-quality.md        # 数据质量
```

**核心能力**:

1. **决策树 (Decision Tree)**
   ```
   用户需求
     ↓
   需求分类 (数据管理/空间分析/地图制图/三维分析)
     ↓
   工具选择 (根据决策树选择合适的 MCP 工具)
     ↓
   参数解析 (从自然语言中提取参数)
     ↓
   执行调用 (调用 MCP 工具)
     ↓
   结果验证
   ```

2. **工作流 (Workflows)**
   - **数据导入工作流**: 检测格式 → 创建数据源 → 导入数据 → 验证结果
   - **空间分析工作流**: 准备数据 → 执行分析 → 结果后处理 → 输出报告
   - **地图制图工作流**: 准备数据 → 创建地图 → 添加图层 → 样式设置 → 导出地图
   - **三维分析工作流**: 加载场景 → 配置分析参数 → 执行分析 → 可视化结果

3. **补充脚本**
   - **query_sql.py**: 提供高级查询能力
   - **batch_process.py**: 批量数据导入导出
   - **three_d_analysis.py**: 三维分析工具库

#### 3.2 supermap-iserver Skill

**职责**: GIS 服务器管理和自动化运维

**核心能力**:
- 服务发布与管理
- REST API 封装
- 性能监控
- 安全配置
- 集群部署

---

### 4. MCP 工具层 (MCP Tool Layer)

**职责**: 标准化的 GIS 工具接口

**MCP 服务器**: `supermap_mcp_server.py`

**工具分类**:

| 类别 | 工具数量 | 核心工具 |
|------|---------|---------|
| 数据源管理 | 5 | create_udbx_datasource, open_datasource |
| 数据导入导出 | 15 | import_shapefile, export_geojson |
| 数据集操作 | 8 | create_point_dataset, create_line_dataset |
| 空间分析 | 12 | buffer_analysis, overlay_analysis |
| 地图制图 | 6 | create_map, create_thematic_map |
| 三维分析 | 10 | viewshed_analysis, sunlight_analysis |

**MCP 协议优势**:
- 标准化工具接口
- 跨平台兼容性
- 参数类型安全
- 错误处理统一

---

### 5. iObjectsPy SDK 层 (SDK Layer)

**职责**: SuperMap Python SDK，提供 GIS 核心 API

**核心模块**:
```python
from iobjectspy import (
    # 数据管理
    DatasourceConnectionInfo,
    create_datasource,
    open_datasource,

    # 空间分析
    analyst,

    # 地图制图
    mapping,

    # 数据转换
    conversion,

    # 三维
    realspace
)
```

**功能覆盖**:
- 数据源和数据集管理
- 空间分析 (缓冲区、叠加、网络分析等)
- 地图制图和专题图
- 数据导入导出 (多种格式)
- 三维场景管理和分析

---

### 6. SuperMap iDesktopX 层 (Application Layer)

**职责**: SuperMap 桌面端 GIS 软件，提供底层 GIS 引擎

**核心引擎**:
- Java 核心引擎
- 空间分析引擎
- 三维渲染引擎 (GPU 加速)
- 数据管理引擎

**环境配置**:
```
SUPERMAP_HOME = D:\software\supermap-idesktopx-2025-windows-x64-bin
Java Path     = D:\software\supermap-idesktopx-2025-windows-x64-bin\bin
```

---

## 数据流架构

### 典型工作流: 数据导入 + 空间分析

```
用户自然语言请求
  "导入北京的 Shapefile 文件，然后对地铁站做 1km 缓冲区分析"
        ↓
[WorkBuddy] 接收请求
        ↓
[supermap-idesktop Skill] 决策树分析
  ├── 识别需求: 数据导入 + 空间分析
  ├── 分解任务:
  │   1. 导入 Shapefile
  │   2. 缓冲区分析
  └── 选择工具:
      ├── import_shapefile
      └── buffer_analysis
        ↓
[MCP Server] 调用工具
  ├── import_shapefile(file_path, datasource)
  └── buffer_analysis(input_dataset, radius=1000, output_dataset)
        ↓
[iObjectsPy SDK] 执行 GIS 操作
  ├── 打开数据源
  ├── 导入 Shapefile
  ├── 创建点数据集
  └── 执行缓冲区分析
        ↓
[iDesktopX] 底层引擎处理
  ├── 数据读写
  ├── 空间计算
  └── 结果生成
        ↓
[返回结果] 各层逐级返回
  └── 最终结果展示给用户
```

---

## 部署架构

### 本地部署环境

```
C:\Users\jia\WorkBuddy\20260327161046\
├── .workbuddy/
│   ├── mcp/
│   │   └── supermap_mcp_server.py      # MCP 服务器
│   └── memory/                          # 工作记忆
└── Bigcat/
    └── supermap-idesktop/               # iDesktop Skill

C:\Users\jia\.workbuddy\
├── mcp.json                             # MCP 配置
├── skills/                              # 用户级 Skill
│   ├── supermap-idesktop/
│   └── supermap-iserver/
└── binaries/
    ├── python/versions/3.10.11/         # Python 环境
    └── node/versions/20.18.0/           # Node 环境

D:\software\
└── supermap-idesktopx-2025-windows-x64-bin/  # SuperMap 安装目录
```

---

## 扩展性设计

### 1. Skill 扩展

支持安装新的 SuperMap 相关 Skill:
- 大数据分析 Skill
- 可视化建模 Skill
- GPA 高级分析 Skill

### 2. MCP 工具扩展

通过添加新工具到 MCP 服务器扩展功能:
```python
@mcp_tool()
def custom_analysis(params):
    """自定义分析工具"""
    # 实现逻辑
    pass
```

### 3. 知识库集成

通过 IMA 知识库集成外部资源:
- SuperMap 官方文档
- GIS 教程和案例
- 用户自定义文档

---

## 技术栈总结

| 层次 | 技术 | 版本 |
|------|------|------|
| 用户层 | WorkBuddy UI | - |
| 平台层 | WorkBuddy | - |
| Skill 层 | Python | 3.10.11 |
| MCP 层 | Python + MCP 协议 | - |
| SDK 层 | iObjectsPy | - |
| 应用层 | SuperMap iDesktopX | 2025 |

---

## 性能优化策略

1. **并行处理**: 利用 OMP 多线程加速空间分析
2. **内存管理**: 使用内存数据源提升临时操作性能
3. **缓存机制**: 缓存常用数据源和计算结果
4. **批量操作**: 支持批量导入导出减少 I/O 开销

---

## 安全性考虑

1. **数据安全**: 本地数据处理，不上传云端
2. **访问控制**: MCP 服务器本地运行，仅 WorkBuddy 可访问
3. **参数验证**: 严格的输入参数验证
4. **错误处理**: 完善的异常捕获和错误恢复机制

---

## 未来扩展方向

1. **云服务集成**: 支持 SuperMap Online 和 iServer 云端服务
2. **AI 增强**: 结合机器学习进行智能空间分析
3. **可视化增强**: 集成更丰富的三维可视化效果
4. **协作功能**: 支持多人协作和结果共享

---

## 总结

SuperMapGisAgent 是一个完整的、可扩展的 GIS 智能体架构，通过分层设计和 MCP 协议，实现了从自然语言到 GIS 操作的端到端自动化。核心优势:

✅ **易用性**: 自然语言交互，无需编程
✅ **完整性**: 覆盖桌面端和服务器端 GIS 功能
✅ **扩展性**: 支持自定义 Skill 和 MCP 工具
✅ **标准化**: 基于 MCP 协议，工具接口统一
✅ **高性能**: 利用 SuperMap 企业级引擎

该架构为地理信息系统自动化提供了坚实的基础，可广泛应用于国土规划、城市管理、环境监测、交通运输等领域。
