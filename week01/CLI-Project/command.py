import os
import workspace
import universe

class Command:

    def __init__(self): #Command라는 객체를 생성할떄 가지는 속성의 초기값
        self.universe = universe.Universe()
        self.current_category = "world" #카테고리의 초기값은 world
        self.changing_category = self.universe.data.keys() #유니버스에 있는 데이터를 키로 목표하는 카테고리를 설정 할 수 있도록
        

    def input(self): #삽입전단계, 이 명령어 이후 자연어 입력해서 내용이 들어감
             category = self.universe.data[self.current_category] #현재의 카테고리를 참조할 수 있게 만들어주기
             target = input("입력할 영역을 선택해 주세요 (info/description) : ")

             if target == "info":
                print("info 입력 입니다.")

                for key in category["info"]:
                    text = input(f"{key} :")
                    category["info"][key] = text

             elif target == "description":
                print("description 입력 입니다")
                text = input("입력할 내용을 적어주세요 ")
                category["description"] = text
                print(category["description"]) # 저장 확인용
    
             else:
                print("잘못된 명령입니다.")
    

    def move(self): #입력하려는 카테고리변환 예시는 세계관 -> 캐릭터
        target = input("changing catergoty:")

        if target in self.changing_category:
            self.current_category = target

            os.system("clear")
            workspace.Set_workspace(self.current_category,self.universe.data [self.current_category])
            print("현재 위치 :", self.current_category)
            
        else:
            print("존재하지 않는 카테고리 입니다.")

    def clear_info(self):
        category = self.universe.data[self.current_category] #현재의 카테고리를 참조할 수 있게 만들어주기
        for key in category["info"]:
                category["info"][key] = ""
        

    def clear_description(self):
        category = self.universe.data[self.current_category] #현재의 카테고리를 참조할 수 있게 만들어주기
        category["description"] = ""


    def init(self): #카테고리의 내용 삭제, info 와 description 모두 백지로
        self.clear_info()
        self.clear_description()
        print("현재 카테고리가 초기화되었습니다.")
        
    def delete(self): #카테고리의 내용 삭제, 이 내용을 입력하고, 해당 카테고리의 특정 부분을 제거함 info/description중 하나를 싹 비우는 것
        target = input("삭제할 영역을 선택해 주세요 (info/description) : ")
        
        if target == "info":
            print("info 삭제 되었습니다.")
            self.clear_info()
        
        elif target == "description":
            print("description 삭제 되었습니다.")
            self.clear_description()

        else:
            print("잘못된 명령입니다")

    def show(self): #화면 새로고침
        os.system("clear")
        workspace.Set_workspace(self.current_category, self.universe.data[self.current_category])


    def run(self): #워크스페이스가 켜지고, 명령어를 입력받게 하는 상태
        while True:
            user_command = input(">>")

            if user_command == "move":
                self.move()

            elif user_command == "exit":
                return

            elif user_command == "input":
                self.input()

            elif user_command == "init":
                self.init()

            elif user_command == "delete":
                self.delete()

            elif user_command == "show":
                self.show()

            else:
                print("Wrong Command")