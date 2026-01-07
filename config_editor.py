#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置编辑器 v2.0 - 图形化配置文件编辑工具
支持键盘和鼠标配置
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import configparser
import os
import sys

class ConfigEditor:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("自动按键触发器 - 配置编辑器 v2.0")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        self.config_file = "config.ini"
        self.config = configparser.ConfigParser()
        
        self.create_widgets()
        self.load_config()
    
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # 配置文件选择
        file_frame = ttk.Frame(main_frame)
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(file_frame, text="配置文件:").grid(row=0, column=0, sticky=tk.W)
        self.file_var = tk.StringVar(value=self.config_file)
        ttk.Entry(file_frame, textvariable=self.file_var, width=40).grid(row=0, column=1, padx=(5, 5))
        ttk.Button(file_frame, text="选择", command=self.select_file).grid(row=0, column=2)
        ttk.Button(file_frame, text="重新加载", command=self.load_config).grid(row=0, column=3, padx=(5, 0))
        
        # 配置选项卡
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 创建各选项卡
        self.create_keyboard_tab()
        self.create_mouse_tab()
        self.create_hotkey_tab()
        self.create_advanced_tab()
        self.create_display_tab()
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        ttk.Button(button_frame, text="💾 保存配置", command=self.save_config).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(button_frame, text="🔄 恢复默认", command=self.reset_config).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="✅ 测试配置", command=self.test_config).grid(row=0, column=2, padx=5)
        ttk.Button(button_frame, text="❌ 关闭", command=self.root.quit).grid(row=0, column=3, padx=(5, 0))
    
    def create_keyboard_tab(self):
        """创建键盘设置选项卡"""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text="⌨️ 键盘设置")
        
        # 启用开关
        self.keyboard_enabled_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="启用键盘触发", variable=self.keyboard_enabled_var).grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # 触发按键
        ttk.Label(frame, text="触发按键 (逗号分隔):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.keyboard_keys_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.keyboard_keys_var, width=40).grid(
            row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=5)
        
        # 常用按键提示
        ttk.Label(frame, text="常用按键: space, enter, tab, a-z, 0-9, f1-f12, ctrl, shift, alt",
                 foreground="gray").grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # 触发频率
        ttk.Label(frame, text="触发频率 (次/秒):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.keyboard_freq_var = tk.StringVar()
        freq_spin = ttk.Spinbox(frame, from_=1, to=200, textvariable=self.keyboard_freq_var, width=10)
        freq_spin.grid(row=3, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        # 快速按键选择
        quick_frame = ttk.LabelFrame(frame, text="快速选择", padding=5)
        quick_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        quick_keys = [("空格", "space"), ("回车", "enter"), ("Tab", "tab"), 
                      ("A", "a"), ("W", "w"), ("S", "s"), ("D", "d")]
        for i, (label, key) in enumerate(quick_keys):
            ttk.Button(quick_frame, text=label, width=6,
                      command=lambda k=key: self.add_keyboard_key(k)).grid(row=0, column=i, padx=2)
    
    def add_keyboard_key(self, key):
        """添加键盘按键"""
        current = self.keyboard_keys_var.get().strip()
        if current:
            keys = [k.strip() for k in current.split(',')]
            if key not in keys:
                keys.append(key)
            self.keyboard_keys_var.set(','.join(keys))
        else:
            self.keyboard_keys_var.set(key)
    
    def create_mouse_tab(self):
        """创建鼠标设置选项卡"""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text="🖱️ 鼠标设置")
        
        # 启用开关
        self.mouse_enabled_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="启用鼠标触发", variable=self.mouse_enabled_var).grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # 触发按键
        ttk.Label(frame, text="触发按键 (逗号分隔):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.mouse_buttons_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.mouse_buttons_var, width=40).grid(
            row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=5)
        
        # 鼠标按键提示
        ttk.Label(frame, text="支持: mouse_left, mouse_right, mouse_middle, mouse_x1, mouse_x2",
                 foreground="gray").grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # 快速按键选择
        quick_frame = ttk.LabelFrame(frame, text="快速选择", padding=5)
        quick_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        mouse_buttons = [("左键", "mouse_left"), ("右键", "mouse_right"), 
                        ("中键", "mouse_middle"), ("侧键1", "mouse_x1"), ("侧键2", "mouse_x2")]
        for i, (label, btn) in enumerate(mouse_buttons):
            ttk.Button(quick_frame, text=label, width=8,
                      command=lambda b=btn: self.add_mouse_button(b)).grid(row=0, column=i, padx=2)
        
        # 触发频率
        ttk.Label(frame, text="触发频率 (次/秒):").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.mouse_freq_var = tk.StringVar()
        ttk.Spinbox(frame, from_=1, to=200, textvariable=self.mouse_freq_var, width=10).grid(
            row=4, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        # 滚轮设置
        scroll_frame = ttk.LabelFrame(frame, text="滚轮设置", padding=5)
        scroll_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.scroll_enabled_var = tk.BooleanVar()
        ttk.Checkbutton(scroll_frame, text="启用滚轮滚动", variable=self.scroll_enabled_var).grid(
            row=0, column=0, columnspan=2, sticky=tk.W)
        
        ttk.Label(scroll_frame, text="滚动方向:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.scroll_direction_var = tk.StringVar()
        direction_combo = ttk.Combobox(scroll_frame, textvariable=self.scroll_direction_var,
                                       values=['up', 'down'], width=10, state='readonly')
        direction_combo.grid(row=1, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        ttk.Label(scroll_frame, text="滚动步长:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.scroll_amount_var = tk.StringVar()
        ttk.Spinbox(scroll_frame, from_=1, to=20, textvariable=self.scroll_amount_var, width=10).grid(
            row=2, column=1, sticky=tk.W, padx=(5, 0), pady=5)
    
    def add_mouse_button(self, button):
        """添加鼠标按键"""
        current = self.mouse_buttons_var.get().strip()
        if current:
            buttons = [b.strip() for b in current.split(',')]
            if button not in buttons:
                buttons.append(button)
            self.mouse_buttons_var.set(','.join(buttons))
        else:
            self.mouse_buttons_var.set(button)
    
    def create_hotkey_tab(self):
        """创建热键设置选项卡"""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text="🎹 热键设置")
        
        hotkeys = [
            ("开关触发 (键盘+鼠标)", "toggle_hotkey"),
            ("循环切换频率", "frequency_hotkey"),
            ("切换模式", "switch_key_hotkey"),
            ("显示状态", "status_hotkey"),
            ("退出程序", "exit_hotkey")
        ]
        
        self.hotkey_vars = {}
        hotkey_options = ['f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8', 'f9', 'f10', 'f11', 'f12', 'esc']
        
        for i, (label, key) in enumerate(hotkeys):
            ttk.Label(frame, text=f"{label}:").grid(row=i, column=0, sticky=tk.W, pady=5)
            var = tk.StringVar()
            self.hotkey_vars[key] = var
            combo = ttk.Combobox(frame, textvariable=var, values=hotkey_options, width=10, state='readonly')
            combo.grid(row=i, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        # 说明
        ttk.Label(frame, text="\n💡 说明:", font=('', 10, 'bold')).grid(row=len(hotkeys), column=0, columnspan=2, sticky=tk.W, pady=(20, 5))
        ttk.Label(frame, text="• F5 固定为重新加载配置", foreground="gray").grid(row=len(hotkeys)+1, column=0, columnspan=2, sticky=tk.W)
        ttk.Label(frame, text="• F6 固定为保存当前设置", foreground="gray").grid(row=len(hotkeys)+2, column=0, columnspan=2, sticky=tk.W)
    
    def create_advanced_tab(self):
        """创建高级设置选项卡"""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text="⚙️ 高级设置")
        
        # 预设频率
        ttk.Label(frame, text="预设频率 (逗号分隔):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.preset_freq_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.preset_freq_var, width=30).grid(
            row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=5)
        ttk.Label(frame, text="按F2时循环切换", foreground="gray").grid(row=0, column=2, sticky=tk.W, padx=5)
        
        # 触发间隔限制
        ttk.Label(frame, text="最小触发间隔 (毫秒):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.min_interval_var = tk.StringVar()
        ttk.Spinbox(frame, from_=1, to=1000, textvariable=self.min_interval_var, width=10).grid(
            row=1, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        ttk.Label(frame, text="最大触发间隔 (毫秒):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.max_interval_var = tk.StringVar()
        ttk.Spinbox(frame, from_=10, to=10000, textvariable=self.max_interval_var, width=10).grid(
            row=2, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        ttk.Label(frame, text="线程超时时间 (秒):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.thread_timeout_var = tk.StringVar()
        ttk.Spinbox(frame, from_=1, to=10, textvariable=self.thread_timeout_var, width=10).grid(
            row=3, column=1, sticky=tk.W, padx=(5, 0), pady=5)
    
    def create_display_tab(self):
        """创建显示设置选项卡"""
        frame = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(frame, text="🎨 显示设置")
        
        # 控制台标题
        ttk.Label(frame, text="控制台标题:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.console_title_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.console_title_var, width=30).grid(
            row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=5)
        
        # 状态格式
        ttk.Label(frame, text="状态显示格式:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.status_format_var = tk.StringVar()
        ttk.Combobox(frame, textvariable=self.status_format_var,
                    values=['simple', 'detailed'], width=15, state='readonly').grid(
            row=1, column=1, sticky=tk.W, padx=(5, 0), pady=5)
        
        # 开关选项
        self.colored_output_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="彩色输出", variable=self.colored_output_var).grid(
            row=2, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        self.show_help_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="启动时显示帮助", variable=self.show_help_var).grid(
            row=3, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        self.show_status_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="启动时显示状态", variable=self.show_status_var).grid(
            row=4, column=0, columnspan=2, sticky=tk.W, pady=5)
    
    def select_file(self):
        """选择配置文件"""
        filename = filedialog.askopenfilename(
            title="选择配置文件",
            filetypes=[("INI files", "*.ini"), ("All files", "*.*")]
        )
        if filename:
            self.file_var.set(filename)
            self.config_file = filename
            self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        try:
            self.config_file = self.file_var.get()
            if not os.path.exists(self.config_file):
                messagebox.showwarning("警告", f"配置文件不存在: {self.config_file}\n将使用默认值")
                self.reset_config()
                return
            
            self.config.read(self.config_file, encoding='utf-8')
            
            # 加载键盘设置
            self.keyboard_enabled_var.set(self.config.getboolean('键盘设置', 'enabled', fallback=True))
            self.keyboard_keys_var.set(self.config.get('键盘设置', 'trigger_keys', fallback='space'))
            self.keyboard_freq_var.set(self.config.get('键盘设置', 'trigger_frequency', fallback='20'))
            
            # 加载鼠标设置
            self.mouse_enabled_var.set(self.config.getboolean('鼠标设置', 'enabled', fallback=False))
            self.mouse_buttons_var.set(self.config.get('鼠标设置', 'trigger_buttons', fallback='mouse_left'))
            self.mouse_freq_var.set(self.config.get('鼠标设置', 'trigger_frequency', fallback='20'))
            self.scroll_enabled_var.set(self.config.getboolean('鼠标设置', 'scroll_enabled', fallback=False))
            self.scroll_direction_var.set(self.config.get('鼠标设置', 'scroll_direction', fallback='up'))
            self.scroll_amount_var.set(self.config.get('鼠标设置', 'scroll_amount', fallback='3'))
            
            # 加载热键设置
            hotkey_defaults = {
                'toggle_hotkey': 'f1', 'frequency_hotkey': 'f2',
                'switch_key_hotkey': 'f3', 'status_hotkey': 'f4', 'exit_hotkey': 'esc'
            }
            for key, default in hotkey_defaults.items():
                if key in self.hotkey_vars:
                    self.hotkey_vars[key].set(self.config.get('热键设置', key, fallback=default))
            
            # 加载高级设置
            self.preset_freq_var.set(self.config.get('高级设置', 'preset_frequencies', fallback='10,20,50,100,200'))
            self.min_interval_var.set(self.config.get('高级设置', 'min_trigger_interval', fallback='5'))
            self.max_interval_var.set(self.config.get('高级设置', 'max_trigger_interval', fallback='5000'))
            self.thread_timeout_var.set(self.config.get('高级设置', 'thread_timeout', fallback='1'))
            
            # 加载显示设置
            self.console_title_var.set(self.config.get('显示设置', 'console_title', fallback='自动按键触发器 v2.0'))
            self.status_format_var.set(self.config.get('显示设置', 'status_format', fallback='detailed'))
            self.colored_output_var.set(self.config.getboolean('显示设置', 'colored_output', fallback=True))
            self.show_help_var.set(self.config.getboolean('显示设置', 'show_help_on_start', fallback=True))
            self.show_status_var.set(self.config.getboolean('显示设置', 'show_status_on_start', fallback=True))
            
            messagebox.showinfo("成功", "配置加载成功")
        except Exception as e:
            messagebox.showerror("错误", f"加载配置失败: {e}")
    
    def save_config(self):
        """保存配置"""
        try:
            # 确保所有section存在
            sections = ['键盘设置', '鼠标设置', '热键设置', '高级设置', '显示设置']
            for section in sections:
                if not self.config.has_section(section):
                    self.config.add_section(section)
            
            # 保存键盘设置
            self.config.set('键盘设置', 'enabled', str(self.keyboard_enabled_var.get()).lower())
            self.config.set('键盘设置', 'trigger_keys', self.keyboard_keys_var.get())
            self.config.set('键盘设置', 'trigger_frequency', self.keyboard_freq_var.get())
            
            # 保存鼠标设置
            self.config.set('鼠标设置', 'enabled', str(self.mouse_enabled_var.get()).lower())
            self.config.set('鼠标设置', 'trigger_buttons', self.mouse_buttons_var.get())
            self.config.set('鼠标设置', 'trigger_frequency', self.mouse_freq_var.get())
            self.config.set('鼠标设置', 'scroll_enabled', str(self.scroll_enabled_var.get()).lower())
            self.config.set('鼠标设置', 'scroll_direction', self.scroll_direction_var.get())
            self.config.set('鼠标设置', 'scroll_amount', self.scroll_amount_var.get())
            
            # 保存热键设置
            for key, var in self.hotkey_vars.items():
                self.config.set('热键设置', key, var.get())
            
            # 保存高级设置
            self.config.set('高级设置', 'preset_frequencies', self.preset_freq_var.get())
            self.config.set('高级设置', 'min_trigger_interval', self.min_interval_var.get())
            self.config.set('高级设置', 'max_trigger_interval', self.max_interval_var.get())
            self.config.set('高级设置', 'thread_timeout', self.thread_timeout_var.get())
            
            # 保存显示设置
            self.config.set('显示设置', 'console_title', self.console_title_var.get())
            self.config.set('显示设置', 'status_format', self.status_format_var.get())
            self.config.set('显示设置', 'colored_output', str(self.colored_output_var.get()).lower())
            self.config.set('显示设置', 'show_help_on_start', str(self.show_help_var.get()).lower())
            self.config.set('显示设置', 'show_status_on_start', str(self.show_status_var.get()).lower())
            
            # 写入文件
            with open(self.config_file, 'w', encoding='utf-8') as f:
                self.config.write(f)
            
            messagebox.showinfo("成功", "配置保存成功\n\n💡 在运行的程序中按 F5 可重新加载配置")
        except Exception as e:
            messagebox.showerror("错误", f"保存配置失败: {e}")
    
    def reset_config(self):
        """重置为默认配置"""
        if messagebox.askyesno("确认", "确定要重置为默认配置吗？"):
            # 重置键盘设置
            self.keyboard_enabled_var.set(True)
            self.keyboard_keys_var.set('space')
            self.keyboard_freq_var.set('20')
            
            # 重置鼠标设置
            self.mouse_enabled_var.set(False)
            self.mouse_buttons_var.set('mouse_left')
            self.mouse_freq_var.set('20')
            self.scroll_enabled_var.set(False)
            self.scroll_direction_var.set('up')
            self.scroll_amount_var.set('3')
            
            # 重置热键设置
            hotkey_defaults = {
                'toggle_hotkey': 'f1', 'frequency_hotkey': 'f2',
                'switch_key_hotkey': 'f3', 'status_hotkey': 'f4', 'exit_hotkey': 'esc'
            }
            for key, default in hotkey_defaults.items():
                if key in self.hotkey_vars:
                    self.hotkey_vars[key].set(default)
            
            # 重置高级设置
            self.preset_freq_var.set('10,20,50,100,200')
            self.min_interval_var.set('5')
            self.max_interval_var.set('5000')
            self.thread_timeout_var.set('1')
            
            # 重置显示设置
            self.console_title_var.set('自动按键触发器 v2.0')
            self.status_format_var.set('detailed')
            self.colored_output_var.set(True)
            self.show_help_var.set(True)
            self.show_status_var.set(True)
            
            messagebox.showinfo("完成", "已重置为默认配置\n请点击保存按钮保存更改")
    
    def test_config(self):
        """测试配置"""
        errors = []
        
        try:
            # 验证键盘频率
            kb_freq = int(self.keyboard_freq_var.get())
            if not (1 <= kb_freq <= 200):
                errors.append("键盘频率必须在1-200之间")
        except ValueError:
            errors.append("键盘频率必须是数字")
        
        try:
            # 验证鼠标频率
            ms_freq = int(self.mouse_freq_var.get())
            if not (1 <= ms_freq <= 200):
                errors.append("鼠标频率必须在1-200之间")
        except ValueError:
            errors.append("鼠标频率必须是数字")
        
        try:
            # 验证间隔设置
            min_interval = int(self.min_interval_var.get())
            max_interval = int(self.max_interval_var.get())
            if min_interval >= max_interval:
                errors.append("最小间隔必须小于最大间隔")
        except ValueError:
            errors.append("间隔设置必须是数字")
        
        # 验证热键不重复
        hotkey_values = [var.get() for var in self.hotkey_vars.values()]
        if len(hotkey_values) != len(set(hotkey_values)):
            errors.append("热键设置不能重复")
        
        if errors:
            messagebox.showerror("配置错误", "\n".join(errors))
        else:
            messagebox.showinfo("测试结果", "✅ 配置验证通过！")
    
    def run(self):
        """运行配置编辑器"""
        self.root.mainloop()


if __name__ == "__main__":
    try:
        editor = ConfigEditor()
        editor.run()
    except Exception as e:
        print(f"启动配置编辑器失败: {e}")
        print("请确保tkinter已安装（Python默认包含）")
