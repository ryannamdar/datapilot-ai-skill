# Visualization and Reporting

## Choose a chart for the question

| Question | Useful visual |
|---|---|
| How does a metric change over time? | Line chart |
| How do categories compare? | Sorted bar chart |
| What is the distribution? | Histogram or box plot |
| How are two numeric measures related? | Scatter plot |
| How does a total break down? | Stacked bar; use pie/donut sparingly |
| Where do values vary geographically? | Map, only when location is meaningful |
| How does a process convert? | Funnel with explicit stage definitions |

Avoid 3D charts, unnecessary decoration, truncated axes that exaggerate differences, and too many series.

## Chart standards

- Use a descriptive title stating the measure and scope.
- Label axes, units, date grain, and relevant denominators.
- Use consistent scales when comparing panels or periods.
- Sort categorical bars by value unless natural order matters.
- Show sample sizes or uncertainty where they affect interpretation.
- Annotate events only when supported by evidence.
- Make color meaningful and ensure the chart remains understandable without color alone.
- Avoid precision that the source data does not support.

## Dashboard design

Start from decisions and questions, not available chart types. A useful dashboard often includes a small set of defined headline KPIs, trend views with comparable periods, actionable breakdowns, predictable filters, and metric definitions with source and refresh timestamp.

Keep definitions consistent across charts. Display denominators for rates and explain whether values are gross, net, booked, or recognized.

## Report structure

1. **Executive summary:** main answer and most important evidence.
2. **Scope and method:** source, period, population, filters, definitions, and method.
3. **Findings:** prioritize material findings and include supporting values and comparisons.
4. **Interpretation and limitations:** separate observations from explanations; identify uncertainty and alternative interpretations.
5. **Recommendations:** tie actions to findings and define how outcomes will be measured.

## Communicating uncertainty

Use phrases such as “the data shows,” “is associated with,” and “under these assumptions.” Avoid “caused” unless the design supports causal inference. Clearly label forecasts, estimates, and unverified hypotheses.
