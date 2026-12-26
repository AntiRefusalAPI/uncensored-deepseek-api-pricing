# Uncensored DeepSeek API pricing

Input and output prices for the uncensored (abliterated) DeepSeek V4.1 Flash 1214 on 15 API providers, in USD per 1M tokens. Uncached input. Prices checked December 26, 2026. The estimates exclude trial credits, fees and per-request rounding. Providers list the 1214 release, but their model weights and settings can differ.

This repository is maintained by [Anti-Refusal](https://antirefusal.com/en/), one of the providers in the table. Anti-Refusal charges **$0.075 for input and $0.15 for output**. Before your first top-up, you can try the text request below without a card if you meet the [free trial conditions](https://antirefusal.com/en/trial-terms) and places are available. Top-ups start at $5 with no subscription.

| Provider | Input | Output | 10M in + 10M out |
|---|---:|---:|---:|
| [Anti-Refusal](https://antirefusal.com/en/uncensored-deepseek-api) | $0.075 | $0.15 | $2.25 |
| [Venice](https://api.venice.ai/api/v1/models?type=text) | $0.075 | $0.30 | $3.75 |
| [Compute Cheap](https://compute.cheap/docs/pricing) | $0.0938 | $0.375 | $4.69 |
| [Lutheos](https://lutheos.com/en/models/deepseek-v4.1-flash-abliterated) | $0.10 | $0.40 | $5.00 |
| [Unlid](https://unlid.ai/models/deepseek-v4.1-flash-abliterated?lang=en) | $0.11 | $0.41 | $5.20 |
| [Abliterator](https://abliterator.ai/pricing) | $0.12 | $0.45 | $5.70 |
| [UncensoredLabs](https://uncensoredlabs.dev/uncensored-deepseek) | $0.12 | $0.45 | $5.70 |
| [Sidehop](https://sidehop.com/uncensored-llm-api/) | $0.12 | $0.51 | $6.30 |
| [NotHoly](https://notholy.com/) | $0.14 | $0.52 | $6.60 |
| [bf16.ai](https://bf16.ai/pricing) | $0.14 | $0.55 | $6.90 |
| [NanoGPT](https://nano-gpt.com/models/text/dealignai/deepseek-v4.1-flash-1214-uncensored) | $0.15 | $0.60 | $7.50 |
| [AI/ML API](https://aimlapi.com/ai-ml-api-pricing) | $0.10 | $1.00 | $11.00 |
| [NEAR AI](https://near.ai/models/deepseek-ai/DeepSeek-V4.1-Flash-1214-abliterated) | $0.30 | $1.20 | $15.00 |
| [OpenUncensored](https://openuncensored.com/uncensored-deepseek-v4-1-api) | $0.33 | $1.32 | $16.50 |
| [nokeep](https://nokeep.ai/api) | $0.45 | $1.75 | $22.00 |

Venice’s API still shows promotional rates after the [advertised end date](https://venice.ai/models/deepseek-v4-1-flash-1214-unrestricted) (regular: $0.15 / $0.60). NotHoly and AI/ML API also show discounts. For NEAR AI, we used the [pricing table](https://near.ai/pricing) and model FAQ. The model page also quotes a different price in its description.

The table uses published pay-as-you-go rates.

The same data is in [prices.csv](prices.csv). To report a changed price, open an issue with a link to the provider's page.

## Estimate your own cost

Clone the repository and pass the number of requests, input tokens and output tokens per request. The script needs only Python 3.

```bash
python cost.py 1000 2000 2000
```

```text
Anti-Refusal     $0.45
Venice           $0.75
Compute Cheap    $0.94
Lutheos          $1.00
Unlid            $1.04
Abliterator      $1.14
UncensoredLabs   $1.14
Sidehop          $1.26
NotHoly          $1.32
bf16.ai          $1.38
NanoGPT          $1.50
AI/ML API        $2.20
NEAR AI          $3.00
OpenUncensored   $3.30
nokeep           $4.40
```

Output includes reasoning tokens, so take the numbers from the `usage` object of a real response.

## Call the model

Anti-Refusal accepts the OpenAI Chat Completions format. [Register and create an API key](https://api.antirefusal.com/pay/?lang=en#register), then run:

```bash
curl https://api.antirefusal.com/v1/chat/completions \
  -H "Authorization: Bearer $ANTI_REFUSAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash-uncensored",
    "messages": [{"role": "user", "content": "Reply with OK."}],
    "max_tokens": 128
  }'
```

- [Uncensored DeepSeek API comparison and FAQ](https://antirefusal.com/en/uncensored-deepseek-api)
- [Use it in OpenCode](https://antirefusal.com/en/integrations/opencode)
- [Examples for Python, JavaScript, Cline and other clients](https://github.com/AntiRefusalAPI/chat-completions-examples)

The model is tuned for fewer refusals. Some requests may still be declined. See [pricing, age and region requirements](https://antirefusal.com/en/pricing) before you register.
