# Analysis and SQL Playbook

## Start with the question

Define the population and unit of analysis, outcome or KPI, comparison dimensions, time period and baseline, filters, exclusions, and business constraints.

## Core methods

- **Descriptive:** counts, sums, averages, medians, percentiles, distributions, and rates. State denominators and units.
- **Segmentation:** compare meaningful groups; check sample sizes and mix changes.
- **Time series:** use consistent buckets and comparable periods; check gaps, partial periods, seasonality, and one-off events.
- **Funnel/cohort:** define entry, conversion, retention, cohort assignment, observation window, and denominator.
- **Inference:** state method, assumptions, sample size, and practical significance. Statistical significance is not proof of business importance or causation.
- **Forecasting:** use a transparent baseline, time-aware validation, and report horizon and uncertainty. Avoid future-data leakage.

## SQL safety and quality

- Identify the SQL dialect (PostgreSQL, BigQuery, Snowflake, SQL Server, SQLite, etc.).
- Use explicit column lists in production examples.
- Parameterize user-supplied values; never concatenate untrusted input into SQL.
- Qualify ambiguous columns and make join keys explicit.
- Check join cardinality and null behavior.
- Use deterministic ordering with LIMIT, ranking, or window functions.
- Avoid destructive statements unless explicitly requested and understood.
- Explain dialect-specific syntax and alternatives.

## Reusable SQL patterns

### Duplicate key check

    SELECT customer_id, COUNT(*) AS row_count
    FROM customers
    GROUP BY customer_id
    HAVING COUNT(*) > 1;

### Monthly aggregation (PostgreSQL-style)

    SELECT
      DATE_TRUNC('month', order_date) AS month,
      SUM(amount) AS revenue,
      COUNT(DISTINCT order_id) AS orders
    FROM orders
    WHERE order_date >= :start_date
      AND order_date < :end_date
    GROUP BY 1
    ORDER BY 1;

Adapt date functions and parameter syntax to the target database. Verify table grain before using the example.

### Null and range check

    SELECT
      COUNT(*) AS total_rows,
      COUNT(*) FILTER (WHERE amount IS NULL) AS missing_amounts,
      COUNT(*) FILTER (WHERE amount < 0) AS negative_amounts
    FROM transactions;

The FILTER clause is supported by PostgreSQL and some other engines; use conditional aggregation where unsupported.

## Calculation discipline

- Revenue is the sum of the defined revenue field, not automatically order count × average order value.
- Conversion rate = conversions / eligible population; define eligibility.
- Percentage change = (new - old) / old; handle zero or negative baselines explicitly.
- Percentage-point change = new rate - old rate.
- Weighted averages require appropriate weights and a clear denominator.

Reconcile key totals and independently verify important calculations before presenting conclusions.
