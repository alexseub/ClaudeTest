# ClaudeTest

## Todo CLI

A small command-line todo list written in Python (3.10+), with no dependencies.

```bash
python -m todo add Milch kaufen
python -m todo list            # open tasks
python -m todo list --all      # include completed tasks
python -m todo done 1
python -m todo remove 2
python -m todo clear           # delete completed tasks
```

Tasks are stored as JSON in `~/.todo.json`. Use `--file PATH` or the
`TODO_FILE` environment variable to choose another file.

### Tests

```bash
pip install pytest
python -m pytest
```
