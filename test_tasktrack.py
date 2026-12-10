from tasktrack import add_task, load_tasks, remove_task, remove_task_by_number, save_tasks
import pytest

@pytest.fixture
def sample_tasks():
    return ["Study", "Exercise", "Shop"]


def test_remove_first_task(sample_tasks):
    """Removing task 1 should remove the first task."""
    # Arrange
    task_number = 1
    expected_removed = "Study"

    # Act
    result = remove_task_by_number(sample_tasks, task_number)

    # Assert
    assert result == expected_removed
    assert sample_tasks == ["Exercise", "Shop"]

def test_remove_middle_task(sample_tasks):
    """Removing task 2 should remove the middle task."""
    # Arrange
    task_number = 2
    expected_task = "Exercise"

    # Act
    removed_task = remove_task_by_number(sample_tasks, task_number)

    # Assert
    assert removed_task == expected_task
    assert sample_tasks == ["Study", "Shop"]

def test_remove_last_task(sample_tasks):
    """Removing task 3 should remove the last task."""
    # Arrange
    task_number = 3
    expected_task = "Shop"

    # Act
    removed_task = remove_task_by_number(sample_tasks, task_number)

    # Assert
    assert removed_task == expected_task
    assert sample_tasks == ["Study", "Exercise"]

@pytest.mark.parametrize(
    "task_number",
    [
        0,
        -1,
        10,
    ],
    ids=[
        "zero",
        "negative_number",
        "number_too_large",
    ],
)
def test_invalid_task_numbers_return_none(task_number):
    # Arrange
    tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = remove_task_by_number(tasks, task_number)

    # Assert
    assert result is None
    assert tasks == ["Study", "Exercise", "Shop"]

def test_save_tasks_writes_all_tasks(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    tasks = ["Study", "Exercise", "Shop"]
    expected_text = "Study\nExercise\nShop\n"

    # Act
    save_tasks(tasks, test_file)

    # Assert
    assert test_file.read_text() == expected_text

def test_load_tasks_reads_all_tasks(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    test_file.write_text("Study\nExercise\nShop\n")
    expected_tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

def test_load_tasks_ignores_blank_lines(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    test_file.write_text("Study\n\nExercise\nShop\n")
    expected_tasks = ["Study", "Exercise", "Shop"]

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

def test_load_tasks_returns_empty_list_for_nonexistent_file(tmp_path):
    # Arrange
    test_file = tmp_path / "nonexistent.txt"
    expected_tasks = []

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

def test_load_tasks_returns_empty_list_for_empty_file(tmp_path):
    # Arrange
    test_file = tmp_path / "tasks.txt"
    test_file.write_text("")
    expected_tasks = []

    # Act
    result = load_tasks(test_file)

    # Assert
    assert result == expected_tasks

@pytest.mark.parametrize(
    ("entered_task", "expected_tasks", "expected_message"),
    [
        ("  Study  ", ["Study"], "Task added successfully"),
        ("   ", [], "Task cannot be empty."),
    ],
)
def test_add_task_handles_valid_and_empty_input(
    monkeypatch,
    capsys,
    entered_task,
    expected_tasks,
    expected_message,
):
    tasks = []
    monkeypatch.setattr("builtins.input", lambda prompt: entered_task)

    add_task(tasks)

    assert tasks == expected_tasks
    assert expected_message in capsys.readouterr().out

@pytest.mark.parametrize(
    ("selection", "expected_tasks", "expected_result", "expected_message"),
    [
        ("back", ["Study", "Exercise"], False, None),
        ("abc", ["Study", "Exercise"], False, "Please enter a valid task number."),
        ("1", ["Exercise"], True, "Removed task: Study"),
    ],
)
def test_remove_task_handles_cancel_invalid_and_valid_selection(
    monkeypatch,
    capsys,
    selection,
    expected_tasks,
    expected_result,
    expected_message,
):
    tasks = ["Study", "Exercise"]
    monkeypatch.setattr("builtins.input", lambda prompt: selection)

    result = remove_task(tasks)

    assert result is expected_result
    assert tasks == expected_tasks
    output = capsys.readouterr().out
    if expected_message is not None:
        assert expected_message in output
