# Python 學習筆記

## 目錄

### 02. 控制流程（Control Flow）
| 檔案 | 主題 |
| ---- | ---- |
| [01_if_statements.py](02_controlflow/01_if_statements.py) | `if` / `elif` / `else` 條件判斷 |
| [02_for_statements.py](02_controlflow/02_for_statements.py) | `for` 迴圈與可迭代物件 |
| [03_range_function.py](02_controlflow/03_range_function.py) | `range()` 函式 |
| [04_break_and_continue.py](02_controlflow/04_break_and_continue.py) | `break` / `continue` |
| [05_else_on_loops.py](02_controlflow/05_else_on_loops.py) | 迴圈上的 `else` 子句 |
| [06_pass_statements.py](02_controlflow/06_pass_statements.py) | `pass` 佔位語句 |
| [07_match_statements.py](02_controlflow/07_match_statements.py) | `match` / `case` 結構化匹配 |

### 03. 函式（Functions）
| 檔案 | 主題 |
| ---- | ---- |
| [01_defining_functions.py](03_functions/01_defining_functions.py) | 定義函式、docstring、first-class object |
| [02_default_arguments.py](03_functions/02_default_arguments.py) | 預設參數值 |
| [03_keyword_arguments.py](03_functions/03_keyword_arguments.py) | 關鍵字參數 |
| [04_special_parameters.py](03_functions/04_special_parameters.py) | positional-only `/` 與 keyword-only `*` |
| [05_args_kwargs.py](03_functions/05_args_kwargs.py) | `*args` / `**kwargs` |
| [06_unpacking_arguments.py](03_functions/06_unpacking_arguments.py) | `*` / `**` 解包傳入函式 |
| [07_lambda.py](03_functions/07_lambda.py) | `lambda` 與 `map` / `filter` / `reduce` |
| [08_docstrings.py](03_functions/08_docstrings.py) | docstring 慣例 |
| [09_annotations.py](03_functions/09_annotations.py) | 函式型別標註（annotation） |
| [10_coding_style.py](03_functions/10_coding_style.py) | PEP 8 程式風格 |

### 04. 資料結構（Data Structures）
| 檔案 | 主題 |
| ---- | ---- |
| [01_list.py](04_datastructures/01_list.py) | List 列表 |
| [02_del.py](04_datastructures/02_del.py) | `del` 語句 |
| [03_tuples.py](04_datastructures/03_tuples.py) | Tuple 元組 |
| [04_sets.py](04_datastructures/04_sets.py) | Set 集合 |
| [05_dict.py](04_datastructures/05_dict.py) | Dictionary 字典 |
| [README.md](04_datastructures/README.md) | 四種資料結構對照表 |

### 05. 模組（Modules）
| 檔案 | 主題 |
| ---- | ---- |
| [01_modules.py](05_modules/01_modules.py) | `import` 與自訂模組 |
| [02_standard.py](05_modules/02_standard.py) | 標準模組導覽 |
| [03_dir.py](05_modules/03_dir.py) | `dir()` 檢視模組內容 |

### 06. 輸入輸出（Input / Output）
| 檔案 | 主題 |
| ---- | ---- |
| [01_output.py](06_io/01_output.py) | f-string 與 `str.format()` |
| [02_files.py](06_io/02_files.py) | 檔案讀寫 |

### 07. 錯誤與例外（Errors and Exceptions）
| 檔案 | 主題 |
| ---- | ---- |
| [01_syntax_errors.py](07_errors/01_syntax_errors.py) | 語法錯誤 vs 例外 |
| [02_exceptions.py](07_errors/02_exceptions.py) | 例外總覽與常見型別 |
| [03_handling_exceptions.py](07_errors/03_handling_exceptions.py) | `try`/`except`/`else`/`finally` |
| [04_raising_exceptions.py](07_errors/04_raising_exceptions.py) | `raise` |
| [05_exception_chaining.py](07_errors/05_exception_chaining.py) | 例外鏈（`raise ... from ...`） |
| [06_user_defined_exceptions.py](07_errors/06_user_defined_exceptions.py) | 自訂例外類別 |
| [07_clean_up_actions.py](07_errors/07_clean_up_actions.py) | `finally` 清理動作 |
| [08_predefined_clean_up.py](07_errors/08_predefined_clean_up.py) | `with` 與 context manager |
| [09_multiple_exceptions.py](07_errors/09_multiple_exceptions.py) | 多重例外 |
| [10_exception_notes.py](07_errors/10_exception_notes.py) | `add_note()`（3.11+） |

### 08. 物件導向（OOP）
| 檔案 | 主題 |
| ---- | ---- |
| [01_scopes_and_namespaces.py](08_oop/01_scopes_and_namespaces.py) | Scope / Namespace / `global` / `nonlocal` |
| [02_first_look_at_classes.py](08_oop/02_first_look_at_classes.py) | 類別語法初探 |
| [03_classes.py](08_oop/03_classes.py) | 類別變數 vs 實例變數 |
| [04_class_and_instance_variables.py](08_oop/04_class_and_instance_variables.py) | 可變預設值的陷阱與修正 |
| [05_inheritance.py](08_oop/05_inheritance.py) | 繼承與 `super()` |
| [06_private_variables.py](08_oop/06_private_variables.py) | name mangling |
| [07_odds_and_ends.py](08_oop/07_odds_and_ends.py) | `dataclass` / `namedtuple` / `enum` |
| [08_iterators.py](08_oop/08_iterators.py) | 自訂迭代器 |
| [09_generator.py](08_oop/09_generator.py) | 產生器 `yield` |
| [10_property.py](08_oop/10_property.py) | `@property` getter/setter |
| [11_private_advanced.py](08_oop/11_private_advanced.py) | 雙底線 name mangling 進階 |
| [12_mixin.py](08_oop/12_mixin.py) | Mixin 多重繼承模式 |
| [13_abstract.py](08_oop/13_abstract.py) | `abc.ABC` 抽象類別 |
| [14_classmethod.py](08_oop/14_classmethod.py) | `@classmethod` |
| [15_staticmethod.py](08_oop/15_staticmethod.py) | `@staticmethod` |
| [16_getattr.py](08_oop/16_getattr.py) | `getattr()` 動態屬性存取 |

### 09. 標準函式庫導覽（Standard Library）
| 檔案 | 主題 |
| ---- | ---- |
| [01_os_sys.py](09_stdlib/01_os_sys.py) | 作業系統與直譯器資訊 |
| [02_pathlib.py](09_stdlib/02_pathlib.py) | 路徑操作 |
| [03_datetime.py](09_stdlib/03_datetime.py) | 日期與時間 |
| [04_math_random.py](09_stdlib/04_math_random.py) | 數學與亂數 |
| [05_json.py](09_stdlib/05_json.py) | JSON 序列化 |
| [06_re.py](09_stdlib/06_re.py) | 正規表達式 |
| [07_collections.py](09_stdlib/07_collections.py) | `Counter` / `defaultdict` / `deque` |
| [08_itertools_functools.py](09_stdlib/08_itertools_functools.py) | 函式式工具 |
| [09_logging.py](09_stdlib/09_logging.py) | 日誌模組 |

## 執行方式

```bash
# 任一檔案皆可單獨執行
python 02_controlflow/01_if_statements.py
```

建議使用 Python 3.11 以上版本（`match` 需 3.10+，`add_note()` 需 3.11+）。
