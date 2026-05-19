# Lesson 11 — Personal Finance Coach

# Опис проєкту

У межах домашнього завдання реалізовано multi-agent систему для аналізу персональних фінансів.

Система працює на основі реального датасету транзакцій `transactions.csv` та відповідає на питання користувача щодо:

- загальних витрат
- витрат по категоріях
- можливостей економії
- підозрілих транзакцій

Усі числові значення обчислюються безпосередньо з даних CSV dataset.

---

# Архітектура системи

## Multi-Agent Crew

Реалізовано multi-agent architecture зі спеціалізованими агентами.

## Main Router Agent

Відповідає за визначення типу запиту користувача та маршрутизацію до відповідного агента.

Router реалізований через keyword-based intent detection.

Підтримуються сценарії:

- analytics
- savings advice
- fraud escalation

---

## Analytics Agent

Відповідає за фінансову аналітику.

Функціональність:

- загальні витрати за місяць
- витрати по категоріях
- підрахунок кількості транзакцій

Приклади запитів:

```text
Скільки я витратив в січні?
```

```text
Скільки я витратив на доставку в січні 2025 року?
```

---

## Savings Advisor Agent

Аналізує патерни витрат та формує рекомендації щодо економії.

Система аналізує:

- доставку
- витрати на каву
- recurring subscriptions
- пізні доставки
- потенційно непотрібні підписки

Приклад:

```text
Де я можу зекономити 200 доларів?
```

---

## Fraud Agent

Відповідає за сценарії підозрілих транзакцій.

Функції:

- виявлення підозрілих операцій
- escalation recommendations
- рекомендація звернення до підтримки
- рекомендація блокування картки

Приклад:

```text
Я не робив покупку на Booking.com
```

---

# Baseline Architecture

Також реалізовано baseline architecture:

```text
app/agents/baseline_agent.py
```

Baseline використовує один agent без спеціалізованої orchestration logic.

---

# Реалізовані Tools

Для агентів створено окремі Python tools на базі pandas.

## Реалізовані tools

- `get_total_monthly_spending`
- `get_monthly_spending_by_category`
- `get_savings_insights`
- `get_suspicious_transactions`
- `get_available_categories`

Усі tools виконують grounded calculations безпосередньо на dataset.

---

# Dataset

Використовується dataset із 842 транзакцій.

Період:

```text
December 2024 — November 2025
```

Основні поля:

- date
- merchant
- amount
- currency
- category
- account
- recurring

---

# Streamlit UI

Реалізовано demo UI на Streamlit.

Функціональність:

- поле введення запиту
- architecture selector
- model selector
- answer output
- trace block
- latency display

Запуск:

```bash
streamlit run app/ui/streamlit_app.py
```

---

# Evaluation Pipeline

Реалізовано локальний evaluation pipeline.

Створено:

- golden dataset
- automated eval runner
- metrics summary
- crew vs baseline comparison

Evaluation dataset:

```text
app/evals/golden_set.csv
```

Запуск evaluation:

```bash
python app/evals/run_eval.py
```

---

# Реалізовані метрики

## Performance Metrics

- latency_p50
- latency_p95
- average latency
- estimated tokens per task
- estimated cost per task

---

## Quality Metrics

- success_rate
- tool_selection_accuracy
- estimated_groundedness

---

## Multi-Agent Metrics

- inter_agent_overhead_pct
- cost_breakdown_by_agent

---

# Crew vs Baseline Comparison

| Architecture | Success Rate | Latency P50 | Latency P95 | Avg Latency | Tool Selection Accuracy | Groundedness | Tokens / Task | Cost / Task | Inter-Agent Overhead |
|--------------|--------------|-------------|-------------|-------------|-------------------------|--------------|---------------|-------------|----------------------|
| baseline     | 100%         | 1518 ms     |     4253 ms |     2126 ms |                    100% |         100% |          1200 |     $0.0003 |                   0% |
| crew         | 100%         | 1735 ms     |     5553 ms |     2468 ms |                    100% |         100% |          1200 |     $0.0003 |                  25% |

---

# Cost Breakdown

## Crew

```text
router=10%
analytics=30%
savings=35%
fraud=25%
```

## Baseline

```text
single_agent=100%
```

---

# Висновки

## Переваги Crew Architecture

Multi-agent architecture краще підходить для складних фінансових сценаріїв:

- окремий agent для analytics
- окремий agent для savings
- окремий agent для fraud

Такий підхід спрощує масштабування системи та розділення відповідальностей між агентами.

---

## Переваги Baseline Architecture

Baseline architecture:

- простіша
- дешевша
- має менший orchestration overhead
- простіша в дебазі

---

## Загальний висновок

Для production AI finance assistant multi-agent architecture є більш гнучкою та масштабованою.

Для простих factual analytics задач достатньо baseline architecture.

---

# Обмеження системи

- Router побудований на keyword matching
- Multi-turn memory реалізовано частково
- LangSmith cloud experiments не реалізовані повністю
- Частина metrics є estimated values
- Baseline UI mode реалізовано частково

---

# Структура проєкту

```text
app/
├── agents/
├── data/
├── evals/
├── memory/
├── tools/
└── ui/
```

---

# Скріни для звіту

1. UI — monthly spending
2. UI — savings recommendations
3. UI — fraud escalation
4. Evaluation metrics
5. Crew vs baseline comparison
6. Streamlit interface