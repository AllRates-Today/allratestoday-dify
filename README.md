# AllRatesToday for Dify

Official central bank exchange rates and live mid-market currency rates for Dify agents and workflows.

**Source repository:** https://github.com/AllRates-Today/allratestoday-dify

## Tools

| Tool | What it does | Parameters |
|---|---|---|
| Convert Currency | Converts an amount at the current mid-market rate | `source`, `target`, `amount` (default 1) |
| Get Central Bank Rate | Latest official rate, or full table, of one central bank, tax or customs authority | `bank`, and optionally `source` with `target` |
| List Central Banks | Finds the code of a bank or authority | `search` (optional) |

Each tool returns a text message and a JSON message.

## Setup

1. Create a free API key at https://allratestoday.com/register.
2. Install the plugin in Dify and open **Plugins > AllRatesToday**.
3. Paste the key and save. Dify checks it with one call to the usage endpoint.
4. Add the tools to an agent, or as nodes in a workflow or chatflow.

## Usage

Ask an agent:

- "What is the official ECB rate for USD to INR?"
- "Convert 250 GBP to JPY."
- "Which code does the Reserve Bank of India have?"

In a workflow, set `bank` to `ecb`, `source` to `EUR` and `target` to `USD` on the **Get Central Bank Rate** node, then read `rate` and `rate_date` from its JSON output.

An official rate carries its own date. On weekends and holidays the most recent table is returned. When a bank has no direct rate for a pair, it is calculated from that bank's official rates and `derived` is `true`.

## Connection requirements

The plugin makes HTTPS requests to `allratestoday.com` only. A self-hosted Dify needs outbound access to that host. Each tool call is one API request and counts against your plan's limit.

## Privacy

See [PRIVACY.md](PRIVACY.md).

## Support

support@allratestoday.com or the issues page of the source repository.

<sub>AllRatesToday is a trading name of ALLRATESTODAY LIMITED, registered in England and Wales, company number 17660007.</sub>
