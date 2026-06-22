# tests/test_core.py

from hiking_package.core import HikingRecord
from hiking_package.subclass import DetailRecord
from hiking_package.utils import get_total_dist, check_goal


def test_hiking_record_summary():
    """부모 클래스 요약 문자열이 올바르게 나오는지 확인합니다."""
    r = HikingRecord('2025-06-01', 90, 3.5)
    assert r.get_summary() == '날짜: 2025-06-01 | 소요 시간: 90분 | 거리: 3.5km'


def test_detail_record_stick():
    """자식 클래스 요약에 스틱 사용이 포함되는지 확인합니다."""
    r = DetailRecord('2025-06-01', 120, 5.0, True, 8000)
    assert '스틱: 사용' in r.get_summary()


def test_detail_record_steps():
    """자식 클래스 요약에 걸음 수가 포함되는지 확인합니다."""
    r = DetailRecord('2025-06-01', 120, 5.0, True, 8000)
    assert '걸음 수: 8000보' in r.get_summary()


def test_detail_record_inherits_date():
    """자식 클래스가 부모에서 날짜를 올바르게 상속받는지 확인합니다."""
    r = DetailRecord('2025-07-15', 60, 4.0, False, 5000)
    assert r.date == '2025-07-15'


def test_get_total_dist():
    """여러 기록의 거리 합계가 맞는지 확인합니다."""
    r1 = HikingRecord('2025-06-01', 60, 3.0)
    r2 = HikingRecord('2025-06-02', 90, 5.0)
    assert get_total_dist([r1, r2]) == 8.0


def test_check_goal_achieved():
    """목표 달성 시 올바른 문자열이 나오는지 확인합니다."""
    result = check_goal(12.0, 10.0)
    assert '목표 달성!' in result


def test_empty_records():
    """기록이 없을 때 총 거리가 0이 되는지 확인합니다."""
    assert get_total_dist([]) == 0.0


def test_goal_not_set():
    """목표 거리가 0일 때 안내 문자열이 나오는지 확인합니다."""
    result = check_goal(5.0, 0)
    assert '설정되지 않았습니다' in result
