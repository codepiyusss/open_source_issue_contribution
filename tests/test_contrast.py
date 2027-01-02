import pytest

from fixit import colors
from fixit.cli import main


def test_contrast_ratio_and_symmetry():
    assert colors.contrast_ratio('#000000', '#ffffff') == pytest.approx(21)
    assert colors.contrast_ratio('#ffffff', '#000000') == pytest.approx(21)
    assert colors.contrast_ratio('#777777', '#ffffff') == pytest.approx(4.478, abs=0.001)


def test_contrast_same_color_and_invalid():
    assert colors.contrast_ratio('#123456', '#123456') == pytest.approx(1)
    with pytest.raises(ValueError):
        colors.contrast_ratio('#12345', '#ffffff')


def test_contrast_command(capsys):
    assert main(['contrast', '#000000', '#ffffff']) == 0
    assert capsys.readouterr().out.strip() == '21.00:1 pass'
    assert main(['contrast', '#777777', '#ffffff']) == 0
    assert capsys.readouterr().out.strip() == '4.48:1 fail'
    assert main(['contrast', '#bad', '#ffffff']) == 1
    assert capsys.readouterr().err
