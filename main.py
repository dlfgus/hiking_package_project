# main.py

from hiking_package import DetailRecord, get_total_dist, check_goal, show_all

records = []
goal = 0.0


def add_record():
    """입력값을 입력한다"""
    print("\n----- 새로운 기록 추가 -----")
    date = input("날짜 (예: 2026-06-01): ")
    time = int(input("소요 시간 (분): "))
    dist = float(input("거리 (km): "))
    stick_input = input("등산 스틱 사용? (y/n): ")
    stick = stick_input.lower() == 'y' #대소문자 구분
    steps = int(input("걸음 수 (보): "))

    r = DetailRecord(date, time, dist, stick, steps)
    records.append(r)
    print("기록이 추가되었습니다!")


def show_records():
    """전체기록을 출력한다"""
    show_all(records)


def show_total():
    """누적거리 출력한다."""
    total = get_total_dist(records)
    print(f"\n총 누적 거리: {total}km")


def set_goal():
    """목표거리 설정한다"""
    global goal
    goal = float(input("\n목표 거리 (km): "))
    print(f"목표 거리가 {goal}km 로 설정되었습니다!")


def show_goal():
    """목표달성도 출력한다"""
    if goal == 0.0:
        print("\n목표 거리를 먼저 설정해 주세요.")
        return
    total = get_total_dist(records)
    print(f"\n{check_goal(total, goal)}")


menu = {
    '1': ('새로운 등산 기록 추가', add_record),  #
    '2': ('전체 기록 조회', show_records),
    '3': ('총 누적 거리 확인', show_total),
    '4': ('목표 거리 설정', set_goal),
    '5': ('목표 달성도 확인', show_goal),
    '6': ('종료', None),
}


def show_menu():
    """메뉴 출력한다."""
    print("\n-----------------------------")
    print("       등산 기록 관리자")
    print("-----------------------------")
    for num, (name, _) in menu.items():
        print(f"{num}. {name}")
    print("-----------------------------")


def run():
    """등산 기록관리자를 실행한다"""
    print("등산 기록 관리자를 시작합니다!")

    while True:
        show_menu()
        choice = input("메뉴를 선택하세요 (1~6): ")

        if choice not in menu:
            print("올바른 번호를 입력해 주세요.")
            continue

        _, action = menu[choice]

        if choice == '6':
            print("프로그램을 종료합니다.")
            break

        action()


if __name__ == "__main__":
    run()
