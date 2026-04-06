"""
Program Name: test_rotation_utils.py
Author: Damchhig Lama
Purpose: This file contains pytest test cases to verify that the adjust_rotation
function works correctly for different inputs including positive, negative,
and invalid values.
Starter Code: rotation_utils.py provided by instructor
Date: April 6, 2026
"""

import pytest
from rotation_utils import adjust_rotation


# Standard test cases

def test_positive_within_range():
    assert adjust_rotation(100) == 100

def test_positive_over_360():
    assert adjust_rotation(460) == 100

def test_large_positive():
    assert adjust_rotation(820) == 100

def test_negative_small():
    assert adjust_rotation(-100) == 260

def test_negative_large():
    assert adjust_rotation(-460) == 260

def test_negative_very_large():
    assert adjust_rotation(-820) == 260

def test_non_numeric_input():
    with pytest.raises(TypeError):
        adjust_rotation("abc")


# Optional edge cases

def test_zero():
    assert adjust_rotation(0) == 0

def test_360():
    assert adjust_rotation(360) == 0

def test_720():
    assert adjust_rotation(720) == 0

def test_float_positive():
    assert adjust_rotation(100.5) == 100.5

def test_float_negative():
    assert adjust_rotation(-45.5) == 314.5