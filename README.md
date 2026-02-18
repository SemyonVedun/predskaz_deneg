# Приложение для прогнозирования Profit (USD) для блоков горной модели

Streamlit приложение для прогнозирования прибыльности блоков горной модели на основе обученной модели Random Forest.

## Описание

Это приложение использует модель машинного обучения Random Forest для предсказания целевой переменной **Profit (USD)** на основе характеристик блока горной модели.

## Установка

1. Установите необходимые зависимости:
```bash
pip install -r requirements.txt
```

## Запуск приложения

**Вариант 1 (рекомендуется на Windows):**
```bat
run_app.bat
```

**Вариант 2:** через командную строку:
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Приложение откроется в браузере по адресу `http://localhost:8501`

## Использование

1. Приложение автоматически загрузит данные из файла `mining_block_model.csv` и обучит модель Random Forest
2. Введите параметры блока:
   - Координаты (X, Y, Z)
   - Характеристики руды (Ore_Grade, Tonnage, Ore_Value)
   - Затраты (Mining_Cost, Processing_Cost)
   - Тип породы (Rock_Type)
3. Нажмите кнопку "Рассчитать Profit"
4. Получите прогноз прибыльности блока

## Используемые признаки

- **X, Y, Z** - координаты блока
- **Ore_Grade (%)** - содержание руды в процентах
- **Tonnage** - тоннаж блока
- **Ore_Value (USD/tonne)** - стоимость руды за тонну
- **Mining_Cost (USD)** - затраты на добычу
- **Processing_Cost (USD)** - затраты на переработку
- **Rock_Type** - тип породы (Hematite или Magnetite)

## Целевая переменная

**Profit (USD)** - прогнозируемая прибыль от блока в долларах США.

## Технические детали

- Модель: Random Forest Regressor
- Метрики качества модели отображаются в интерфейсе
- Модель автоматически обучается при запуске приложения
- Используется кэширование для ускорения работы

## Загрузка на GitHub

### Вариант 1: GitHub Desktop (рекомендуется, если Git не установлен)

1. Скачайте и установите [GitHub Desktop](https://desktop.github.com/)
2. Войдите в свой аккаунт GitHub
3. File → Add Local Repository → выберите папку проекта
4. Нажмите "Publish repository" и следуйте инструкциям

### Вариант 2: Через веб-интерфейс GitHub

1. Создайте новый репозиторий на [github.com](https://github.com/new) (без README, без .gitignore)
2. На странице репозитория нажмите **"uploading an existing file"**
3. Перетащите все файлы проекта:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `run_app.bat`
   - `install_deps.bat`
   - `mining_block_model.csv`
   - `.gitignore`
4. Нажмите **"Commit changes"**

### Вариант 3: Через командную строку (если Git установлен)

1. Установите Git: [git-scm.com/download/win](https://git-scm.com/download/win)
2. Создайте новый репозиторий на [github.com](https://github.com/new) (без README, без .gitignore)
3. Откройте **cmd** и выполните:

```bash
cd /d "C:\Users\Семен Симонов\Desktop\ii v dob prom"
git init
git add .
git commit -m "Initial commit: Streamlit app for Profit prediction"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git
git push -u origin main
```

Замените `ВАШ_ЛОГИН` и `ИМЯ_РЕПОЗИТОРИЯ` на свои данные.
