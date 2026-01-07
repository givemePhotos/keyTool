# 自动按键触发器 v2.0

一个跨平台的高频自动按键触发程序，支持键盘和鼠标的高频连点，可通过配置文件完全自定义。

## ✨ 功能特点

- 🔥 **高频触发**：支持1-200次/秒的高频按键/鼠标触发
- ⌨️ **键盘支持**：支持所有键盘按键的自动触发
- 🖱️ **鼠标支持**：支持鼠标左键、右键、中键、侧键的自动点击
- 📜 **滚轮支持**：支持鼠标滚轮的自动滚动
- 🎮 **热键控制**：通过F1-F6功能键控制程序
- 🔧 **配置文件**：通过配置文件自定义所有参数
- 📝 **图形配置**：提供可视化配置编辑器
- 🌍 **跨平台**：支持 Windows / Linux / MacOS

## 📁 文件说明

| 文件名 | 说明 | 平台 |
|--------|------|------|
| `auto_key_trigger.py` | 主程序文件 | 全平台 |
| `config.ini` | 配置文件 | 全平台 |
| `config_editor.py` | 图形化配置编辑器 | 全平台 |
| `启动程序.bat` | Windows启动脚本 | Windows |
| `安全启动.bat` | Windows安全启动脚本 | Windows |
| `配置编辑器.bat` | Windows配置编辑器启动 | Windows |
| `start.sh` | Linux/MacOS启动脚本 | Linux/MacOS |
| `config_editor.sh` | Linux/MacOS配置编辑器启动 | Linux/MacOS |

## 🚀 安装和使用

### Windows

1. **安装依赖**：
   ```cmd
   pip install -r requirements.txt
   ```

2. **启动程序**：
   - 双击 `安全启动.bat` 或 `启动程序.bat`
   - 或在命令行运行：`python auto_key_trigger.py`

3. **配置编辑**：
   - 双击 `配置编辑器.bat` 打开图形界面

### Linux

1. **安装依赖**：
   ```bash
   pip3 install -r requirements.txt
   # 可能还需要安装tkinter
   sudo apt install python3-tk  # Ubuntu/Debian
   ```

2. **启动程序**：
   ```bash
   chmod +x start.sh
   sudo ./start.sh  # 需要root权限
   ```

3. **或者添加用户到input组（无需sudo）**：
   ```bash
   sudo usermod -a -G input $USER
   # 重新登录后生效
   ./start.sh
   ```

### MacOS

1. **安装依赖**：
   ```bash
   pip3 install -r requirements.txt
   ```

2. **授权辅助功能**：
   - 打开 系统偏好设置 -> 安全性与隐私 -> 隐私 -> 辅助功能
   - 添加终端应用程序

3. **启动程序**：
   ```bash
   chmod +x start.sh
   ./start.sh
   ```

## 🎮 操作说明

| 按键 | 功能 |
|------|------|
| **F1** | 开关自动触发（键盘+鼠标一起） |
| **F2** | 循环切换触发频率 |
| **F3** | 切换模式（键盘/鼠标/两者） |
| **F4** | 显示当前状态 |
| **F5** | 重新加载配置文件 |
| **F6** | 保存当前设置 |
| **ESC** | 退出程序 |

## 🔧 配置说明

### 键盘配置

```ini
[键盘设置]
enabled = true                    # 是否启用
trigger_keys = space,enter        # 触发的按键（逗号分隔）
trigger_frequency = 20            # 频率（次/秒）
```

**支持的键盘按键**：
- 字母：`a-z`
- 数字：`0-9`
- 功能键：`f1-f12`
- 特殊键：`space`, `enter`, `tab`, `backspace`, `delete`
- 方向键：`up`, `down`, `left`, `right`
- 修饰键：`ctrl`, `shift`, `alt`

### 鼠标配置

```ini
[鼠标设置]
enabled = true                    # 是否启用
trigger_buttons = mouse_left      # 触发的按键（逗号分隔）
trigger_frequency = 20            # 频率（次/秒）
scroll_enabled = false            # 是否启用滚轮
scroll_direction = up             # 滚轮方向（up/down）
scroll_amount = 3                 # 滚轮步长
```

**支持的鼠标按键**：
| 按键名称 | 说明 |
|----------|------|
| `mouse_left` / `left_click` | 鼠标左键 |
| `mouse_right` / `right_click` | 鼠标右键 |
| `mouse_middle` / `middle_click` | 鼠标中键 |
| `mouse_x1` / `side1` | 鼠标侧键1 |
| `mouse_x2` / `side2` | 鼠标侧键2 |

### 配置示例

**游戏连点配置**：
```ini
[键盘设置]
enabled = false
trigger_keys = 

[鼠标设置]
enabled = true
trigger_buttons = mouse_left
trigger_frequency = 50
```

**键盘+鼠标同时触发**：
```ini
[键盘设置]
enabled = true
trigger_keys = space
trigger_frequency = 20

[鼠标设置]
enabled = true
trigger_buttons = mouse_left
trigger_frequency = 20
```

## ⚠️ 常见问题

### Windows

**Q: 热键没有反应？**
- 请以管理员权限运行程序

**Q: 中文显示乱码？**
- 使用 `安全启动.bat` 或 `修复中文显示.bat`

### Linux

**Q: 提示权限不足？**
- 使用 `sudo ./start.sh` 运行
- 或将用户添加到input组

### MacOS

**Q: 程序无法监听按键？**
- 在系统偏好设置中授予终端辅助功能权限

## 📋 依赖库

- `keyboard` - 键盘监听和模拟
- `pynput` - 鼠标控制（跨平台）
- `tkinter` - GUI配置编辑器（Python内置）

## 📝 更新日志

### v2.0
- ✨ 新增鼠标按键支持（左键、右键、中键、侧键）
- ✨ 新增滚轮滚动支持
- ✨ 键盘和鼠标独立频率设置
- ✨ 支持同时触发键盘和鼠标
- ✨ 跨平台支持（Linux/MacOS）
- 🔧 配置文件格式更新（键盘/鼠标分开配置）
- 🔧 配置编辑器界面优化

### v1.0
- 基础键盘按键触发功能
- 配置文件支持
- 图形化配置编辑器

## ⚠️ 免责声明

本程序仅供学习和个人使用，请勿用于任何违反服务条款或法律法规的场景。使用本程序所产生的任何后果由使用者自行承担。
