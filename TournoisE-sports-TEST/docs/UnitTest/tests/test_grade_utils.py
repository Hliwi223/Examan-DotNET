import pytest
from src.grade_utils import get_grade
 # Partitions d'équivalence pour chaque mention
def test_get_grade_Paritions_Equivalence():
    assert get_grade(95) == 'A'  # Partition pour A
    assert get_grade(84) == 'B'  # Partition pour B
    assert get_grade(73) == 'C'  # Partition pour C
    assert get_grade(66) == 'D'  # Partition pour D
    assert get_grade(55) == 'F'  # Partition pour F

    # Valeurs limites
def test_get_grade_Valeurs_limites():
    assert get_grade(90) == 'A'  # Limite supérieure de B et inférieure de A
    assert get_grade(89) == 'B'  # Limite supérieure de B
    assert get_grade(80) == 'B'  # Limite supérieure de C et inférieure de B
    assert get_grade(79) == 'C'  # Limite supérieure de C
    assert get_grade(70) == 'C'  # Limite supérieure de D et inférieure de C
    assert get_grade(69) == 'D'  # Limite supérieure de D
    assert get_grade(60) == 'D'  # Limite supérieure de F et inférieure de D
    assert get_grade(59) == 'F'  # Limite supérieure de F

  