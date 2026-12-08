from eta import eta_hours

def test_standard_250_km_adds_two_full_hundreds():
    distance = 250                    # Arrange
    result = eta_hours(distance, False)   # Act
    assert result == 26        
    
def test_standard_zero_km_takes_24_hours():
    distance = 0                      # Arrange
    result = eta_hours(distance, False)   # Act
    assert result == 24

def test_express_250_km_halves_total():
    distance = 250                    # Arrange
    result = eta_hours(distance, True)    # Act
    assert result == 13

def test_express_zero_km_gives_smallest_express_12():
    distance = 0                      # Arrange
    result = eta_hours(distance, True)    # Act
    assert result == 12

def test_standard_99_km_has_no_extra_hours():
    distance = 99                     # Arrange
    result = eta_hours(distance, False)   # Act
    assert result == 24

def test_standard_100_km_adds_one_hour():
    distance = 100                    # Arrange
    result = eta_hours(distance, False)   # Act
    assert result == 25

def test_express_odd_total_gives_half_hour():
    distance = 150                    # Arrange
    result = eta_hours(distance, True)    # Act
    assert result == 12.5
    
def test_negative_distance_raises_value_error():
    distance = -10                    # Arrange
    try:
        result = eta_hours(distance, False)   # Act
    except ValueError as e:
        assert str(e) == "distance_km must not be negative"
    else:
        assert False, "Expected ValueError for negative distance"