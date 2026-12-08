"""Synthetic integration across design, lessons, assessment and review; no GUI claims."""
import unittest

import helpers
from test_assessment import draft, grading
from test_lifecycle import Pinned


class FullJourney(Pinned):
    def assess(self, name, kind, day):
        item = draft(name, type=kind, comp='a', key='PRIVATE-ANSWER')
        item['objective'] = 'a:o1'
        out = self.ok('assess', 'create', 'demo', '--file', '-', '--ts', day + 'T09:00:00Z', data=item)
        aid = next(word for word in out.split() if word.startswith('asm-'))
        shown = self.ok('assess', 'show', 'demo', aid)
        self.assertNotIn('PRIVATE-ANSWER', shown)
        self.ok('assess', 'submit', 'demo', aid, '--file', '-', '--ts', day + 'T09:01:00Z',
                data={'responses': {'q1': '5', 'q2': 'reason'}})
        self.ok('assess', 'grade', 'demo', aid, '--file', '-', '--ts', day + 'T09:02:00Z', data=grading())
        self.ok('assess', 'commit', 'demo', aid, '--ts', day + 'T09:03:00Z')

    def test_approved_design_to_lesson_and_delayed_review(self):
        self.assertIn('`a:o1`', self.ok('lesson', 'next', 'demo'))
        self.ok('lesson', 'start', 'demo', '--provider', 'codex', '--thread', 'first', '--ts', '2026-02-01T08:00:00Z')
        self.ok('lesson', 'note', 'demo', '--file', '-', data={'concepts_explained': ['synthetic concept']})
        self.ok('lesson', 'await-assessment', 'demo')
        self.assess('first-recall', 'recall', '2026-02-01')
        self.ok('lesson', 'complete', 'demo', '--file', '-', '--ts', '2026-02-01T10:00:00Z',
                data=self.closure(handoff='SYNTHETIC-HANDOFF'))
        self.ok('lesson', 'start', 'demo', '--provider', 'claude', '--thread', 'second', '--ts', '2026-02-02T08:00:00Z')
        brief = self.ok('lesson', 'brief', 'demo')
        self.assertIn('SYNTHETIC-HANDOFF', brief)
        self.assertNotIn('PRIVATE-ANSWER', brief)
        self.ok('lesson', 'complete', 'demo', '--outcome', 'partial', '--file', '-', '--ts', '2026-02-02T10:00:00Z', data=self.closure())
        self.ok('review', 'start', 'demo', '--today', '2026-02-05', '--provider', 'codex', '--ts', '2026-02-05T08:00:00Z')
        self.assess('delayed-recall', 'delayed_review', '2026-02-05')
        self.assertIn('passed independently', self.ok('review', 'complete', 'demo', '--ts', '2026-02-05T10:00:00Z'))
        self.assertIn('retained', self.ok('progress', 'demo', '--today', '2026-02-06'))
        self.ok('validate', '--strict')


if __name__ == '__main__':
    unittest.main()
