def Set_workspace(category,data):

    title = category.upper() + " INFO"
    Workspace = f"""+----------------------+----------------------+
|{title.center(22)}|     DESCRIPTION      |
|                      |                      |
|                      |                      |
|                      |                      |
+----------------------+----------------------+
| Command                                     |
+---------------------------------------------+
"""

    print(Workspace)
    print(data["info"])
    print(data["description"])