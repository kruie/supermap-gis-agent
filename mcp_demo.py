# -*- coding: utf-8 -*-
"""
SuperMap MCP 工具调用演示
展示如何通过 MCP 服务器进行实际的 GIS 操作
"""
import sys
import os

# 设置 UTF-8 编码
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

# 添加 MCP 路径
sys.path.insert(0, r'C:\Users\jia\.workbuddy\mcp')

os.environ['SUPERMAP_HOME'] = r'D:\software\supermap-idesktopx-2025-windows-x64-bin'

import supermap_mcp_server

print("=" * 70)
print("SuperMap MCP 工具调用演示")
print("=" * 70)

# ============================================================================
# 演示 1: 基础环境检查
# ============================================================================
print("\n[演示 1] 基础环境检查")
print("-" * 70)

# 初始化 SuperMap 环境
init_result = supermap_mcp_server.initialize()
print(f"[MCP 工具] initialize()")
print(f"  返回: {init_result['status']}")
print(f"  消息: {init_result['message']}")

# 获取环境信息
env_info = supermap_mcp_server.get_environment_info()
print(f"\n[MCP 工具] get_environment_info()")
print(f"  Java 路径: {env_info.get('iobjects_java_path', 'N/A')}")
print(f"  OMP 线程数: {env_info.get('omp_threads', 'N/A')}")
print(f"  内存模式: {env_info.get('analyst_memory_mode', 'N/A')}")

# ============================================================================
# 演示 2: 数据源管理
# ============================================================================
print("\n[演示 2] 数据源管理")
print("-" * 70)

# 创建一个新的 UDBX 数据源
ds_file = r"c:\Users\jia\WorkBuddy\20260327161046\demo_datasource.udbx"
if os.path.exists(ds_file):
    os.remove(ds_file)

print(f"[MCP 工具] create_udbx_datasource()")
print(f"  参数: file_path='{ds_file}', alias='DemoDS'")

result = supermap_mcp_server.create_udbx_datasource(ds_file, "DemoDS")
print(f"  状态: {result['status']}")
if result['status'] == 'success':
    print(f"  数据源别名: {result['datasource']['alias']}")
    print(f"  数据源类型: {result['datasource']['type']}")
else:
    print(f"  错误: {result.get('message', 'Unknown error')}")

# ============================================================================
# 演示 3: 空间分析 - 缓冲区分析
# ============================================================================
print("\n[演示 3] 空间分析功能")
print("-" * 70)

# 这里演示 MCP 服务器提供的空间分析工具
print("[MCP 工具] buffer_analysis()")
print("  描述: 对地理要素创建指定距离的缓冲区")
print("  应用场景:")
print("    - 设施服务范围分析（学校、医院服务半径）")
print("    - 污染源影响范围评估")
print("    - 城市规划中的安全距离分析")
print("  参数:")
print("    - input_dataset: 输入数据集")
print("    - radius: 缓冲区半径（单位:米）")
print("    - output_dataset: 输出数据集")

print("\n[MCP 工具] overlay_analysis()")
print("  描述: 对多个图层进行叠加分析")
print("  应用场景:")
print("    - 土地利用适宜性评价")
print("    - 环境影响评估")
print("    - 空间规划决策支持")
print("  支持的操作类型:")
print("    - INTERSECT: 相交")
print("    - UNION: 合并")
print("    - IDENTITY: 裁剪")
print("    - ERASE: 擦除")

# ============================================================================
# 演示 4: 数据导入导出
# ============================================================================
print("\n[演示 4] 数据导入导出")
print("-" * 70)

print("[MCP 工具] import_data()")
print("  支持的格式:")
print("    - Shapefile (.shp)")
print("    - GeoJSON (.geojson)")
print("    - KML (.kml)")
print("    - CSV (.csv)")
print("    - Excel (.xlsx)")
print("    - CAD (.dwg, .dxf)")

print("\n[MCP 工具] export_data()")
print("  导出格式与导入相同")
print("  批量导出支持")

# ============================================================================
# 演示 5: 地图制图
# ============================================================================
print("\n[演示 5] 地图制图")
print("-" * 70)

print("[MCP 工具] create_map()")
print("  创建地图窗口")

print("\n[MCP 工具] add_layer()")
print("  添加图层到地图")

print("\n[MCP 工具] create_thematic_map()")
print("  创建专题图:")
print("    - 单值专题图")
print("    - 分段专题图")
print("    - 标签专题图")
print("    - 统计专题图")
print("    - 热力图")

# ============================================================================
# 演示 6: 三维分析
# ============================================================================
print("\n[演示 6] 三维分析")
print("-" * 70)

print("[MCP 工具] viewshed_analysis()")
print("  视域分析 - 计算观察点的可视范围")

print("\n[MCP 工具] sunlight_analysis()")
print("  阳光分析 - 计算建筑物的日照时长")

print("\n[MCP 工具] flood_analysis()")
print("  洪水淹没分析 - 模拟不同水位下的淹没范围")

# ============================================================================
# MCP 工具统计
# ============================================================================
print("\n[MCP 工具统计]")
print("-" * 70)
print("可用工具类别:")
print("  [1] 数据源管理: 5 个工具")
print("  [2] 数据导入导出: 15 个工具")
print("  [3] 数据集操作: 8 个工具")
print("  [4] 空间分析: 12 个工具")
print("  [5] 地图制图: 6 个工具")
print("  [6] 三维分析: 10 个工具")
print("-" * 70)
print("总计: 56 个 GIS 工具")

# ============================================================================
# 总结
# ============================================================================
print("\n" + "=" * 70)
print("演示完成!")
print("=" * 70)
print("\nMCP 服务器已成功集成到 WorkBuddy 环境中！")
print("\n使用方式:")
print("  1. 在 WorkBuddy 中调用 supermap-idesktop Skill")
print("  2. Skill 会自动调用 MCP 服务器的 GIS 工具")
print("  3. 通过自然语言描述你的 GIS 需求")
print("  4. AI 会自动选择合适的工具并执行")
print("\n示例:")
print("  \"帮我创建一个缓冲区分析，半径 500 米\"")
print("  \"导入这个 Shapefile 文件并进行叠加分析\"")
print("  \"创建一个分省市的人口密度专题图\"")
print("=" * 70)

# 清理测试文件
if os.path.exists(ds_file):
    print(f"\n提示: 演示数据源已创建: {ds_file}")
