# Factory Helpdesk AI Lab

A Python prototype that answers factory IT questions from five fictional helpdesk notes. Try it offline or compare the same evidence and prompt across Gemini and OpenAI. The seven-case evaluation includes five supported questions and two with no matching evidence.

```bash
python lab.py --ask "My barcode scanner is offline. What can I check?"
python lab.py --eval
python -m unittest -v
```

Run these commands in this folder using Python 3.9+. Demo mode returns a matching note directly, without credentials or network calls. You can also run it from a shell cell in Colab after uploading these project files to the Colab workspace.

## Try the providers

- **Gemini:** set `GEMINI_API_KEY` privately and set `GEMINI_MODEL` to a model ID available to your key that supports `generateContent` with JSON output. Run `python lab.py --provider gemini --eval`.
- **OpenAI:** set `OPENAI_API_KEY` privately and set `OPENAI_MODEL` to a model ID available to your API project that supports Responses and JSON mode. Run `python lab.py --provider openai --eval`.
- **Compare:** after configuring both sets of variables, run `python lab.py --provider both --eval`. API access is separate from a ChatGPT subscription. Live calls may incur charges and send the question and selected sample notes to the provider. Keep real employee, company, and production data out of this demo.
- **ChatGPT without an API key:** run `python lab.py --chatgpt-prompt "What should I check when the label printer queue is stuck?"`. Paste the printed prompt into ChatGPT and manually check the citations against the included notes.
- **Codex:** the included `AGENTS.md` tells Codex how to run the offline tests and improve the lab without exposing secrets or mixing offline results with live scores.

## How it works

1. Match question keywords against the sample notes and select up to two notes.
2. If no note qualifies, return an abstention without calling a provider. Otherwise pass the same prompt and evidence to the selected provider.
3. Check result structure and reject citations outside the retrieved notes. The evaluation additionally checks for expected source IDs and answer phrases, and reports elapsed time.

The offline demo passed all seven fixture cases. Provider request and response handling is covered by mocked tests; live model quality has not been measured. A valid source ID alone does not prove that the source supports the answer. The small, hand-written evaluation checks the workflow, not production readiness.

References: [Google Gemini API](https://ai.google.dev/gemini-api/docs) · [OpenAI Responses text guide](https://developers.openai.com/api/docs/guides/text)
