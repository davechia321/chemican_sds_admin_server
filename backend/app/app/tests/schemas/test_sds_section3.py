import pytest
from datetime import datetime
from typing import List

from app.schemas.sds_section3 import SdsSection3MaterialBase

@pytest.mark.parametrize(
    "sign,input_min,input_max,expected_min,expected_max",
    [
        # sign=0: 両方Null
        (0, 50.0, 80.0, None, None),
        (0, None, None, None, None),
        (0, 30.0, None, None, None),
        
        # sign=1: min=max
        (1, 50.0, 80.0, 50.0, 50.0),
        (1, 75.0, None, 75.0, 75.0),
        (1, None, 60.0, 60.0, 60.0),
        
        # sign=2,3: max=100 (maxが100じゃない時)
        (2, 20.0, 50.0, 20.0, 100.0),
        (2, None, 50.0, None, 100.0),
        (3, 30.0, 70.0, 30.0, 100.0),
        (3, 45.0, None, 45.0, 100.0),
        # sign=2,3: max=100 (maxが既に100の時)
        (2, 20.0, 100.0, 20.0, 100.0),
        (2, None, 100.0, None, 100.0),
        (3, 30.0, 100.0, 30.0, 100.0),
        (3, 45.0, 100.0, 45.0, 100.0),
        
        # sign=4,5: min=0 (minが0じゃない時)
        (4, 20.0, 80.0, 0.0, 80.0),
        (4, 20.0, None, 0.0, None),
        (5, 30.0, 90.0, 0.0, 90.0),
        (5, None, 70.0, 0.0, 70.0),
        # sign=4,5: min=0 (minが既に0の時)
        (4, 0.0, 80.0, 0.0, 80.0),
        (4, 0.0, None, 0.0, None),
        (5, 0.0, 90.0, 0.0, 90.0),
        (5, 0.0, 70.0, 0.0, 70.0),
    ],
    ids=[
        "sign0_both_values",
        "sign0_both_none",
        "sign0_only_min",
        "sign1_both_values",
        "sign1_only_min",
        "sign1_only_max",
        "sign2_max_not_100",
        "sign2_no_min_max_not_100",
        "sign3_max_not_100",
        "sign3_no_max",
        "sign2_max_already_100",
        "sign2_no_min_max_already_100",
        "sign3_max_already_100",
        "sign3_no_max_already_100",
        "sign4_min_not_0",
        "sign4_no_max_min_not_0",
        "sign5_min_not_0",
        "sign5_no_min",
        "sign4_min_already_0",
        "sign4_no_max_min_already_0",
        "sign5_min_already_0",
        "sign5_no_max_min_already_0",
    ]
)
def test_concentration_normalization(sign, input_min, input_max, expected_min, expected_max):
    """concentration_inequality_signに基づく正規化のテスト"""
    data = {
        "material_name": "Test Material",
        "concentration": "test",
        "encs_number": "ENCS123",
        "ishl_number": "ISHL123",
        "is_stated": True,
        "concentration_inequality_sign": sign,
        "concentration_unit": "%",
        "concentration_min": input_min,
        "concentration_max": input_max,
        "cas_list": []
    }
    
    material = SdsSection3MaterialBase(**data)
    
    assert material.concentration_min == expected_min
    assert material.concentration_max == expected_max
