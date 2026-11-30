import joblib
import numpy as np

# Загружаем пайплайн и проверочные данные
pipeline = joblib.load('bikesouth_knn_pipeline.joblib')
check_data = joblib.load('knn_pipeline_check.joblib')

# Сравниваем прогнозы на одних и тех же строках
pred_ref = check_data['pred_ref']
pred_new = pipeline.predict(check_data['X_check'])

print('Количество несовпадений:', (pred_ref != pred_new).sum())
print('Предсказания совпадают:', np.array_equal(pred_ref, pred_new))
