import requests
import os

# ================= 配置区域 =================
# ⚠️ 请将此处替换为你在 Coze 平台申请的个人访问令牌 (PAT)
# 建议在实际项目中通过环境变量获取，避免硬编码泄露
ACCESS_TOKEN = "pat_LhPJ4L4TzEbVOqmRVwG03Fx8TY9DSlrUXktd95m9uKvnm5l5eycn1u8nf8gvme3s"

# 定义 API 基础地址 (中国区)
BASE_URL = "https://api.coze.cn"

# 通用请求头
HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json",
}


# ===========================================

def get_workspace_list():
    """
    功能：查看空间列表
    接口：GET /v1/workspaces
    """
    url = f"{BASE_URL}/v1/workspaces"

    # 查询参数：分页设置
    params = {
        "page_num": 1,  # 页码
        "page_size": 20  # 每页数量
    }

    print(f"🚀 正在请求: {url}")
    response = requests.get(url, headers=HEADERS, params=params)

# ... existing code ...
    if response.status_code == 200:
        data = response.json()
        if data.get("code") == 0:
            print("✅ 获取空间列表成功！")
            workspaces = data.get("data", {}).get("workspaces", [])
            for ws in workspaces:
                print(f"   - ID: {ws['id']}, 名称: {ws['name']}")
            return workspaces
        else:
            print(f"❌ 业务错误: {data.get('msg')}")
# ... existing code ...

    else:
        print(f"❌ 请求失败: {response.status_code} - {response.text}")
    return []


def get_workspace_members(workspace_id):
    """
    功能：查看指定空间的成员列表
    接口：GET /v1/workspaces/{workspace_id}/members
    """
    url = f"{BASE_URL}/v1/workspaces/{workspace_id}/members"

    # 查询参数：分页设置
    params = {
        "page_num": 1,
        "page_size": 20
    }

    print(f"\n🔍 正在请求成员列表: {url}")
    response = requests.get(url, headers=HEADERS, params=params)

    if response.status_code == 200:
        data = response.json()
        if data.get("code") == 0:
            print("✅ 获取成员列表成功！")
            members = data.get("data", {}).get("items", [])
            for member in members:
                # 注意：根据API版本不同，字段可能略有差异，这里打印常见字段
                print(f"   - 用户ID: {member.get('user_id')}, 角色: {member.get('role_type')}")
            return members
        else:
            print(f"❌ 业务错误: {data.get('msg')}")
    else:
        print(f"❌ 请求失败: {response.status_code} - {response.text}")
    return []


# ================= 执行流程 =================
if __name__ == "__main__":
    # 1. 先获取空间列表
    spaces = get_workspace_list()
    print("git-test")
    print("git-test2")
    print("hot-fix2")
    print("master异常合并")
    print("热修异常合并")
    print("push-test")
    print("pull-test")
    # 2. 如果有空间，取第一个空间演示查询成员
    if spaces:
        target_space_id = spaces[0]['id']
        # 3. 获取该空间的成员
        get_workspace_members(target_space_id)
