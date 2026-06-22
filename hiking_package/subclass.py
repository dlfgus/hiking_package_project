# hiking_package/subclass.py

from hiking_package.core import HikingRecord


class DetailRecord(HikingRecord):
    """스틱 사용 여부와 걸음 수를 추가로 기록하는 자식 클래스입니다.

    >>> r = DetailRecord('2026-06-01', 120, 5.0, True, 8000)
    >>> r.steps
    8000
    """

    def __init__(self, date, time, dist, stick, steps):
        """부모 클래스 속성을 이어받고, 스틱 여부와 걸음 수를 추가로 초기화합니다."""
        super().__init__(date, time, dist)
        self.stick = stick
        self.steps = steps

    def get_summary(self):
        """스틱 여부와 걸음 수를 포함한 상세 요약 문자열을 반환합니다.

        >>> r = DetailRecord('2026-06-01', 120, 5.0, True, 8000)
        >>> r.get_summary()
        '날짜: 2026-06-01 | 소요 시간: 120분 | 거리: 5.0km | 스틱: 사용 | 걸음수: 8000보'
        """
        stick_text = "사용" if self.stick else "미사용"
        return f"{super().get_summary()} | 스틱: {stick_text} | 걸음 수: {self.steps}보"

    def _is_valid_steps(self):
        """걸음 수가 0보다 큰지 확인합니다."""
        return self.steps > 0
