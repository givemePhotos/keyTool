#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动按键触发器 v2.0
支持键盘和鼠标的高频自动触发，可通过配置文件自定义
支持 Windows / Linux / MacOS
"""

import time
import threading
import sys
import configparser
import os
from pathlib import Path

# 跨平台编码设置
if os.name == 'nt':  # Windows系统
    try:
        os.system('chcp 65001 >nul 2>&1')
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# 尝试导入pynput（用于鼠标控制，跨平台）
try:
    from pynput.mouse import Button, Controller as MouseController
    from pynput import keyboard as pynput_keyboard
    PYNPUT_AVAILABLE = True
except ImportError:
    PYNPUT_AVAILABLE = False

# 尝试导入keyboard库（用于键盘热键监听）
try:
    import keyboard
    KEYBOARD_AVAILABLE = True
except ImportError:
    KEYBOARD_AVAILABLE = False


class AutoKeyTrigger:
    """自动按键/鼠标触发器主类"""
    
    # 鼠标按键映射
    MOUSE_BUTTON_MAP = {
        'mouse_left': 'left',
        'left_click': 'left',
        'mouse_right': 'right',
        'right_click': 'right',
        'mouse_middle': 'middle',
        'middle_click': 'middle',
    }
    
    def __init__(self, config_file="config.ini"):
        # 初始化基本属性
        self.config_file = config_file
        self.config = configparser.ConfigParser()
        self.is_running = False
        self.keyboard_thread = None
        self.mouse_thread = None
        self.should_exit = False
        
        # 鼠标控制器
        self.mouse = MouseController() if PYNPUT_AVAILABLE else None
        
        # 设置默认值
        self.colored_output = True
        self.console_title = '自动按键触发器 v2.0'
        
        # 加载配置
        self.load_config()
        
        # 从配置初始化键盘参数
        self.keyboard_keys = self._parse_key_list(
            self.config.get('键盘设置', 'trigger_keys', fallback='')
        )
        keyboard_freq = self.config.getint('键盘设置', 'trigger_frequency', fallback=20)
        self.keyboard_interval = 1.0 / max(1, min(200, keyboard_freq))
        self.keyboard_enabled = self.config.getboolean('键盘设置', 'enabled', fallback=True)
        
        # 从配置初始化鼠标参数
        self.mouse_buttons = self._parse_key_list(
            self.config.get('鼠标设置', 'trigger_buttons', fallback='')
        )
        mouse_freq = self.config.getint('鼠标设置', 'trigger_frequency', fallback=20)
        self.mouse_interval = 1.0 / max(1, min(200, mouse_freq))
        self.mouse_enabled = self.config.getboolean('鼠标设置', 'enabled', fallback=True)
        
        # 滚轮设置
        self.scroll_enabled = self.config.getboolean('鼠标设置', 'scroll_enabled', fallback=False)
        self.scroll_direction = self.config.get('鼠标设置', 'scroll_direction', fallback='up')
        self.scroll_amount = self.config.getint('鼠标设置', 'scroll_amount', fallback=3)
        
        # 热键配置
        self.toggle_hotkey = self.config.get('热键设置', 'toggle_hotkey', fallback='f1')
        self.frequency_hotkey = self.config.get('热键设置', 'frequency_hotkey', fallback='f2')
        self.switch_key_hotkey = self.config.get('热键设置', 'switch_key_hotkey', fallback='f3')
        self.status_hotkey = self.config.get('热键设置', 'status_hotkey', fallback='f4')
        self.exit_hotkey = self.config.get('热键设置', 'exit_hotkey', fallback='esc')
        
        # 高级设置
        preset_freq_str = self.config.get('高级设置', 'preset_frequencies', fallback='10,20,50,100')
        self.preset_frequencies = [int(x.strip()) for x in preset_freq_str.split(',') if x.strip().isdigit()]
        
        self.min_interval = self.config.getint('高级设置', 'min_trigger_interval', fallback=5) / 1000.0
        self.max_interval = self.config.getint('高级设置', 'max_trigger_interval', fallback=5000) / 1000.0
        self.thread_timeout = self.config.getint('高级设置', 'thread_timeout', fallback=1)
        
        # 显示设置
        self.console_title = self.config.get('显示设置', 'console_title', fallback='自动按键触发器 v2.0')
        self.status_format = self.config.get('显示设置', 'status_format', fallback='detailed')
        self.colored_output = self.config.getboolean('显示设置', 'colored_output', fallback=True)
        self.show_help_on_start = self.config.getboolean('显示设置', 'show_help_on_start', fallback=True)
        self.show_status_on_start = self.config.getboolean('显示设置', 'show_status_on_start', fallback=True)
        
        # 设置控制台标题（仅Windows）
        if os.name == 'nt':
            os.system(f'title {self.console_title}')
    
    def _parse_key_list(self, key_string):
        """解析逗号分隔的按键列表"""
        if not key_string.strip():
            return []
        return [k.strip().lower() for k in key_string.split(',') if k.strip()]
    
    def load_config(self):
        """加载配置文件"""
        if not os.path.exists(self.config_file):
            self.create_default_config()
        
        try:
            self.config.read(self.config_file, encoding='utf-8')
            self.log_info(f"✅ 配置文件加载成功: {self.config_file}")
        except Exception as e:
            self.log_error(f"❌ 配置文件加载失败: {e}")
            self.create_default_config()
    
    def create_default_config(self):
        """创建默认配置文件"""
        self.log_info("📝 创建默认配置文件...")
        default_config = {
            '键盘设置': {
                'enabled': 'true',
                'trigger_keys': 'space',
                'trigger_frequency': '20',
            },
            '鼠标设置': {
                'enabled': 'false',
                'trigger_buttons': 'mouse_left',
                'trigger_frequency': '20',
                'scroll_enabled': 'false',
                'scroll_direction': 'up',
                'scroll_amount': '3',
            },
            '热键设置': {
                'toggle_hotkey': 'f1',
                'frequency_hotkey': 'f2',
                'switch_key_hotkey': 'f3',
                'status_hotkey': 'f4',
                'exit_hotkey': 'esc',
            },
            '高级设置': {
                'preset_frequencies': '10,20,50,100,200',
                'min_trigger_interval': '5',
                'max_trigger_interval': '5000',
                'thread_timeout': '1',
            },
            '显示设置': {
                'console_title': '自动按键触发器 v2.0',
                'status_format': 'detailed',
                'colored_output': 'true',
                'show_help_on_start': 'true',
                'show_status_on_start': 'true',
            }
        }
        
        config = configparser.ConfigParser()
        for section, options in default_config.items():
            config.add_section(section)
            for key, value in options.items():
                config.set(section, key, value)
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                config.write(f)
            self.config = config
            self.log_info(f"✅ 默认配置文件已创建: {self.config_file}")
        except Exception as e:
            self.log_error(f"❌ 创建配置文件失败: {e}")
    
    def save_config(self):
        """保存当前配置到文件"""
        try:
            # 更新键盘设置
            if not self.config.has_section('键盘设置'):
                self.config.add_section('键盘设置')
            self.config.set('键盘设置', 'enabled', str(self.keyboard_enabled).lower())
            self.config.set('键盘设置', 'trigger_keys', ','.join(self.keyboard_keys))
            self.config.set('键盘设置', 'trigger_frequency', str(int(1/self.keyboard_interval)))
            
            # 更新鼠标设置
            if not self.config.has_section('鼠标设置'):
                self.config.add_section('鼠标设置')
            self.config.set('鼠标设置', 'enabled', str(self.mouse_enabled).lower())
            self.config.set('鼠标设置', 'trigger_buttons', ','.join(self.mouse_buttons))
            self.config.set('鼠标设置', 'trigger_frequency', str(int(1/self.mouse_interval)))
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                self.config.write(f)
            self.log_info("✅ 配置已保存")
        except Exception as e:
            self.log_error(f"❌ 保存配置失败: {e}")
    
    def log_info(self, message):
        """信息日志"""
        print(message)
    
    def log_error(self, message):
        """错误日志"""
        print(message)
    
    def toggle_trigger(self):
        """切换自动触发状态"""
        if self.is_running:
            self.stop_trigger()
        else:
            self.start_trigger()
    
    def start_trigger(self):
        """开始自动触发"""
        if self.is_running:
            return
            
        self.is_running = True
        started_any = False
        
        # 启动键盘触发线程
        if self.keyboard_enabled and self.keyboard_keys and KEYBOARD_AVAILABLE:
            self.keyboard_thread = threading.Thread(target=self._keyboard_trigger_loop)
            self.keyboard_thread.daemon = True
            self.keyboard_thread.start()
            self.log_info(f"✅ 键盘触发已启动: {', '.join(self.keyboard_keys)} ({int(1/self.keyboard_interval)}次/秒)")
            started_any = True
        
        # 启动鼠标触发线程
        if self.mouse_enabled and (self.mouse_buttons or self.scroll_enabled) and PYNPUT_AVAILABLE:
            self.mouse_thread = threading.Thread(target=self._mouse_trigger_loop)
            self.mouse_thread.daemon = True
            self.mouse_thread.start()
            buttons_info = ', '.join(self.mouse_buttons) if self.mouse_buttons else ''
            scroll_info = f"滚轮{self.scroll_direction}" if self.scroll_enabled else ''
            info = ', '.join(filter(None, [buttons_info, scroll_info]))
            self.log_info(f"✅ 鼠标触发已启动: {info} ({int(1/self.mouse_interval)}次/秒)")
            started_any = True
        
        if not started_any:
            self.log_info("⚠️ 没有配置任何触发项，请检查配置文件")
            self.is_running = False
    
    def stop_trigger(self):
        """停止自动触发"""
        if not self.is_running:
            return
            
        self.is_running = False
        
        # 等待键盘线程结束
        if self.keyboard_thread and self.keyboard_thread.is_alive():
            self.keyboard_thread.join(timeout=self.thread_timeout)
        
        # 等待鼠标线程结束
        if self.mouse_thread and self.mouse_thread.is_alive():
            self.mouse_thread.join(timeout=self.thread_timeout)
        
        self.log_info("⏹️ 已停止所有触发")
    
    def _keyboard_trigger_loop(self):
        """键盘触发循环"""
        while self.is_running and not self.should_exit:
            try:
                for key in self.keyboard_keys:
                    if not self.is_running:
                        break
                    keyboard.press_and_release(key)
                time.sleep(self.keyboard_interval)
            except Exception as e:
                self.log_error(f"键盘触发出错: {e}")
                break
    
    def _mouse_trigger_loop(self):
        """鼠标触发循环"""
        while self.is_running and not self.should_exit:
            try:
                # 点击鼠标按键
                for button_name in self.mouse_buttons:
                    if not self.is_running:
                        break
                    button = self._get_mouse_button(button_name)
                    if button:
                        self.mouse.click(button)
                
                # 滚轮滚动
                if self.scroll_enabled and self.is_running:
                    if self.scroll_direction.lower() == 'up':
                        self.mouse.scroll(0, self.scroll_amount)
                    elif self.scroll_direction.lower() == 'down':
                        self.mouse.scroll(0, -self.scroll_amount)
                
                time.sleep(self.mouse_interval)
            except Exception as e:
                self.log_error(f"鼠标触发出错: {e}")
                break
    
    def _get_mouse_button(self, button_name):
        """根据名称获取鼠标按键对象"""
        button_name = button_name.lower().strip()
        
        # 检查标准按键映射
        button_type = self.MOUSE_BUTTON_MAP.get(button_name, button_name)
        
        # 返回对应的Button对象
        if button_type == 'left':
            return Button.left
        elif button_type == 'right':
            return Button.right
        elif button_type == 'middle':
            return Button.middle
        
        # 尝试侧键（某些系统支持）
        try:
            if button_name in ('mouse_x1', 'side1'):
                return Button.x1
            elif button_name in ('mouse_x2', 'side2'):
                return Button.x2
        except AttributeError:
            pass
        
        return None
    
    def set_keyboard_frequency(self, frequency):
        """设置键盘触发频率"""
        if frequency > 0:
            new_interval = 1.0 / frequency
            new_interval = max(self.min_interval, min(self.max_interval, new_interval))
            self.keyboard_interval = new_interval
            self.log_info(f"🔧 键盘频率: {int(1/new_interval)}次/秒")
    
    def set_mouse_frequency(self, frequency):
        """设置鼠标触发频率"""
        if frequency > 0:
            new_interval = 1.0 / frequency
            new_interval = max(self.min_interval, min(self.max_interval, new_interval))
            self.mouse_interval = new_interval
            self.log_info(f"🔧 鼠标频率: {int(1/new_interval)}次/秒")
    
    def reload_config(self):
        """重新加载配置文件"""
        self.log_info("🔄 重新加载配置文件...")
        was_running = self.is_running
        if was_running:
            self.stop_trigger()
        
        self.load_config()
        
        # 重新应用配置
        self.keyboard_keys = self._parse_key_list(
            self.config.get('键盘设置', 'trigger_keys', fallback='')
        )
        keyboard_freq = self.config.getint('键盘设置', 'trigger_frequency', fallback=20)
        self.keyboard_interval = 1.0 / max(1, min(200, keyboard_freq))
        self.keyboard_enabled = self.config.getboolean('键盘设置', 'enabled', fallback=True)
        
        self.mouse_buttons = self._parse_key_list(
            self.config.get('鼠标设置', 'trigger_buttons', fallback='')
        )
        mouse_freq = self.config.getint('鼠标设置', 'trigger_frequency', fallback=20)
        self.mouse_interval = 1.0 / max(1, min(200, mouse_freq))
        self.mouse_enabled = self.config.getboolean('鼠标设置', 'enabled', fallback=True)
        self.scroll_enabled = self.config.getboolean('鼠标设置', 'scroll_enabled', fallback=False)
        self.scroll_direction = self.config.get('鼠标设置', 'scroll_direction', fallback='up')
        self.scroll_amount = self.config.getint('鼠标设置', 'scroll_amount', fallback=3)
        
        self.log_info("✅ 配置重新加载完成")
        
        if was_running:
            self.start_trigger()
    
    def show_help(self):
        """显示帮助信息"""
        print("\n" + "="*60)
        print("📖 使用说明:")
        print(f"{self.toggle_hotkey.upper()}  - 开关自动触发（键盘+鼠标一起）")
        print(f"{self.frequency_hotkey.upper()}  - 循环切换频率")
        print(f"{self.switch_key_hotkey.upper()}  - 切换触发模式")
        print(f"{self.status_hotkey.upper()}  - 显示当前状态")
        print("F5  - 重新加载配置文件")
        print("F6  - 保存当前设置")
        print(f"{self.exit_hotkey.upper()} - 退出程序")
        print("\n💡 提示：编辑 config.ini 文件可配置键盘和鼠标按键")
        print("="*60 + "\n")
    
    def show_status(self):
        """显示当前状态"""
        status = "🟢 运行中" if self.is_running else "🔴 已停止"
        
        print(f"\n{'='*60}")
        print(f"📊 当前状态: {status}")
        print(f"{'='*60}")
        
        # 键盘状态
        kb_status = "启用" if self.keyboard_enabled else "禁用"
        kb_keys = ', '.join(self.keyboard_keys) if self.keyboard_keys else "无"
        kb_freq = int(1/self.keyboard_interval)
        print(f"\n⌨️  键盘设置 [{kb_status}]:")
        print(f"   触发按键: {kb_keys}")
        print(f"   触发频率: {kb_freq}次/秒")
        
        # 鼠标状态
        ms_status = "启用" if self.mouse_enabled else "禁用"
        ms_buttons = ', '.join(self.mouse_buttons) if self.mouse_buttons else "无"
        ms_freq = int(1/self.mouse_interval)
        print(f"\n🖱️  鼠标设置 [{ms_status}]:")
        print(f"   触发按键: {ms_buttons}")
        print(f"   触发频率: {ms_freq}次/秒")
        if self.scroll_enabled:
            print(f"   滚轮滚动: {self.scroll_direction} (步长: {self.scroll_amount})")
        
        print(f"\n📁 配置文件: {self.config_file}")
        print(f"{'='*60}\n")
    
    def _exit_program(self):
        """退出程序"""
        print("\n🔄 正在退出程序...")
        self.should_exit = True
        self.stop_trigger()
        
        try:
            keyboard.unhook_all()
        except Exception:
            pass
        
        print("👋 程序已退出")
        os._exit(0)
    
    def _on_f2_pressed(self):
        """F2键处理 - 循环切换频率"""
        try:
            # 切换键盘频率
            current_freq = int(1/self.keyboard_interval)
            current_index = -1
            for i, freq in enumerate(self.preset_frequencies):
                if abs(freq - current_freq) < 1:
                    current_index = i
                    break
            next_index = (current_index + 1) % len(self.preset_frequencies)
            new_freq = self.preset_frequencies[next_index]
            
            self.set_keyboard_frequency(new_freq)
            self.set_mouse_frequency(new_freq)
        except Exception as e:
            self.log_error(f"设置频率时出错: {e}")
    
    def _on_f3_pressed(self):
        """F3键处理 - 切换模式"""
        try:
            # 循环切换：键盘→鼠标→两者→键盘
            if self.keyboard_enabled and not self.mouse_enabled:
                self.keyboard_enabled = False
                self.mouse_enabled = True
                self.log_info("🔧 模式: 仅鼠标")
            elif not self.keyboard_enabled and self.mouse_enabled:
                self.keyboard_enabled = True
                self.mouse_enabled = True
                self.log_info("🔧 模式: 键盘+鼠标")
            else:
                self.keyboard_enabled = True
                self.mouse_enabled = False
                self.log_info("🔧 模式: 仅键盘")
        except Exception as e:
            self.log_error(f"切换模式时出错: {e}")
    
    def _on_f5_pressed(self):
        """F5键处理 - 重新加载配置"""
        self.reload_config()
    
    def _on_f6_pressed(self):
        """F6键处理 - 保存配置"""
        self.save_config()
    
    def run(self):
        """运行程序"""
        print(f"🚀 {self.console_title} 已启动！")
        print("📝 支持键盘按键和鼠标按键的高频触发")
        print(f"📁 配置文件：{self.config_file}")
        
        if self.show_help_on_start:
            self.show_help()
        if self.show_status_on_start:
            self.show_status()
        
        try:
            # 注册热键
            keyboard.add_hotkey(self.toggle_hotkey, self.toggle_trigger, suppress=True)
            keyboard.add_hotkey(self.frequency_hotkey, self._on_f2_pressed, suppress=True)
            keyboard.add_hotkey(self.switch_key_hotkey, self._on_f3_pressed, suppress=True)
            keyboard.add_hotkey(self.status_hotkey, self.show_status, suppress=True)
            keyboard.add_hotkey('f5', self._on_f5_pressed, suppress=True)
            keyboard.add_hotkey('f6', self._on_f6_pressed, suppress=True)
            keyboard.add_hotkey(self.exit_hotkey, self._exit_program, suppress=True)
            
            print("⌨️ 热键已注册，程序正在监听...")
            print("💡 提示：程序在后台运行，可切换到其他应用")
            
            keyboard.wait()
            
        except KeyboardInterrupt:
            self._exit_program()
        except Exception as e:
            self.log_error(f"程序运行出错: {e}")
            self._exit_program()


def check_dependencies():
    """检查依赖库"""
    print("🔧 检查依赖...")
    
    missing = []
    
    if not KEYBOARD_AVAILABLE:
        missing.append("keyboard")
    else:
        print("✅ keyboard 库已安装")
    
    if not PYNPUT_AVAILABLE:
        missing.append("pynput")
    else:
        print("✅ pynput 库已安装")
    
    if missing:
        print(f"\n❌ 缺少依赖库: {', '.join(missing)}")
        print("📦 请运行以下命令安装：")
        print(f"   pip install {' '.join(missing)}")
        return False
    
    return True


def check_permissions():
    """检查权限"""
    try:
        if KEYBOARD_AVAILABLE:
            keyboard.is_pressed('space')
        print("✅ 权限检查通过")
        return True
    except Exception as e:
        print(f"❌ 权限检查失败: {e}")
        if os.name == 'nt':
            print("⚠️ 请以管理员权限运行此程序")
        elif sys.platform == 'darwin':
            print("⚠️ 请在系统偏好设置中授予终端辅助功能权限")
        else:
            print("⚠️ 请以root权限运行，或将用户添加到input组")
        return False


def main():
    """主函数"""
    print(f"\n{'='*60}")
    print("     自动按键触发器 v2.0 - 键盘 & 鼠标")
    print(f"{'='*60}\n")
    
    if not check_dependencies():
        input("\n按Enter键退出...")
        return
    
    if not check_permissions():
        input("\n按Enter键退出...")
        return
    
    auto_trigger = AutoKeyTrigger()
    auto_trigger.run()


if __name__ == "__main__":
    main()
