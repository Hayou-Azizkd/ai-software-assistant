# Setup Guide - Virtual Environment

## Your Shell Configuration

You are using **Fish shell** (`/opt/homebrew/bin/fish`).

The PoC scripts are written in **bash**, which means they will work regardless of your shell (bash is invoked automatically when you run `./run.sh`).

---

## Virtual Environment Activation

### Option 1: For Fish Shell (Your Current Shell) 🐟

```fish
# Navigate to project
cd ~/Desktop/MGL7320_AI_Assistant

# Activate virtual environment (Fish syntax)
source .venv/bin/activate.fish

# Verify it's activated
which python
# Should show: /Users/balde/Desktop/MGL7320_AI_Assistant/.venv/bin/python

# Now you can run Python commands
python -m pytest
python -m src.run_poc --help

# Deactivate when done
deactivate
```

### Option 2: For Bash Shell

If you switch to bash temporarily:

```bash
# Switch to bash
bash

# Activate virtual environment (Bash syntax)
source .venv/bin/activate

# Deactivate when done
deactivate
```

---

## Running PoC Scripts

**Good News:** The PoC scripts work in **any shell** because they use bash internally!

```fish
# In Fish shell - these work directly
cd pocs/poc5_end_to_end
./run.sh ecommerce python

# The script handles the virtual environment automatically
```

---

## Quick Reference

| Task | Fish Command | Bash Command |
|------|--------------|--------------|
| Activate venv | `source .venv/bin/activate.fish` | `source .venv/bin/activate` |
| Deactivate | `deactivate` | `deactivate` |
| Check Python | `which python` | `which python` |
| Run PoC | `./run.sh ecommerce python` | `./run.sh ecommerce python` |

---

## Installing Dependencies

### With uv (Recommended - Fast!)

```fish
# In Fish shell
cd ~/Desktop/MGL7320_AI_Assistant
uv pip install -e .
```

### With pip (Traditional)

```fish
# In Fish shell
cd ~/Desktop/MGL7320_AI_Assistant
source .venv/bin/activate.fish
pip install -r requirements.txt
```

---

## Troubleshooting

### "activate.fish not found"

If you see an error about activate.fish:

```fish
# Recreate the virtual environment
cd ~/Desktop/MGL7320_AI_Assistant
rm -rf .venv
uv venv
uv pip install -e .
```

### "Command not found: python"

Make sure the virtual environment is activated:

```fish
source .venv/bin/activate.fish
echo $VIRTUAL_ENV
# Should show: /Users/balde/Desktop/MGL7320_AI_Assistant/.venv
```

### Running Python Scripts

```fish
# Make sure venv is activated first
source .venv/bin/activate.fish

# Then run Python commands
python -m src.run_poc --poc 1 --input data/examples/briefs/ecommerce_platform.txt --output test_output/
```

---

## When Do You Need to Activate the Venv?

### ❌ **NOT Needed:**
- Running PoC scripts (`./run.sh`) - they handle it automatically
- Using `test_all_domains.sh`

### ✅ **Needed:**
- Running Python commands directly (`python -m src.run_poc ...`)
- Running pytest (`pytest tests/`)
- Installing packages (`pip install ...`)
- Interactive Python (`python` or `ipython`)

---

## Best Practice

Create a Fish function for quick activation:

```fish
# Add to ~/.config/fish/config.fish
function mgl7320
    cd ~/Desktop/MGL7320_AI_Assistant
    source .venv/bin/activate.fish
    echo "✓ MGL7320 project ready!"
end
```

Then just type `mgl7320` to jump to the project and activate the venv!

---

## Summary

- 🐟 **Your Shell:** Fish
- 🔧 **PoC Scripts:** Bash (but work from any shell)
- 🐍 **Virtual Env:** Use `source .venv/bin/activate.fish`
- ⚡ **Quick Test:** `cd pocs/poc5_end_to_end && ./run.sh ecommerce python`



