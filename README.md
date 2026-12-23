# My AI OS
An AI-powered operating system.
# My AI OS

An AI-powered operating system, built on Debian Linux. It's an early prototype and I'm looking for testers.

## What it does

- Runs the XFCE desktop with Firefox.
- Comes with a built-in AI Assistant: a simple chat window in the applications menu.
- The assistant runs locally on your computer using Ollama and a small model (llama3.2:1b), so your chats stay on your machine.
- On first start, the system opens a window and downloads the AI brain automatically.

## What you need

- A computer with around 8 GB of RAM.
- An internet connection on first boot (the AI brain is about 1.3 GB).

## Status

Early prototype. The image builds successfully, but it has not been tested on real hardware yet. Expect bugs.

## Get it

1. Open the Actions tab of this repository.
2. Open the latest green run.
3. Download the file named ai-os-iso at the bottom of the page.
4. Unzip it, then write the ISO to a USB stick or open it in VirtualBox.

## Help wanted

If you try it, please open an Issue on this repository and tell me what worked and what broke. Every report helps.

## How it's built

The image is built automatically by GitHub Actions using Debian live-build. All settings live in the config folder.
