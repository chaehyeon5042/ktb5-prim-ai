import os
import workspace

class Command:

    def __init__(self): #Command라는 객체를 생성할떄 가지는 속성의 초기값
        self.current_category = "world"
        self.changing_catergory = ["world", "character", "area", "rule", "item"]

    def input(self):
        #삽입전단계, 이 명령어 이후 자연어 입력해서 내용이 들어감
        pass

    def move(self): #입력하려는 카테고리변환 예시는 세계관 -> 캐릭터
        target = input("changing catergoty:")

        if target in self.changing_catergory:
            self.current_category = target

            os.system("clear")
            workspace.Set_workspace(self.current_category)
            print("현재 위치 :", self.current_category)
            
        else:
            print("존재하지 않는 카테고리 입니다.")
        pass

        
    def init(self):
        #해당 카테고리 초기화
        print("초기화 명령어 작동")
        pass
    def delete(self):
        #카테고리의 내용 삭제, 이 내용을 입력하고, 해당 카테고리의 특정 부분을 제거함
        pass

    def exit(self): #프로그램을 종료하는 명령어
       exit()

    def run(self): #워크스페이스가 켜지고, 명령어를 입력받게 하는 상태
        while True:
            user_command = input(">>")

            if user_command == "move":
                self.move()

            elif user_command == "exit":
                return

            else:
                print("Wrong Command")