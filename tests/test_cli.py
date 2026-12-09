from todo.cli import main


def run(capsys, tmp_path, *args):
    code = main(["--file", str(tmp_path / "t.json"), *args])
    out = capsys.readouterr()
    return code, out.out, out.err


def test_add_list_done_flow(capsys, tmp_path):
    assert run(capsys, tmp_path, "add", "Write", "tests")[1] == "Added #1: Write tests\n"
    run(capsys, tmp_path, "add", "Ship it")
    run(capsys, tmp_path, "done", "1")
    _, out, _ = run(capsys, tmp_path, "list")
    assert out == "[ ] #2 Ship it\n"
    _, out, _ = run(capsys, tmp_path, "list", "--all")
    assert out == "[x] #1 Write tests\n[ ] #2 Ship it\n"


def test_empty_list(capsys, tmp_path):
    assert run(capsys, tmp_path, "list")[1] == "No tasks.\n"


def test_unknown_id_returns_error(capsys, tmp_path):
    code, _, err = run(capsys, tmp_path, "done", "7")
    assert code == 1
    assert "no task with id 7" in err


def test_env_var_selects_file(capsys, tmp_path, monkeypatch):
    monkeypatch.setenv("TODO_FILE", str(tmp_path / "env.json"))
    assert main(["add", "x"]) == 0
    assert (tmp_path / "env.json").exists()
