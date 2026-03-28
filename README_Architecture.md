# SuperMapGisAgent 架构文档

## 版本历史

- **v2.0 (2026-03-28)**: 优化版架构 - 性能、智能化、稳定性全面升级
- **v1.0 (2026-03-28)**: 初始版本

## 文档列表

- [`SuperMapGisAgent_Architecture.md`](SuperMapGisAgent_Architecture.md) - v1.0 初始架构
- [`SuperMapGisAgent_Architecture_Optimized.md`](SuperMapGisAgent_Architecture_Optimized.md) - v2.0 优化架构
- [`MCP_Integration_Test_Report.md`](MCP_Integration_Test_Report.md) - MCP 集成测试报告

## 快速开始

### v2.0 优化特性

1. **智能决策层**: 意图识别、任务规划、智能推荐
2. **插件系统**: 动态加载自定义工具
3. **性能优化**: 异步执行、缓存池、连接池
4. **错误处理**: 智能分类、自动重试
5. **监控运维**: 全链路监控、日志聚合、告警系统

### 性能提升

- 响应时间: **60-75% 提升**
- 并发能力: **4-8x**
- 错误恢复: **100% 自动化**

## 架构层次

```
用户层
  ↓
WorkBuddy 平台层
  ↓
智能决策层 (v2.0 新增)
  ↓
SuperMap Skill 层
  ↓
MCP 工具层
  ↓
iObjectsPy SDK 层
  ↓
SuperMap iDesktopX 层
  ↓
数据持久层 (v2.0 新增)
  ↓
监控运维层 (v2.0 新增)
```

## 相关资源

- **MCP 服务器**: https://github.com/kruie/supermap-mcp-server
- **iDesktop Skill**: https://github.com/kruie/supermap-idesktop-skill
- **iServer Skill**: https://github.com/kruie/supermap-iserver-skill

## License

MIT License
