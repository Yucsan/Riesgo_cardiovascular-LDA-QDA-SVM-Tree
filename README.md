# 🫀 Riesgo cardiovascular: comparativa de cinco clasificadores

[English version](README.en.md)

Regresión logística, LDA, QDA, SVC y árbol de decisión para predecir la mortalidad por insuficiencia cardíaca en 299 pacientes. División estratificada 80/20, Stratified K-Fold de 5 particiones y `GridSearchCV` para SVC.

## ⚠️ Revisión posterior: fuga de información
`tension` y `fumador` determinan por completo `fallecimiento` en este dataset. Los resultados originales del notebook **no reflejan capacidad predictiva real**, de modo que se reevaluaron los modelos sin esas columnas, con la misma semilla y división:

| Modelo | Test original (con fuga) | CV sin fuga | Test sin fuga | Recall fallecido sin fuga |
|---|---|---|---|---|
| Regresión logística | 91,7 % | 80,7 % | 83,3 % | 0,58 |
| LDA | 88,3 % | 80,7 % | 81,7 % | 0,58 |
| QDA | 86,7 % | 73,6 % | 73,3 % | 0,32 |
| SVC | 91,7 % | 79,9 % | 81,7 % | 0,58 |
| **Árbol de decisión** | 95,0 % | **83,7 %** | **83,3 %** | **0,74** |

El árbol sigue siendo el mejor en validación cruzada, pero ronda el **83 %**, no el 95 %. Al quitar también `seguimiento`, que puede no conocerse al predecir, su accuracy en test baja al **68,3 %**, igual que predecir siempre la clase mayoritaria.

La reevaluación se hizo en un script aparte; el notebook conserva el análisis original. El árbol de la imagen también es el original:

![Árbol de decisión](images/arbol.png)

## Lo aprendido
- Una métrica muy alta es motivo para revisar los datos antes de celebrarla.
- El accuracy no basta con clases desbalanceadas: aquí importa el recall de los fallecidos.
- El modelo debe elegirse con validación cruzada. El notebook original lo elige con el test.

## Ejecución
Abre `Chang_Cam_FernandoYucsan_ECV.ipynb` junto a `historial_clinico.csv`. Para reproducir la reevaluación: `python reevaluacion_sin_fuga.py`. Requiere pandas, scikit-learn y Matplotlib. Cifras obtenidas con scikit-learn 1.9.1; con 1.5.2, la CV de QDA es 73,2 %.

Proyecto educativo, **no es una herramienta clínica**.
