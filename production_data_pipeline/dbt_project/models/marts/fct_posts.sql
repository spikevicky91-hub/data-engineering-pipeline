SELECT 
    id,
    userId,
    title,
    body,
    CURRENT_TIMESTAMP AS updated_at
FROM {{ ref('stg_posts') }}
