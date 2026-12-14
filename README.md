## Creating a python virtual environment

```bash
python -m venv
```

## Activating python virtual environment

### Windows

```bash
./venv/Scripts/activate
```

### Linux

```bash
source ./venv/bin/activate
```

## Installing requirements

```bash
pip install -r requirements.txt
```

## Updating requirements

```bash
pip freeze > requirements.txt
```

## Running examples

```bash
flask --app main run --debug
```

```bash
flask --app main run --host=0.0.0.0 --debug
```
