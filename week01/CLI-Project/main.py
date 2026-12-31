import opening
import workspace
import os
import command
import universe

def main():
    opening.opening() # 오프닝 페이지 열기
    input()           # 엔터입력까지 화면 대기
    os.system("clear") # 화면 초기화

    controller = command.Command() #제어 변수 커맨드 모듈의 커맨드 클래스
    workspace.Set_workspace(controller.current_category, controller.universe.data[controller.current_category]
)
    controller.run()



    

if __name__ == "__main__":
    main()
