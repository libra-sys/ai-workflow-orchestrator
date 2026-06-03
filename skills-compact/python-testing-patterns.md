---
name: python-testing-patterns
description: Python测试策略：pytest、fixtures、mocking、TDD。用于编写测试、设置测试套件、实现测试最佳实践。
compact: true
original_lines: 1051
compressed_lines: 80
compression_ratio: 92%
---

# Python Testing Patterns (精简版)

## 适用场景
- 编写Python单元测试
- 设置测试套件和基础设施
- 实现测试驱动开发(TDD)
- 创建API和集成测试
- Mock外部依赖
- 测试异步代码

## 核心概念

### 测试类型
- **单元测试**：隔离测试单个函数/类
- **集成测试**：测试组件间交互
- **功能测试**：端到端测试完整功能
- **性能测试**：测量速度和资源使用

### AAA模式
- **Arrange**：设置测试数据和前置条件
- **Act**：执行被测试代码
- **Assert**：验证结果

## 快速开始

```python
# test_example.py
def add(a, b):
    return a + b

def test_add():
    result = add(2, 3)
    assert result == 5

# 运行: pytest test_example.py
```

## 常用模式

### 1. Fixtures
```python
import pytest

@pytest.fixture
def db():
    database = Database("sqlite:///:memory:")
    database.connect()
    yield database
    database.disconnect()

def test_query(db):
    results = db.query("SELECT * FROM users")
    assert len(results) == 1
```

### 2. 参数化测试
```python
@pytest.mark.parametrize("input,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
])
def test_double(input, expected):
    assert input * 2 == expected
```

### 3. Mock
```python
from unittest.mock import Mock, patch

def test_api_call():
    with patch('module.api_call') as mock_api:
        mock_api.return_value = {"status": "ok"}
        result = my_function()
        assert result["status"] == "ok"
        mock_api.assert_called_once()
```

### 4. 异常测试
```python
def test_raises():
    with pytest.raises(ValueError, match="invalid"):
        int("not_a_number")
```

## 常用命令

```bash
# 运行所有测试
pytest

# 运行特定文件
pytest test_module.py

# 显示详细输出
pytest -v

# 显示覆盖率
pytest --cov=src

# 失败后停止
pytest -x
```

## 最佳实践

1. 测试命名：`test_<功能>_<场景>_<预期结果>`
2. 每个测试只测试一个行为
3. 使用fixtures管理测试数据
4. 避免测试间依赖
5. Mock外部服务和IO
6. 测试边界条件和异常情况