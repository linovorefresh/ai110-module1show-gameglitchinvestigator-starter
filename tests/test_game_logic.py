from logic_utils import check_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a ('Win', '🎉 Correct!')
    result = check_guess(50, 50)
    assert result == ('Win', '🎉 Correct!')

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be ('Too High', '📉 Go LOWER!')
    result = check_guess(60, 50)
    assert result == ('Too High', '📉 Go LOWER!')

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be ('Too Low', '📈 Go HIGHER!')
    result = check_guess(40, 50)
    assert result == ('Too Low', '📈 Go HIGHER!')

def test_winning_guess_at_boundaries():
    # check_guess should recognize a win at both ends of the valid range,
    # not just the mid-range values covered by test_winning_guess.
    assert check_guess(1, 1) == ('Win', '🎉 Correct!')        # low boundary (shared by all difficulties)
    assert check_guess(100, 100) == ('Win', '🎉 Correct!')    # high boundary (max of Normal difficulty)
