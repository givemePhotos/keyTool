# AI Coding Agent Instructions for keyTool

## Project Overview
This is a Python-based auto key trigger application that allows high-frequency automated key pressing controlled via hotkeys. The project follows a multi-component architecture with configuration-driven design.

## Core Architecture Components

### Main Application (`auto_key_trigger.py`)
- **Single-threaded UI with background worker**: Main thread handles keyboard events, separate daemon thread for key triggering
- **Configuration-driven initialization**: All settings loaded from `config.ini` with fallback defaults
- **Windows-specific encoding handling**: UTF-8 console setup at startup for Chinese character support

### Configuration System (`config.ini` + `config_editor.py`)
- **INI-based config with Chinese section names**: `[基础设置]`, `[热键设置]`, `[高级设置]`, `[显示设置]`
- **Runtime config reload**: Press F5 to reload without restart
- **Dual config interface**: Direct file editing + Tkinter GUI editor

### Launch Scripts (Multiple `.bat`/`.ps1` files)
- **Encoding-aware launchers**: All scripts set `chcp 65001` and `PYTHONIOENCODING=utf-8`
- **Dependency auto-installation**: Scripts check and install `keyboard` library automatically

## Key Development Patterns

### Configuration Management
```python
# Pattern: Always provide fallbacks and validate ranges
trigger_freq = self.config.getint('基础设置', 'trigger_frequency', fallback=20)
self.trigger_interval = 1.0 / max(1, min(100, trigger_freq))  # Enforce 1-100 range
```

### Thread Safety
```python
# Pattern: Use daemon threads with should_exit flag
self.trigger_thread = threading.Thread(target=self._trigger_loop)
self.trigger_thread.daemon = True
while self.is_running and not self.should_exit:
    # Work loop
```

### Encoding Handling
```python
# Pattern: Set encoding at module level for Windows
if os.name == 'nt':
    os.system('chcp 65001 >nul')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
```

## Critical Workflows

### Development Setup
```bash
pip install keyboard  # Only dependency
python auto_key_trigger.py  # Direct run
```

### Testing Chinese Display
```cmd
chcp 65001 && set PYTHONIOENCODING=utf-8 && python auto_key_trigger.py
```

### Config Development
- Edit `config.ini` directly, press F5 in running app to reload
- Use `python config_editor.py` for GUI editing
- Config validation happens on save/load with error logging

## Project-Specific Conventions

### File Naming
- Chinese file names for user-facing scripts: `启动程序.bat`, `配置编辑器.bat`
- English names for code files: `auto_key_trigger.py`, `config_editor.py`

### Error Handling
- Graceful fallbacks for config loading errors (creates default config)
- Permission checking with informative Windows-specific messages
- Thread cleanup on exit with timeout handling

### Hotkey Management
```python
# Pattern: Configurable hotkeys with suppress=True
keyboard.add_hotkey(self.toggle_hotkey, self.toggle_trigger, suppress=True)
```

## Integration Points

### Windows System Integration
- Requires admin privileges for global hotkey capture
- Console title setting: `os.system(f'title {self.console_title}')`
- Registry-level encoding changes for persistent UTF-8

### External Dependencies
- `keyboard` library: Core functionality, handles low-level key events
- `tkinter`: GUI config editor (built into Python)
- `configparser`: INI file handling with UTF-8 support

## Common Tasks

### Adding New Configuration Options
1. Add to default config dict in `create_default_config()`
2. Add corresponding GUI elements in `config_editor.py`
3. Update config loading logic in `__init__()`

### Debugging Encoding Issues
- Check console output with `chcp` command
- Verify `PYTHONIOENCODING` environment variable
- Test with `修复中文显示.bat` script
