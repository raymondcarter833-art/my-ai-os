#!/bin/sh
# Installs the AI brain the first time the OS runs

if command -v ollama >/dev/null 2>&1 && ollama list 2>/dev/null | grep -q "llama3.2:1b"; then
  echo "AI brain is already installed."
  sleep 3
  exit 0
fi

echo "Setting up your AI brain. This needs internet and takes a while..."

if ! command -v ollama >/dev/null 2>&1; then
  curl -fsSL https://ollama.com/install.sh | sudo sh
fi

for i in $(seq 1 30); do
  ollama list >/dev/null 2>&1 && break
  sleep 2
done

ollama pull llama3.2:1b

echo "Done! You can now use the AI Assistant."
sleep 5
