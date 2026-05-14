import os
from cozepy import Coze, TokenAuth, COZE_CN_BASE_URL

COZE_API_TOKEN="pat_LhPJ4L4TzEbVOqmRVwG03Fx8TY9DSlrUXktd95m9uKvnm5l5eycn1u8nf8gvme3s"
BOT_ID = "7637362025349251110" #成语接龙
USER_ID = "2417168492011209" #OWNER
WORKSPACE_ID = "7380930982020415539"

if not COZE_API_TOKEN:
    raise Exception("请设置环境变量COZE_API_TOKEN")

def get_space_list():
    """
    获取空间列表
    """
    coze = Coze(
        auth = TokenAuth(COZE_API_TOKEN),
        base_url = COZE_CN_BASE_URL
    )

    try:
        space_list = coze.workspaces.list()
        print(space_list.items)
        print(space_list._items)
        for i,workspace in enumerate(space_list):
            print(f"空间 {i + 1}:")
            print(f"  名称: {workspace.name}")
            print(f"  ID: {workspace.id}")
            print(f"  角色: {workspace.role_type}")
            print(f"  类型: {workspace.workspace_type}")
            print()
    except Exception as e:
        print(f"获取空间列表失败:{str(e)}")

if __name__ == '__main__':
    get_space_list()
