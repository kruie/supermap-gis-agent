# SuperMap GIS Agent

> 基于 WorkBuddy 平台的完整 GIS 自动化解决方案，整合 MCP Server、iDesktopX Skill 和 iServer Skill，提供智能 GIS 工作流。

## 项目简介

SuperMap GIS Agent 通过 **MCP (Model Context Protocol)** 将 SuperMap iDesktopX 和 iServer 的 GIS 能力接入 AI Agent，让用户通过自然语言完成空间分析、数据管理、地图制图、服务发布等 GIS 操作。

## 智能体定位与目标

SuperMap GIS Agent 空间智能体是基于超图全链条 GIS 技术体系与大语言模型（LLM）深度融合构建的新一代智能交互系统，能够理解用户业务场景、自动规划技术路径、调用 SuperMap 全栈能力的 **GIS 解决方案智能体**。

该智能体旨在打破传统 GIS 软件操作复杂、学习门槛高的痛点，通过自然语言交互的方式，让用户无需掌握专业的 GIS 操作技能，即可完成从数据采集、处理、分析、可视化到服务发布的全流程任务。它的核心价值在于将技术复杂性通过对话界面降维成可感知的业务价值，推动 GIS 从"被动查询的工具"升级为"主动服务的智能伙伴"。

### 核心目标

1. **降低 GIS 使用门槛**：将复杂的菜单操作、参数配置转化为自然语言指令，实现"所想即所得"的交互体验，让非专业用户也能轻松使用 GIS 能力。
2. **提升任务执行效率**：通过自主规划与自动化执行，替代人工重复操作，将数小时的手动操作压缩至分钟级。
3. **赋能全链条智能化**：深度整合 SuperMap iServer、iObjects、iDesktopX 等全系列产品能力，实现 GIS 全业务流程的智能化升级。
4. **开放可扩展的生态**：提供标准化的工具接入与知识库扩展能力，支持各行业用户快速构建定制化的领域智能体。

### 核心能力与特点

- **端到端任务处理**：将用户的自然语言需求转化为标准化的 GIS 处理工作流，采用"规划 - 执行 - 反思"的迭代模式，通过大模型驱动的多智能体动态协作，每执行一步都会评估结果并优化下一步策略，自主完成复杂的多步骤任务。
- **高度自主的决策能力**：无需用户提前定义流程，智能体自主拆解任务、调用工具、验证结果，具备高度的自主性，能够处理前所未见的复杂业务需求。
- **四大核心系统支撑**：构建认知（意图理解）、规划（任务分解）、执行（工具调用）、记忆（学习优化）四大核心系统，实现从感知到决策的完整闭环。

## 架构总览

```
用户 (自然语言)
  ↓
WorkBuddy 平台
  ↓
┌─────────────────────────────────────────────────┐
│              SuperMap GIS Agent                  │
├─────────────────────────────────────────────────┤
│                                                   │
│  Skill 层 (智能指导)                              │
│  ├─ supermap-idesktop-skill  (桌面端自动化)       │
│  └─ supermap-iserver-skill  (服务器管理)         │
│                                                   │
│  MCP Server 层 (核心工具)                         │
│  ├─ iDesktopX 工具 (54 个) — 数据管理、空间分析、投影、制图  │
│  └─ iServer 工具 (14 个)    — 服务管理、地图瓦片、REST API    │
│                                                   │
│  iObjectsPy SDK 层 (底层引擎)                     │
│  └─ SuperMap iDesktopX 2025                      │
│                                                   │
└─────────────────────────────────────────────────┘
```

## 仓库组成

| 仓库 | 说明 | 工具数 |
|------|------|--------|
| [supermap-mcp-server](https://github.com/kruie/supermap-mcp-server) | MCP Server — 核心工具层 | 68 |
| [supermap-idesktop-skill](https://github.com/kruie/supermap-idesktop-skill) | iDesktopX Skill — 桌面端自动化指导 | — |
| [supermap-iserver-skill](https://github.com/kruie/supermap-iserver-skill) | iServer Skill — 服务器管理指导 | — |
| **supermap-gis-agent** (本仓库) | 架构设计文档 | — |

## MCP Server 能力 (68 个工具)

### iDesktopX 工具 (54 个)

| 类别 | 工具 | 说明 |
|------|------|------|
| 初始化与环境 | `initialize_supermap`, `get_environment_info`, `check_mcp_health` | 连接管理 |
| 工作空间管理 | `open_workspace`, `save_workspace`, `get_workspace_info` | 打开/保存/查看工作空间 |
| 数据源管理 | `open_udbx_datasource`, `create_udbx_datasource`, `create_memory_datasource` | UDBX 数据源 |
| 数据集管理 | `list_datasets`, `get_dataset_info`, `query_dataset`, `delete_dataset` | 查询与删除 |
| 数据集创建 | `create_dataset`, `copy_dataset`, `append_to_dataset`, `add_field`, `calculate_field` | 创建/复制/追加/字段操作 |
| 数据导入 | `import_shapefile`, `import_gdb`, `import_geojson`, `import_csv`, `import_kml`, `import_dwg`, `import_osgb`, `import_tiff`, `import_image` | 9 种格式 |
| 数据导出 | `export_shapefile`, `export_geojson`, `export_kml` | 3 种格式 |
| 批量处理 | `batch_import`, `batch_export` | 多文件/多格式 |
| 数据类型转换 | `dataset_point_to_line`, `dataset_line_to_region`, `dataset_region_to_line`, `dissolve` | 几何类型转换 |
| 投影设置 | `get_coordinate_system`, `reproject_dataset` | 坐标系查看/投影转换 |
| 空间分析 | `create_buffer`, `create_multi_buffer`, `overlay`, `clip_data`, `dissolve_features`, `convex_hull`, `union_features` | 缓冲、裁剪、叠加 |
| 栅格分析 | `calculate_slope`, `calculate_aspect`, `calculate_hillshade` | 坡度、坡向、山体阴影 |
| 插值分析 | `interpolate_idw`, `interpolate_kriging` | IDW、克里金 |
| 密度分析 | `kernel_density` | 核密度 |
| 水文分析 | `fill_sink`, `flow_direction`, `flow_accumulation`, `stream_extraction`, `watershed_delineation` | 填洼→流域 |
| 地图管理 | `create_map`, `list_maps`, `get_map_info`, `add_layer_to_map`, `export_map_image` | 地图创建/图层/出图 |
| 地图瓦片 | `generate_map_tiles` | 瓦片生成 |
| 工具函数 | `calculate_distance`, `calculate_area`, `convert_coordinate` | 测量、转换 |

### iServer 工具 (14 个)

| 类别 | 工具 | 说明 |
|------|------|------|
| 服务管理 | `iserver_list_services`, `iserver_get_service_info`, `iserver_start_service`, `iserver_stop_service` | 服务启停 |
| 地图服务 | `iserver_get_map_info`, `iserver_get_map_image` | 地图查询 |
| 数据服务 | `iserver_query_data`, `iserver_get_feature_by_id` | 数据查询 |
| 安全认证 | `iserver_get_token` | 令牌获取 |
| 空间分析 | `iserver_buffer_analysis`, `iserver_overlay_analysis` | 在线分析 |
| 地图瓦片 | `generate_map_tiles` | 瓦片缓存生成 |

## 文档

| 文档 | 说明 |
|------|------|
| [v1.0 初始架构](SuperMapGisAgent_Architecture.md) | 基础架构设计 |
| [v2.0 优化架构](SuperMapGisAgent_Architecture_Optimized.md) | 智能决策层、插件系统、性能优化 |
| [MCP 集成测试报告](MCP_Integration_Test_Report.md) | 功能验证与性能测试 |
| [可行性分析报告](SuperMap_可行性分析报告.md) | MCP + Skill 整合可行性评估 |
| [MCP + Skill 架构整合方案](SuperMap_MCP_Skill_Architecture.md) | 系统整合技术方案 |
| [Skill 功能对比分析](SuperMap_Skill_功能对比分析报告.md) | Skill vs 官方帮助手册功能覆盖对比 |

## 快速开始

### 1. 安装 MCP Server

```bash
# 克隆 MCP Server
git clone https://github.com/kruie/supermap-mcp-server.git

# 配置 WorkBuddy MCP
# 在 ~/.workbuddy/mcp.json 中添加:
{
  "mcpServers": {
    "supermap-mcp-server": {
      "command": "python",
      "args": ["path/to/supermap_mcp_server.py"],
      "env": {
        "PYTHONPATH": "D:/software/supermap-idesktopx-2025-windows-x64-bin/bin_python/iobjectspy/iobjectspy-py310_64"
      }
    }
  }
}
```

### 2. 安装 Skills

```bash
# iDesktopX Skill
git clone https://github.com/kruie/supermap-idesktop-skill.git
# 安装到 ~/.workbuddy/skills/supermap-idesktop/

# iServer Skill
git clone https://github.com/kruie/supermap-iserver-skill.git
# 安装到 ~/.workbuddy/skills/supermap-iserver/
```

### 3. 环境要求

- **SuperMap iDesktopX**: 2025 (11.x)
- **iObjectsPy**: 与 iDesktopX 同版本
- **Python**: 3.10+
- **Java**: 8+ (iObjectsPy 依赖)

## 技术栈

- **MCP SDK**: Model Context Protocol — AI Agent 标准工具接口
- **iObjectsPy**: SuperMap Python SDK — GIS 核心引擎
- **iServer REST API**: GIS 服务管理接口
- **WorkBuddy**: AI Agent 开发平台

## 开发路线

- [x] MCP Server v1.0 — 11 个基础工具
- [x] MCP Server v2.0 — 升级至 53 个工具
- [x] MCP Server v2.1 — 升级至 55 个工具，全量中文化，新增 SQL 查询/删除数据集
- [x] MCP Server v2.2 — 升级至 57 个工具，新增批量导入导出
- [x] MCP Server v3.0 — 升级至 68 个工具，新增工作空间/投影/数据管理/地图管理/地图瓦片
- [x] iDesktopX Skill — 决策树 + 脚本 + 参考文档
- [x] iDesktopX Skill v2.1 — MCP 映射表更新，工具数量同步 55
- [x] iDesktopX Skill v2.2 — 新增 4 个示例场景 (examples/)
- [x] iServer Skill — 工作流 + 脚本 + REST API 参考
- [x] iServer Skill v2.1 — 架构图更新，MCP 工具参考表完善
- [x] 架构设计文档 — v1.0 + v2.0
- [x] 4 个仓库全部创建并推送到 GitHub
- [ ] 真实场景集成测试

## License

MIT License
