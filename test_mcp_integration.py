"""Test script for MCP server integration"""
import sys
import os

# Add MCP directory to path
sys.path.insert(0, r'C:\Users\jia\.workbuddy\mcp')

try:
    # Set environment variable
    os.environ['SUPERMAP_HOME'] = r'D:\software\supermap-idesktopx-2025-windows-x64-bin'

    # Import the MCP server module
    import supermap_mcp_server

    print("=" * 60)
    print("Testing MCP Server Integration")
    print("=" * 60)

    # Test 1: Initialize SuperMap environment
    print("\n[Test 1] Initialize SuperMap iObjectsPy...")
    init_result = supermap_mcp_server.initialize()
    print(f"Status: {init_result['status']}")
    print(f"Message: {init_result['message']}")

    # Test 2: Get environment info
    print("\n[Test 2] Get environment information...")
    env_info = supermap_mcp_server.get_environment_info()
    print(f"Status: {env_info['status']}")
    if env_info['status'] == 'success':
        print(f"Java Path: {env_info.get('iobjects_java_path', 'N/A')}")
        print(f"OMP Threads: {env_info.get('omp_threads', 'N/A')}")
        print(f"Memory Mode: {env_info.get('analyst_memory_mode', 'N/A')}")
    else:
        print(f"Error: {env_info.get('message', 'Unknown error')}")

    # Test 3: Create a memory datasource
    print("\n[Test 3] Create a memory datasource...")
    ds_result = supermap_mcp_server.create_memory_datasource("TestDS")
    print(f"Status: {ds_result['status']}")
    print(f"Message: {ds_result.get('message', 'N/A')}")

    print("\n" + "=" * 60)
    print("MCP Server Integration Test Completed!")
    print("=" * 60)

except ImportError as e:
    print(f"Import Error: {e}")
    print("Make sure iobjectspy is installed")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
