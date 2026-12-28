# Data Quality and Cleaning

## Inspection checklist

Establish row and column counts; row grain; column names, types, and units; candidate keys; relationships; date coverage and timezone; missing values; duplicates; numeric ranges; category consistency; and reconciliation with trusted totals.

## Missing values

1. Quantify missingness by field and, when useful, by segment or time.
2. Distinguish unknown, not applicable, not recorded, and zero.
3. Investigate concentration by source, period, or group.
4. Choose deletion, imputation, explicit unknown categories, or retention based on context.
5. Record the impact and compare key results before and after treatment.

Never replace missing numeric values with zero without evidence that zero is correct.

## Duplicates and keys

- Define a duplicate: identical row, repeated event, or repeated entity.
- Check candidate-key uniqueness before joining or aggregating.
- Before a join, measure key uniqueness and expected cardinality.
- After a join, compare row counts and unmatched keys to detect accidental row multiplication.
- Do not delete duplicate-looking records until legitimate repeated events have been ruled out.

## Type and format normalization

- Parse dates with explicit formats and timezone assumptions.
- Normalize whitespace and casing only when semantics allow.
- Standardize units before combining values.
- Preserve original columns or create cleaned derivatives for consequential transformations.
- Validate numeric parsing failures rather than silently coercing them.

## Outliers and anomalies

Flag unusual values using domain limits, distribution checks, robust statistics, or time-series residuals. Investigate source errors, one-off events, and legitimate extremes separately. Do not remove outliers solely because they are inconvenient.

## Reproducibility

Document source and extraction timestamp if known, filters and excluded records, transformations and rationale, row counts before and after material steps, assumptions, unresolved issues, and validation checks.

A quality score should never hide the underlying issues; show component checks alongside any score.
