# EZ Hire — Leadership Assessment Platform

AI-powered hiring tool that combines **Vietnamese Tử Vi astrology** chart analysis with **resume-based personality profiling** to evaluate candidate compatibility with a leader's team.

---

## Prerequisites

- **Python 3** (built into macOS — no install needed)
- An **OpenAI API key** with billing credits
  - Get a key: https://platform.openai.com/api-keys
  - Add credits: https://platform.openai.com/settings/billing

---

## How to Run

You need **two terminal windows** open at the same time.

### Terminal 1 — Start the Proxy

The proxy forwards browser requests to OpenAI securely (your API key stays server-side).

```bash
cd "/Users/hdobiz/Documents/Claude Code/EZ Hire"
python3 proxy.py sk-proj-YOUR_KEY_HERE
```

You should see:
```
Proxy running on http://localhost:8788/proxy
Keep this terminal open while using EZ Hire.
Press Ctrl+C to stop.
```

> **Tip:** If you don't want to type the key in the command, just run `python3 proxy.py` and you'll be prompted to enter it securely.

### Terminal 2 — Serve the App

```bash
cd "/Users/hdobiz/Documents/Claude Code/EZ Hire"
python3 -m http.server 8787
```

> If you get `OSError: [Errno 48] Address already in use`, run:
> ```bash
> kill $(lsof -ti:8787)
> ```
> Then try again.

### Open the App

Go to: **http://localhost:8787/standalone.html**

Enter any text in the API key field to get past the setup screen (the actual key lives in the proxy, not the browser).

---

## How to Use

### Phase 1 — Build the Leader Profile (done once)

1. **Upload the leader's Tử Vi chart** (PDF or image — JPG, PNG, WebP)
   - Click "Analyze Tử Vi Chart" to run AI analysis
   - Or click **"Skip this step →"** to proceed without it
2. **Upload the leader's resume** (PDF or image)
   - Click "Analyze Resume" to run AI analysis
   - Or click **"Skip this step →"** to proceed without it

Once both steps are done (or skipped), the Leader Profile is saved for the session.

### Phase 2 — Evaluate Candidates (repeatable)

1. **Upload the candidate's Tử Vi chart** → analyze or skip
2. **Upload the candidate's resume** → analyze or skip
3. Click **"Run Compatibility Analysis"** to get the full hiring report

The report includes:
- Compatibility verdict: **Yes / Conditional / No**
- Detailed reasoning
- How to work together
- Communication & delegation approach
- Best role for the candidate
- Watch-outs

Click **"Evaluate Another Candidate"** to run Phase 2 again with a new candidate while keeping the same leader profile.

---

## Stopping the App

- Press **Ctrl+C** in each terminal to stop the proxy and the file server.

---

## Files

| File | Purpose |
|------|---------|
| `standalone.html` | The entire app — single HTML file, no build step |
| `proxy.py` | Python proxy that forwards requests to OpenAI |
| `README.md` | This file |
