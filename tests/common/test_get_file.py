from __future__ import annotations

from unittest.mock import mock_open, patch

from common.get_file import pull_file, submit_answer


def test_pull_file():
    with patch("requests.Session") as mock_session:
        mock_session().get().text = ""
        with patch("builtins.open", mock_open()) as mock_open_file:
            pull_file(0, 0)
    mock_open_file.assert_called_with("y_0/input_day0.txt", "w")


def test_submit_answer_correct():
    with patch("requests.Session") as mock_session:
        mock_session().post().text = "That's the right answer!"
        assert submit_answer(0, 0, 1, 42) == "correct"


def test_submit_answer_wrong():
    with patch("requests.Session") as mock_session:
        mock_session().post().text = (
            "That's not the right answer; your answer is too high."
        )
        assert submit_answer(0, 0, 1, 42) == "wrong too high"


def test_submit_answer_already_solved():
    with patch("requests.Session") as mock_session:
        mock_session().post().text = (
            "You don't seem to be solving the right level. "
            "Did you already complete it?"
        )
        assert submit_answer(0, 0, 1, 42) == "already-solved"
