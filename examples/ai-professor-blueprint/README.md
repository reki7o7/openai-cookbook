# AI Professor Blueprint

A small prototype for the idea in openai/openai-cookbook issue #3963:
an AI that teaches you how to find the answer instead of just giving it.

## What it does
- Teaches from first principles, one step at a time
- Asks you to reason before it explains
- Checks understanding with new situations
- Says when it is unsure

## Run it (PowerShell)
    pip install openai
    $env:OPENAI_API_KEY="your-key"
    $env:OPENAI_MODEL="a-model-your-key-can-use"
    python professor.py

## Not built yet
Syllabus upload, saved progress, videos and interactive labs.