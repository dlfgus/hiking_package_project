# hiking_package/core.py


class HikingRecord:
    """등산 기록을 저장하는 부모 클래스입니다.

    >>> r = HikingRecord('2026-06-01', 120, 5.0)
    >>> r.get_summary()
    '날짜: 2026-06-01 | 소요 시간: 120분 | 거리: 5.0km'
    """

    def __init__(self, date, time, dist):
        """날짜, 소요 시간, 거리를 초기화합니다."""
        self.date = date
        self.time = time
        self.dist = dist

    def get_summary(self):
        """기록의 요약 문자열을 반환합니다.

        >>> r = HikingRecord('2026-06-01', 90, 3.5)
        >>> r.get_summary()
        '날짜: 2026-06-01 | 소요 시간: 90분 | 거리: 3.5km'
        """
        return f"날짜: {self.date} | 소요 시간: {self.time}분 | 거리: {self.dist}km"

    def _is_valid(self):
        """거리가 0보다 큰지 확인합니다."""
        return self.dist > 0
