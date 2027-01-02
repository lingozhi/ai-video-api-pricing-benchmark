# 2026 AI Video, 4K Image & Multimodal API Pricing Benchmark (CC BY 4.0)

Open, machine-readable (`CSV` + `JSON` + Frictionless `datapackage.json`) benchmark tracking **per-second AI video generation API prices**, **4K commercial image generation prices**, **minimum deposit requirements**, and **failed-task billing policies** across multimodal developer gateways.

- **License**: [CC BY 4.0](LICENSE) (`CITATION.cff` included)
- **Machine-Readable Data**: [`data/latest.csv`](data/latest.csv) · [`data/latest.json`](data/latest.json) · [`data/providers.csv`](data/providers.csv) · [`datapackage.json`](datapackage.json)
- **Live Upstream Feed**: [Interactive Pricing Benchmark](https://open.scenepond.ai/en/benchmarks/ai-video-api-pricing?utm_source=github&utm_medium=readme&utm_campaign=pricing_benchmark) · `https://open.scenepond.ai/en/benchmarks/ai-video-api-pricing.csv` & `.json` (`OpenAPI 3.1`: `https://open.scenepond.ai/openapi.json`)
- **1-Click Pre-Filled Live Trials (`$1` Non-Expiring Balance · `$0` on Failed Runs)**: [Seedance 2.6 Flash (`$0.0265/s`)](https://open.scenepond.ai/en/studio?mode=videos&model=scenepond-js%2Fseedance-2.6-flash%2Ftext-to-video&remix=1&clip=seedance-dialogue&utm_source=github&utm_medium=readme&utm_campaign=pricing_benchmark) · [Kling 4.5 3×3 45s (`$0.0353/s`)](https://open.scenepond.ai/en/studio?mode=videos&model=scenepond-ks%2Fkling-v4.5-preview%2Fimage-to-video&remix=1&clip=kling-skyfall&utm_source=github&utm_medium=readme&utm_campaign=pricing_benchmark) · [HappyWan 45s Lip-Sync (`$0.0176/s`)](https://open.scenepond.ai/en/studio?mode=videos&model=alibaba%2Fhappywan-jh%2Ftext-to-video&remix=1&clip=happywan-dialogue&utm_source=github&utm_medium=readme&utm_campaign=pricing_benchmark)

---

## 1. Per-Second AI Video Generation API Reference Rates (Pay-Per-Call, No Monthly Subscription)

| Model Family | Task Surface | Developer | Starting Rate (USD) | Output Yield per `$1` | Native Audio / Lip-Sync | Max Single Take |
| --- | --- | --- | --- | --- | --- | --- |
| **Muse Video 2** (`scenepond-ns/muse-video-2/*`) | Text / Image / Reference-to-Video | Meta | **`$0.0096 / sec`** | `~104 seconds` (`~20` × 5s clips) | — | 5s–10s |
| **Seedance 2.0 Mini** (`scenepond-js/seedance-2.0-mini/*`) | Text / Image / Reference-to-Video | ByteDance | **`$0.0132 / sec`** | `~75 seconds` (`~15` × 5s drafts) | — | 5s–10s |
| **MiniMax H3 Max Turbo** (`minimax/h3-max-turbo/*`) | Text / Image-to-Video | MiniMax | **`$0.0170 / sec`** | `~58 seconds` | Yes | 6s–10s |
| **HappyWan 45s** (`alibaba/happywan-jh/*`) | Text / Image / Reference-to-Video | Alibaba | **`$0.0176 / sec`** | `~56 seconds` | **Yes (syllable lip-sync)** | **Up to 45s continuous** |
| **Seedance 2.6 Flash** (`scenepond-js/seedance-2.6-flash/*`) | Text / Image / Reference-to-Video | ByteDance | **`$0.0265 / sec`** | `~37 seconds` (`~7` × 5s clips) | **Yes (voiced dialogue + foley)** | 5s–15s |
| **Kling 4.5 Preview** (`scenepond-ks/kling-v4.5-preview/*`) | Text / Image-to-Video | Kuaishou | **`$0.0353 / sec`** | `~28 seconds` | **Yes (action foley + 3×3 9-grid)** | **3s–45s multi-shot** |
| **Seedance 2.6** (`scenepond-js/seedance-2.6/*`) | Text / Image / Reference-to-Video | ByteDance | **`$0.0824 / sec`** | `~12 seconds` | **Yes (cinema lip-sync + foley)** | 5s–15s |
| **Veo 3.1 / Veo 4.1 Series** (`google/veo-*`) | Text / Image-to-Video | Google | See [`data/latest.csv`](data/latest.csv) | Pay-per-second (no GCP Vertex quota setup) | Yes | 5s–8s |

---

## 2. Platform Billing Rules & Developer Reliability Comparison (`data/providers.csv`)

| Platform | Minimum Entry | Credit Expiry | Failed-Task Billing Policy | Unified `/v1` Chat + Media | Max Single-Take Video |
| --- | --- | --- | --- | --- | --- |
| **Scenepond** (`https://open.scenepond.ai/v1`) | **`$1` prepaid top-up, `$0` monthly fee** | Non-expiring balance | **`$0` charged automatically (`error.charged: false`)** | Yes (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`, `POST /v1/tasks`) | **45s continuous (HappyWan) / 28s 9-grid (Kling 4.5)** |
| **BytePlus ModelArk** | Enterprise cloud account & regional console onboarding | Cloud billing & voucher rules | Varies by regional contract & async job state | ByteDance/Seed ecosystem only | 5s–15s |
| **Runware** | Higher wallet deposit threshold | Prepaid wallet terms | Inference-specific error rules | Custom WebSocket/REST payloads (no `/v1/messages` LLM gateway) | Model-dependent |
| **WaveSpeedAI** | Concurrency tiers gated by deposit (`$1,000+` Gold, `$5,000+` Ultra) | Prepaid balance | Mid-execution compute failures may still incur charges | Split hosts (`llm.wavespeed.ai/v1` vs media API) | Model-dependent |
| **Replicate** | Pay-as-you-go card / prepaid billing | Pay-as-you-go | GPU wall-clock seconds vary with cold boots | Container predictions API | Model-dependent |
| **Runway API** | Separate Runway developer credit purchase | Credits expire 365 days after purchase | System-error credit refund | Runway video/image models only | 5s–10s |
| **Together AI** | `$5` minimum initial credit deposit | Prepaid credit terms | Standard API status billing | Open-weight LLMs + image + selected partner video | Model-dependent |

---

## 3. Reproducible Validation & Zero-Charge Quote Check

Validate the committed CSV/JSON snapshot locally with Python 3.9+ (zero third-party dependencies):

```bash
python3 scripts/update_benchmark.py --validate-only
python3 -m unittest discover -s tests -v
```

Verify any live model schema and exact USD quote before spending balance (`$0` dry-run):

```bash
npx -y scenepond generate \
  --model scenepond-js/seedance-2.6-flash/text-to-video \
  --duration 5 \
  --aspect-ratio 16:9 \
  --prompt "Close-up spoken dialogue in rain, shallow depth of field, native audio" \
  --dry-run
```

## License

Released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
