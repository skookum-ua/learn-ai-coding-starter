Your plan limits
You're on Copilot Pro, free via the teacher/maintainer verification — that gives you Pro entitlements, not Pro+.
 	Copilot Pro (yours)
Price	$0 (normally $10/mo)
Base AI credits	1,000 / month
Flex allotment	+500 / month
Total allowance	1,500 AI credits (= $15 of model usage)
1 credit	$0.01 USD
Reset	00:00 UTC on the 1st; unused credits do not roll over
Code completions	Unlimited (not billed in credits)
Billed in credits	Chat, CLI, agent mode — i.e. everything OpenCode does
Your opencode models list confirms this: it contains exactly the Pro-tier set. Opus 4.8/5/5.5, Claude Fable 5/5.1, Gemini 4 Argon, GPT-6 Sol/Astra are Pro+ and are absent from your list.
If you blow through 1,500 credits, extra usage is billed at 1 credit = $0.01 — so set a **Bundled AI credits budget of $0** with "stop usage at limit" on the billing settings page if you don't want a surprise charge.
Your 14 Copilot models, ranked for agentic coding
Prices are per 1M tokens (input / output), from GitHub's pricing page.
Model	Class	In / Out	Verdict
- claude-sonnet-5.5	Versatile	$2 / $10 (cached in $0.10)	Best default. Strong tool-calling and diff editing, cheap cached reads.
- gpt-6.1-terra	Versatile	$1 / $5	Best value. Half the output cost of Sonnet at comparable capability.
- gpt-5.3-codex	Powerful	$1.75 / $14	Best for deep/large refactors, but $14 output bleeds credits on long diffs.
- grok-4.7	Versatile	$2 / $6	Cheapest mid-tier output; good for fast explore/debug loops. 4.7 > 4.6, same price.
- gemini-3.8-flash	Versatile	$0.75 / $3.75	Great for reading/summarising big contexts cheaply (promo price through Dec 31).
- claude-sonnet-5	Versatile	$2 / $10	Slightly older Sonnet; only use if 5.5 misbehaves.
- kimi-k3	Powerful	$3 / $15	Genuinely strong, but the most expensive thing you have. Occasional use only.
- gpt-5.6-terra	Versatile	$2 / $12	Worse price/performance than 6.1 Terra. Skip.
- claude-haiku-4.5	Versatile	$1 / $5	Superseded by Haiku 5.5 at 1/10th the price. Skip.
- claude-haiku-5.5	Lightweight	$0.10 / $0.50	Excellent subagent / small-edit model.
- gpt-6-luna	Lightweight	$0.10 / $0.50	Same job as Haiku 5.5, cheapest of all.
- gpt-5.6-luna	Lightweight	$0.20 / $1.20	Worse than 6 Luna. Skip.
- mai-code-1.1-flash	Lightweight	$0.20 / $1.20	Fine for boilerplate; no reason to prefer it.
Caveat: GitHub's "Powerful / Versatile / Lightweight" labels are cost tiers, not benchmarks — the ordering above is price-per-token plus known coding strengths, not something I measured.
Practical setup for a 1,500-credit month
- Main agent: github-copilot/claude-sonnet-5.5. A typical turn (~25k input mostly cached, ~2k output) lands around 3–5 credits, so roughly 300–500 turns of headroom.
- Subagents / explore / small fixes: github-copilot/gpt-6-luna or claude-haiku-5.5 — ~10x cheaper per call.
- Big unfamiliar codebase reading: gemini-3.8-flash.
- Rare heavy lifting: gpt-5.3-codex or kimi-k3.
- Reset your baseline estimate: a long agent session (100k+ context, many tool calls) costs 10–30x a single chat turn, and each OpenCode tool loop is another billed request. Watch the usage dashboard at github.com/settings/copilot — 1,500 credits go fast under agentic use.
- Skip the "$10/50"-tier models entirely on this budget; one long session can eat a third of your month.
Switch with /models in the TUI, or pin it in opencode.json:
{ "model": "github-copilot/claude-sonnet-5.5" }