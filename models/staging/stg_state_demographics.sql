with src as (
    select * from {{ source('raw','state_demographics') }}
)

select
    state,
    population,
    median_income,
    unemployment_rate,
    poverty_rate
from src