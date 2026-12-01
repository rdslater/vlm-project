# Ollama setup

1. Download (or update) ollama `curl -fsSL https://ollama.com/install.sh | sh`
2. Start or restart ollama `sudo systemctl restart ollama`
3. Pull your model `ollama pull qwen3-vl:8b-instruct`
4. Smoke test `curl http://localhost:11434/api/generate -d '{"model": "qwen3-vl:8b-instruct"}'`


