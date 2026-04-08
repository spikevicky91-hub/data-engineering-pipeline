-- Example SCD Type 2
SELECT 
    userId,
    CURRENT_TIMESTAMP AS valid_from,
    NULL AS valid_to,
    TRUE AS is_current
FROM {{ ref('stg_posts') }}
