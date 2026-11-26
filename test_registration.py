from registration import calculate_fee


def test_student_fee():
    assert calculate_fee("Student", 3) == 300


def test_faculty_fee():
    assert calculate_fee("Faculty", 2) == 500


def test_industry_fee():
    assert calculate_fee("Industry", 4) == 2000