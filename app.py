import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import joblib
import os

# Настройка страницы
st.set_page_config(
    page_title="Прогнозирование Profit для горной модели",
    page_icon="⛏️",
    layout="wide"
)

# Заголовок приложения
st.title("⛏️ Прогнозирование Profit (USD) для блоков горной модели")
st.markdown("---")

# Кэширование загрузки данных
@st.cache_data
def load_data():
    """Загрузка и предобработка данных"""
    try:
        df = pd.read_csv('mining_block_model.csv')
        return df
    except FileNotFoundError:
        st.error("Файл mining_block_model.csv не найден!")
        return None

# Кэширование обучения модели
@st.cache_resource
def train_model(df):
    """Обучение модели Random Forest"""
    # Создаем копию датасета
    df_model = df.copy()
    
    # Удаление избыточных признаков
    features_to_drop = ['Waste_Flag', 'Target', 'Block_ID']
    df_model = df_model.drop(columns=[col for col in features_to_drop if col in df_model.columns])
    
    # Удаление блоков с Waste
    if 'Rock_Type' in df_model.columns:
        df_model = df_model[df_model['Rock_Type'] != 'Waste'].copy()
    
    # Кодирование Rock_Type
    le_rock = LabelEncoder()
    if 'Rock_Type' in df_model.columns:
        df_model['Rock_Type_encoded'] = le_rock.fit_transform(df_model['Rock_Type'])
        df_model = df_model.drop(columns=['Rock_Type'])
    
    # Разделение на признаки и целевую переменную
    X = df_model.drop(columns=['Profit (USD)'])
    y = df_model['Profit (USD)']
    
    # Разделение на обучающую и тестовую выборки
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Обучение модели Random Forest
    rf_model = RandomForestRegressor(
        n_estimators=100,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        random_state=42,
        n_jobs=-1
    )
    
    rf_model.fit(X_train, y_train)
    
    # Оценка модели
    y_train_pred = rf_model.predict(X_train)
    y_test_pred = rf_model.predict(X_test)
    
    train_r2 = r2_score(y_train, y_train_pred)
    test_r2 = r2_score(y_test, y_test_pred)
    test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
    test_mae = mean_absolute_error(y_test, y_test_pred)
    
    return rf_model, le_rock, X_train.columns.tolist(), {
        'train_r2': train_r2,
        'test_r2': test_r2,
        'test_rmse': test_rmse,
        'test_mae': test_mae,
        'train_size': len(X_train),
        'test_size': len(X_test)
    }

# Загрузка данных
df = load_data()

if df is not None:
    # Обучение модели
    with st.spinner("Обучение модели Random Forest..."):
        model, label_encoder, feature_names, metrics = train_model(df)
    
    st.success("✅ Модель успешно обучена!")
    
    # Отображение информации о модели
    with st.expander("📊 Информация о модели", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("R² на обучающей выборке", f"{metrics['train_r2']:.4f}")
            st.metric("Размер обучающей выборки", f"{metrics['train_size']:,}")
        with col2:
            st.metric("R² на тестовой выборке", f"{metrics['test_r2']:.4f}")
            st.metric("Размер тестовой выборки", f"{metrics['test_size']:,}")
        with col3:
            st.metric("RMSE", f"{metrics['test_rmse']:.2f} USD")
            st.metric("MAE", f"{metrics['test_mae']:.2f} USD")
    
    st.markdown("---")
    
    # Интерфейс для ввода параметров
    st.header("📝 Ввод параметров для прогнозирования")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Координаты блока")
        x_coord = st.number_input("X координата", value=100.0, step=1.0)
        y_coord = st.number_input("Y координата", value=100.0, step=1.0)
        z_coord = st.number_input("Z координата", value=100.0, step=1.0)
        
        st.subheader("Характеристики руды")
        ore_grade = st.number_input("Ore_Grade (%)", min_value=0.0, max_value=100.0, value=50.0, step=0.1)
        tonnage = st.number_input("Tonnage (тонны)", min_value=0.0, value=1000.0, step=10.0)
        ore_value = st.number_input("Ore_Value (USD/tonne)", min_value=0.0, value=50.0, step=1.0)
    
    with col2:
        st.subheader("Затраты")
        mining_cost = st.number_input("Mining_Cost (USD)", min_value=0.0, value=10000.0, step=100.0)
        processing_cost = st.number_input("Processing_Cost (USD)", min_value=0.0, value=20000.0, step=100.0)
        
        st.subheader("Тип породы")
        rock_type = st.selectbox("Rock_Type", options=["Hematite", "Magnetite"], index=0)
    
    st.markdown("---")
    
    # Кнопка для прогнозирования
    if st.button("🔮 Рассчитать Profit", type="primary", use_container_width=True):
        try:
            # Подготовка данных для предсказания
            rock_type_encoded = label_encoder.transform([rock_type])[0]
            
            # Создание словаря с данными в правильном порядке признаков
            input_dict = {}
            for feature in feature_names:
                if feature == 'X':
                    input_dict[feature] = [x_coord]
                elif feature == 'Y':
                    input_dict[feature] = [y_coord]
                elif feature == 'Z':
                    input_dict[feature] = [z_coord]
                elif feature == 'Ore_Grade (%)':
                    input_dict[feature] = [ore_grade]
                elif feature == 'Tonnage':
                    input_dict[feature] = [tonnage]
                elif feature == 'Ore_Value (USD/tonne)':
                    input_dict[feature] = [ore_value]
                elif feature == 'Mining_Cost (USD)':
                    input_dict[feature] = [mining_cost]
                elif feature == 'Processing_Cost (USD)':
                    input_dict[feature] = [processing_cost]
                elif feature == 'Rock_Type_encoded':
                    input_dict[feature] = [rock_type_encoded]
            
            # Создание DataFrame с правильным порядком признаков
            input_data = pd.DataFrame(input_dict)
            
            # Убеждаемся, что порядок столбцов соответствует порядку при обучении
            input_data = input_data[feature_names]
            
            # Предсказание
            prediction = model.predict(input_data)[0]
        
            # Отображение результата
            st.markdown("### 🎯 Результат прогнозирования")
            
            result_col1, result_col2 = st.columns([2, 1])
            
            with result_col1:
                st.markdown(f"#### Прогнозируемый Profit: **{prediction:,.2f} USD**")
                
                # Интерпретация результата
                if prediction > 0:
                    st.success(f"✅ Блок является прибыльным. Ожидаемая прибыль: {prediction:,.2f} USD")
                else:
                    st.error(f"❌ Блок убыточен. Ожидаемый убыток: {abs(prediction):,.2f} USD")
            
            with result_col2:
                # Дополнительная информация
                st.info(f"""
                **Введенные параметры:**
                - X: {x_coord}
                - Y: {y_coord}
                - Z: {z_coord}
                - Ore Grade: {ore_grade}%
                - Tonnage: {tonnage:,.0f} т
                - Ore Value: {ore_value} USD/т
                - Mining Cost: {mining_cost:,.0f} USD
                - Processing Cost: {processing_cost:,.0f} USD
                - Rock Type: {rock_type}
                """)
            
            # Визуализация важности признаков
            st.markdown("---")
            st.subheader("📈 Важность признаков в модели")
            
            feature_importance = pd.DataFrame({
                'Признак': feature_names,
                'Важность': model.feature_importances_
            }).sort_values('Важность', ascending=False)
            
            st.bar_chart(feature_importance.set_index('Признак'))
            
            with st.expander("Подробная информация о важности признаков"):
                st.dataframe(feature_importance, use_container_width=True)
        
        except Exception as e:
            st.error(f"Ошибка при выполнении прогноза: {str(e)}")
            st.exception(e)
    
    # Боковая панель с информацией
    with st.sidebar:
        st.header("ℹ️ О приложении")
        st.markdown("""
        Это приложение использует модель **Random Forest** для прогнозирования 
        прибыльности блоков горной модели на основе их характеристик.
        
        **Используемые признаки:**
        - Координаты блока (X, Y, Z)
        - Содержание руды (Ore_Grade)
        - Тоннаж (Tonnage)
        - Стоимость руды (Ore_Value)
        - Затраты на добычу (Mining_Cost)
        - Затраты на переработку (Processing_Cost)
        - Тип породы (Rock_Type)
        
        **Целевая переменная:** Profit (USD)
        """)
        
        st.markdown("---")
        st.markdown("### 📊 Статистика модели")
        st.metric("R² Score", f"{metrics['test_r2']:.4f}")
        st.metric("RMSE", f"{metrics['test_rmse']:.2f} USD")
        st.metric("MAE", f"{metrics['test_mae']:.2f} USD")

else:
    st.error("Не удалось загрузить данные. Убедитесь, что файл mining_block_model.csv находится в той же директории.")
