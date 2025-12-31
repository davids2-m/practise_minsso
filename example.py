def show_menu():
    print("\n--- 할 일 관리자 ---")
    print("1. 할 일 추가")
    print("2. 할 일 목록 보기")
    print("3. 할 일 삭제")
    print("4. 종료")
    return input("원하는 작업 번호를 입력하세요: ")

def main():
    todo_list = []
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            task = input("추가할 할 일을 입력하세요: ")
            todo_list.append(task)
            print(f"'{task}' 항목이 추가되었습니다.")
            
        elif choice == '2':
            print("\n--- 현재 할 일 목록 ---")
            if not todo_list:
                print("목록이 비어 있습니다.")
            for i, task in enumerate(todo_list, 1):
                print(f"{i}. {task}")
                
        elif choice == '3':
            if not todo_list:
                print("삭제할 항목이 없습니다.")
                continue
            try:
                num = int(input("삭제할 번호를 입력하세요: "))
                removed = todo_list.pop(num - 1)
                print(f"'{removed}' 항목이 삭제되었습니다.")
            except (ValueError, IndexError):
                print("올바른 번호를 입력해주세요.")
                
        elif choice == '4':
            print("프로그램을 종료합니다. 좋은 하루 되세요!")
            break
        else:
            print("잘못된 입력입니다. 다시 선택해주세요.")

if __name__ == "__main__":
<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD

    main() # 4번째 수정-새로운 선로1
=======
    main() # 5번째 수정
>>>>>>> 68fccd4 (5번째 주석)
=======
<<<<<<< HEAD
    main() # 4번째 수정-새로운 선로1
=======
    main() # 7번째 수정
>>>>>>> 8b7d3ac (7번째 주석)
=======

    main() # 7번째 수정

>>>>>>> 981dfcd (5번째_1 주석)
>>>>>>> 558f4f8 (5번째_1 주석)
=======
    main() # 6번째 수정
>>>>>>> 0dddd28 (6번째 주석)
=======
    main() # 7번째 수정
>>>>>>> 8b7d3ac (7번째 주석)
