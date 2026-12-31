import os
import workspace
import universe

class Command:

    def __init__(self): #Command라는 객체를 생성할떄 가지는 속성의 초기값
        self.universe = universe.Universe()
        self.current_category = "world"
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

            elif user_command == "input":
                self.input()


            else:
                print("Wrong Command")