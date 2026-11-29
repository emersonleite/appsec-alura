import unittest
from datetime import date

from update_progress import estimate_end_date


class EstimateEndDateTests(unittest.TestCase):
    def test_subtracts_days_ahead_from_planned_end(self):
        content = """\
## Cronograma Diário (28/11/2026 a 05/03/2027)

| Dia | Data | Fase / Módulo | Aula | Vídeo | Tempo Real |
| Dia 01 | 28/11/2026 | Base | Aula 1 | 49 min | 69 min |
| Dia 02 | 29/11/2026 | Base | Aula 1 | 49 min | 69 min |
| Dia 03 | 30/11/2026 | Base | Aula 2 | 44 min | 62 min |
| Dia 04 | 01/12/2026 | Base | Aula 2 | 44 min | 62 min |

## Checklist de Progresso
"""

        estimate = estimate_end_date(
            content,
            completed_minutes=186,
            total_minutes=5676,
            today=date(2026, 11, 29),
        )

        self.assertEqual(estimate, date(2027, 3, 3))


if __name__ == "__main__":
    unittest.main()
