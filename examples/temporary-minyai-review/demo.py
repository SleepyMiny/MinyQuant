"""A small, in-memory review exercise using fictional exhibition reminders."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Proposal:
    title: str
    when: datetime
    revision: int


class ReviewNotebook:
    def __init__(self):
        self.proposals: dict[str, Proposal] = {}
        self.agenda: dict[str, Proposal] = {}

    def propose(self, reference: str, title: str, when: datetime) -> Proposal:
        if when.utcoffset() is None:
            raise ValueError("시간대를 지정해 주세요.")
        previous = self.proposals.get(reference)
        revision = previous.revision + 1 if previous else 1
        proposal = Proposal(title, when, revision)
        self.proposals[reference] = proposal
        self.agenda.pop(reference, None)
        return proposal

    def confirm(self, reference: str, revision: int) -> None:
        proposal = self.proposals[reference]
        if revision != proposal.revision:
            raise ValueError("시각이 바뀌었습니다. 최신 제안을 확인해 주세요.")
        self.agenda[reference] = proposal


if __name__ == "__main__":
    book = ReviewNotebook()
    ref = "exhibit-a"
    morning = datetime.fromisoformat("2030-05-10T10:00:00+09:00")
    afternoon = morning.replace(hour=14)
    first = book.propose(ref, "전시 모형 반납", morning)
    print(f"제안 직후: 확정 일정 {len(book.agenda)}건")
    book.confirm(ref, first.revision)
    print(f"첫 확인: {book.agenda[ref].when:%H:%M} {book.agenda[ref].title}")
    updated = book.propose(ref, first.title, afternoon)
    print(f"시각 정정 후: 확정 일정 {len(book.agenda)}건")
    try:
        book.confirm(ref, first.revision)
    except ValueError as error:
        print(f"이전 화면에서 확인: {error}")
    book.confirm(ref, updated.revision)
    book.confirm(ref, updated.revision)
    print(f"최종 일정: {book.agenda[ref].when:%H:%M} {book.agenda[ref].title} ({len(book.agenda)}건)")
