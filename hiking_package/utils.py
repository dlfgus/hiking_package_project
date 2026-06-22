# hiking_package/utils.py


def get_total_dist(records):
    """누적 거리 계산

    >>> from hiking_package.core import HikingRecord
    >>> r1 = HikingRecord('2026-06-01', 60, 3.0)
    >>> r2 = HikingRecord('2026-06-02', 90, 5.0)
    >>> get_total_dist([r1, r2])
    8.0
    """
    total = 0.0
    for r in records:
        total += r.dist
    return total


def check_goal(total, goal):
    """목표달성을 확인

    >>> check_goal(5.0, 10.0)
    '현재까지 5.0km 달성! 목표(10.0km)의 50.0% 완료'
    >>> check_goal(12.0, 10.0)
    '목표 달성! 총 12.0km (목표: 10.0km)'
    """
    if goal <= 0:
        return "목표 거리가 설정되지 않았습니다."

    percent = (total / goal) * 100

    if total >= goal:
        return f"목표 달성! 총 {total}km (목표: {goal}km)"

    return f"현재까지 {total}km 달성! 목표({goal}km)의 {percent:.1f}% 완료"


def show_all(records):
    """전체 등산 기록 출력"""
    if len(records) == 0:
        print("저장된 기록이 없습니다.")
        return

    print("\n전체 등산 기록")
    for i, r in enumerate(records):
        print(f"{i + 1}. {r.get_summary()}")
    print("------------------\n")
