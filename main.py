import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Этап 1–2. Загрузка данных из JSON в DataFrame
with open("events.json", "r", encoding="utf-8") as file:
    raw_data = json.load(file)

# Обработка обоих частых форматов: {"events": [...]} и [...]
if isinstance(raw_data, dict) and "events" in raw_data:
    df = pd.DataFrame(raw_data["events"])
else:
    df = pd.DataFrame(raw_data)

# Анализ распределения событий по полю signature
signature_counts = df["signature"].value_counts()
signature_percent = (df["signature"].value_counts(normalize=True) * 100).round(2)

summary = pd.DataFrame({
    "Количество": signature_counts,
    "Доля (%)": signature_percent
})

print(f"Всего событий: {len(df)}")
print(f"Уникальных типов (signature): {df['signature'].nunique()}\n")
print("Распределение событий по типам:")
print(summary)

# Этап 3. Визуализация распределения
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x=signature_counts.values,
    y=signature_counts.index,
    hue=signature_counts.index,
    palette="viridis",
    legend=False
)

# Подписи значений справа от столбцов
for container in ax.containers:
    ax.bar_label(container, padding=5)

plt.title("Распределение событий ИБ по типам (signature)", fontsize=14, pad=15)
plt.xlabel("Количество событий", fontsize=12)
plt.ylabel("Тип события (signature)", fontsize=12)
plt.tight_layout()

# Сохранение графика и отображение на экране
plt.savefig("events_distribution.png", dpi=150)
plt.show()