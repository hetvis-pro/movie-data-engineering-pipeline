{% macro no_nulls_in_columns(model) %}
    SELECT * FROM {{model}} WHERE
    {% for col in adapter.%}
{% endmacro %}