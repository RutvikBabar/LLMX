# LLMX — LLM Execution Language

A transpiled instruction-layer language for LLM communication. Write one directive. The compiler builds the prompt.

## Hello World

Y.CTDATE

Output: 04/01/24

## Quick Start

pip install openai
ollama run qwen3:8b
python llmx.py examples/ctdate.llmx
python generated/ctdate_generated.py

## Structure

llmx.py            # compiler
llmx_stdlib.py     # standard library
examples/          # .llmx source files
generated/         # compiled output - do not edit

## Directives

| Directive        | Output                  |
|------------------|-------------------------|
| Y.CTDATE         | Training cutoff date    |
| Y.NAME           | Model name              |
| Y.VERSION        | Model version           |
| FINANCE.VaR      | Value at Risk           |
| FINANCE.GREEKS   | Black-Scholes Greeks    |

## Status

v0.3 — compiler, stdlib, and language spec complete.
