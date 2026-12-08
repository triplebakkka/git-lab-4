def eta_hours(distance_km, express):
    if distance_km < 0:
        raise ValueError("distance_km must not be negative")
    total = 24 + int(distance_km // 100)
    if express:
        return max(total / 2, 4)
    return total