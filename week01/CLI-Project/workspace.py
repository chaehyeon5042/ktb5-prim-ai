import command
import universe
import os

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
    print("info 영역에 들어갈 정보들")
    for key, value in data ["info"].items(): # data의 info 딕셔너리에서 키와 값을 한 쌍씩 가져와 순회
        text = f"{key} : {value}"
        
        print() #줄 간격 띄우기
        print(text)

    description = data["description"]
    print() #줄 간격 띄우기
    print("description 영역에 들어갈 정보들")
    print() #줄 간격 띄우기
    print(description)