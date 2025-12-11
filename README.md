# DevOps Lab 6 - GitHub Actions

**Студент:** Іванищак Олег  
**Група:** ІПЗ-42  
**Email:** oleh.ivanyshchak.22@pnu.edu.ua

---

## Опис проекту

Простий Python проект з калькулятором для демонстрації GitHub Actions CI/CD pipeline.

## Структура проекту

```
lab6-github/
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions workflow
├── app/
│   ├── __init__.py
│   ├── calculator.py        # Основний модуль
│   └── main.py              # Точка входу
├── tests/
│   ├── __init__.py
│   └── test_calculator.py   # Тести
├── requirements.txt         # Залежності
└── README.md
```

## CI/CD Pipeline

Pipeline складається з **3 jobs**:

| Job | Опис | Умова запуску |
|-----|------|---------------|
| `lint` | Перевірка коду (flake8) | Всі гілки |
| `test` | Запуск тестів з coverage | Всі гілки |
| `build` | Збірка проекту | **Тільки main** |

### Особливості:
- ✅ Code coverage з лімітом **50%**
- ✅ Test report в артефактах
- ✅ Coverage report (XML + HTML)
- ✅ Build тільки на main гілці

## Гілки

- `main` - головна гілка (production)
- `develop` - гілка розробки

## Локальний запуск

```bash
# Встановити залежності
pip install -r requirements.txt

# Запустити тести
pytest tests/ -v --cov=app

# Запустити linter
flake8 app/

# Запустити додаток
python app/main.py
```

